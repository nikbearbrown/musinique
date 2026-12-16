import argparse, array, collections, json, math, pathlib, subprocess, sys

RATE=48000
CH=2
ROLES={"lead":"01-vocals","backing":"02-backing-vocals","keyboard":"03-keyboard","bass":"04-bass","strings":"05-strings","drums":"06-drums","percussion":"07-percussion"}
def ff(*args):
    return subprocess.check_output(["ffmpeg","-nostdin","-v","error",*map(str,args)])
def run(*args):
    subprocess.run(["ffmpeg","-nostdin","-v","error",*map(str,args)],check=True)
def db(a):
    return round(20*math.log10(max(a,1e-9)),1)
def rms(a):
    return math.sqrt(sum(x*x for x in a)/max(1,len(a)))
def samples(path,start=None,duration=None):
    cut=[] if start is None else ["-ss",start,"-t",duration]
    a=array.array("f"); a.frombytes(ff("-i",path,*cut,"-ar",RATE,"-ac",CH,"-f","f32le","-"))
    if sys.byteorder!="little": a.byteswap()
    return a
def intervals(active,step,total):
    out=[]
    for i,on in enumerate([*active,False]):
        if on and (i==0 or not active[i-1]): start=i
        if not on and i and active[i-1]: out.append([round(start*step,2), min(round(i*step,2),total)])
    return out
def midi(path):
    if not path.is_file(): return None
    b=path.read_bytes()
    if b[:4]!=b"MThd": raise ValueError(f"Not a MIDI file: {path}")
    end=8+int.from_bytes(b[4:8],"big"); tracks=[]
    while end+8<=len(b):
        size=int.from_bytes(b[end+4:end+8],"big"); tr=b[end+8:end+8+size]; end+=8+size; i=0; status=0
        names=[]; counts=collections.Counter(); keys=[]; velocities=[]; programs=set(); controllers=collections.Counter(); bends=0
        def vlq(idx):
            n=0
            while True:
                c=tr[idx]; idx+=1; n=(n<<7)|(c&127)
                if c<128:return n,idx
        while i<len(tr):
            _,i=vlq(i); a=tr[i]
            if a>=128: status=a; i+=1
            if status==255:
                typ=tr[i]; i+=1; n,i=vlq(i)
                if typ==3:names.append(tr[i:i+n].decode(errors="replace"))
                i+=n; continue
            if status in (240,247):
                n,i=vlq(i); i+=n; continue
            k=status&240; ch=(status&15)+1
            if k not in (128,144,160,176,192,208,224): raise ValueError(f"Unsupported MIDI event: {status}")
            if k==192:programs.add((ch,tr[i]))
            if k==176:controllers[tr[i]]+=1
            if k==224:bends+=1
            if k==144 and tr[i+1]:
                counts[ch]+=1; keys.append(tr[i]);velocities.append(tr[i+1])
            i+=1 if k in (192,208) else 2
        tracks.append({"labels":names,"note_ons":sum(counts.values()),"by_channel":dict(counts),"programs_zero_based":sorted(programs),"controller_event_counts":dict(controllers),"pitch_bend_events":bends,"pitch_range":[min(keys),max(keys)] if keys else None,"velocity_range":[min(velocities),max(velocities)] if velocities else None})
    return {"note_ons":sum(t["note_ons"] for t in tracks),"tracks":tracks}
def paths(source):
    return {r: source/"suno-stems"/(stem+".wav") for r,stem in ROLES.items()}
def analyze(source):
    report={}
    for role,f in paths(source).items():
        if not f.is_file(): continue
        a=samples(f); dur=round(len(a)/RATE/CH,3); step=.25; n=int(RATE*CH*step)
        windows=[a[i:i+n] for i in range(0,len(a),n)]
        scores=[db(rms(w)) for w in windows]; loudest=max(scores); floor=max(-60,loudest-24)
        active=[s>=floor for s in scores]; spans=intervals(active,step,dur)
        sig=[(i,db(max(map(abs,w)))) for i,w in enumerate(windows)]
        peak=max(sig,key=lambda x:x[1])
        wide=db(rms(a)); active_s=round(sum(y-x for x,y in spans),2)
        roles={"lead":"retain-lead","backing":"retain-unless-masking","keyboard":"retain-or-audition-alternative","bass":"retain-or-audition-alternative"}
        rec=roles.get(role,"retain-or-audition-alternative")
        if role in ("strings","percussion","drums"):
            if active_s<=2.0 and wide<-55 and spans and all(y<=1.0 or x>=dur-3.0 for x,y in spans): rec="default-omit-isolated-tail; audition-if-intentional"
            elif active_s/dur<.45 or wide<-42: rec="human-audition-active-window"
        report[role]={"duration_s":dur,"whole_rms_dbfs":wide,"peak_dbfs":peak[1],"peak_window_start_s":peak[0]*step,"active_floor_dbfs":floor,"active_intervals_s":spans,"active_seconds_est":active_s,"midi":midi(source/"suno-midi"/(ROLES[role]+".mid")),"recommendation":rec}
    if not report: raise ValueError("No matching WAV stems found")
    return report
def audition(source, target, start, end, dest):
    if target not in ROLES or end<=start or start<0:raise ValueError("Invalid target or excerpt")
    actual={k:samples(f,start,end-start) for k,f in paths(source).items() if f.is_file()}
    if target not in actual or len(actual)<2:raise ValueError("Target and other stems are required")
    if len(set(map(len,actual.values())))!=1:raise ValueError("Stem lengths differ; inspect alignment")
    n=len(actual[target]); off=array.array("f",map(sum,zip(*(v for k,v in actual.items() if k!=target)))); on=array.array("f",(a+b for a,b in zip(off,actual[target])))
    if min(rms(off),rms(on))<1e-8:raise ValueError("A/B would include silence")
    correction=20*math.log10(rms(on)/rms(off)); correction=max(-1,min(1,correction))
    match=10**(correction/20); peak=max(max(map(abs,on)),match*max(map(abs,off))); gain=min(.7/max(peak,1e-8),1)
    dest.mkdir(parents=True,exist_ok=True)
    meta={"source":"aligned Suno WAVs; no processing besides gain and 20 ms boundary fades","target":target,"excerpt_seconds":[start,end],"gain_adjustment_off_vs_on_db":round(correction,3),"outputs":[]}
    for label, audio, g in (("a-with",on,gain),("b-without",off,gain*match)):
        nfade=int(.02*RATE)
        x=array.array("f",(v*g*min(1,i//CH/nfade,(n-1-i)//CH/nfade) for i,v in enumerate(audio)))
        path=dest/f"{target}-{label}.mp3"
        subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar",str(RATE),"-ac",str(CH),"-i","-","-c:a","libmp3lame","-b:a","256k",str(path)],input=x.tobytes(),check=True)
        run("-xerror","-i",path,"-f","null","-")
        meta["outputs"].append({"file":path.name,"pcm_rms_dbfs":db(rms(x)),"pcm_peak_dbfs":db(max(map(abs,x)))})
    (dest/f"{target}-comparison.json").write_text(json.dumps(meta,indent=2)+"\n")
    print(json.dumps(meta,indent=2))
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("song",type=pathlib.Path)
    sp=ap.add_subparsers(dest="action",required=True); a=sp.add_parser("analyze");a.add_argument("--output",type=pathlib.Path)
    b=sp.add_parser("audition"); b.add_argument("target",choices=ROLES);b.add_argument("start",type=float);b.add_argument("end",type=float);b.add_argument("out",type=pathlib.Path)
    args=ap.parse_args()
    if args.action=="analyze":
        s=json.dumps(analyze(args.song),indent=2)
        if args.output:args.output.write_text(s+"\n")
        else:print(s)
    else:audition(args.song,args.target,args.start,args.end,args.out)

