#!/usr/bin/env python3
"""Stage a deterministic local MIDI starter set. Never downloads or publishes."""
import argparse, csv, hashlib, importlib.util, io, json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

ARCHIVES = {
    "groove": ("groove-v1.0.0-midionly.zip", "651cbc524ffb891be1a3e46d89dc82a1cecb09a57c748c7b45b844c4841dcc1e", "info.csv"),
    "maestro": ("maestro-v3.0.0-midi.zip", "70470ee253295c8d2c71e6d9d4a815189e35c89624b76d22fce5a019d5dde12c", "maestro-v3.0.0.csv"),
}
def sha(path):
    with path.open("rb") as fh:
        return hashlib.file_digest(fh, "sha256").hexdigest()

def choose(rows, dataset):
    rows = [r for r in rows if r["split"] == "test"]
    rows.sort(key=lambda r: (float(r["duration"]), r["midi_filename"]))
    if dataset == "maestro":
        return list(zip(("short", "medium", "long"), (rows[0], rows[len(rows)//2], rows[-1])))
    return [
        ("soul-beat", next(r for r in rows if r["style"].split("/")[0] == "soul" and r["beat_type"] == "beat")),
        ("funk-beat", next(r for r in rows if r["style"].split("/")[0] == "funk" and r["beat_type"] == "beat")),
        ("gospel-fill", next(r for r in rows if r["style"].split("/")[0] == "gospel" and r["beat_type"] == "fill")),
    ]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("local_data", type=Path, help="Folder containing archives/; may be outside the repo")
    args=ap.parse_args()
    review=Path(__file__).resolve().parents[1]/"skills/track-review/track_review.py"
    spec=importlib.util.spec_from_file_location("track_review", review)
    tool=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    dest=args.local_data/"cases"
    dest.mkdir(parents=True,exist_ok=True)
    records=[]
    for dataset,(name,digest,table) in ARCHIVES.items():
        arc=args.local_data/"archives"/name
        if sha(arc)!=digest: raise ValueError(f"Invalid checksum: {arc}")
        with ZipFile(arc) as z:
            index=next(n for n in z.namelist() if PurePosixPath(n).name==table)
            parent=PurePosixPath(index).parent
            rows=list(csv.DictReader(io.StringIO(z.read(index).decode("utf-8-sig"))))
            for label,r in choose(rows,dataset):
                member=str(parent/r["midi_filename"])
                data=z.read(member)
                if data[:4]!=b"MThd": raise ValueError(f"Invalid MIDI: {member}")
                file=dest/f"{dataset}-{label}.mid"
                if file.exists() and file.read_bytes()!=data: raise ValueError(f"Refusing to overwrite {file}")
                file.write_bytes(data)
                evidence=tool.midi(file)
                if not evidence["note_ons"]: raise ValueError(f"No MIDI note events: {member}")
                records.append({"case":f"{dataset}-{label}","dataset":dataset,"source_member":member,"sha256":sha(file),"duration_s":float(r["duration"]),"split":r["split"],"reference_audio_local":False,"declared_audio_member":r.get("audio_filename"),"midi":evidence})
    assert len(records)==6 and len({r["sha256"] for r in records})==6
    (dest/"starter-cases.json").write_text(json.dumps(records,indent=2)+"\n")
    for r in records:
        print(f"{r['case']}: {r['midi']['note_ons']} notes, {r['duration_s']:.2f}s")
if __name__=="__main__":main()
