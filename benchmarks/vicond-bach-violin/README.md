# You Pick the Sound: reproduce the Bach violin test

This test uses the opening of Bach’s BWV 1004 Allemanda. Hear human violin first, then render and audition the same notes through whichever virtual instruments you want to compare. Nothing here is an endorsement of a particular instrument.

## Get the human reference and MIDI

- Human recording: [Vicond, Bach’s Partita No. 2, Allemanda](https://commons.wikimedia.org/wiki/File:Partita_No.2_J.S.Bach_(Allemanda).ogg), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Download the original OGG from that page. The show cut trims this file and matches its loudness; it does not alter the performance or imply the performer endorses the tools.
- Test MIDI: [vicond-bwv1004-performance-timed.mid](vicond-bwv1004-performance-timed.mid). Musinique matched 79 pitches from the [public-domain Bach score as digitized in the Bach Violin Dataset](https://hermandong.com/bach-violin-dataset/download.html) to the timing of Vicond’s licensed recording. Timing is estimated, velocity is fixed, and bowing and vibrato are not encoded. This is **not** a MIDI recording of Vicond’s playing. Credit Musinique’s timing adaptation and Vicond if you redistribute it.

With FFmpeg, cut the same 18.554-second human reference:

```sh
ffmpeg -ss 0.070 -i Partita_No.2_J.S.Bach_Allemanda.ogg -t 18.554 -ar 48000 -c:a pcm_s24le human.wav
```

Substitute your actual download filename if needed.

## Recreate the comparison

1. Import the supplied MIDI into your host. Play it through a solo violin. The first video uses [ACE Studio’s Gabriele Boschi violin](https://acestudio.ai/ai-instruments/ai-violin/), Chorus 2.7. The toolkit supplies test material, not the virtual instrument or a license for it.
2. Export the same duration for each patch. Keep MIDI and tempo unchanged for this pass; save custom articulation and expression as a separately labeled take. Save the exact preset and version.
3. Match perceived loudness using gain, without flattening dynamics. For example, check each excerpt with `ffmpeg -i render.wav -af ebur128=peak=true -f null -` and choose the same integrated loudness target without clipping.
4. Listen to the human performance, then the candidates. Judge the bow attacks, how the notes connect, and whether the phrase feels alive. Try blind A/B labels if you like. Grade the take, not the entire product.
5. Save your grade locally with Python 3.11 or newer. This example is illustrative, not a grade assigned by the Musinique team:

```sh
python3 benchmarks/instrument_grades.py record \
  --test bach-bwv1004-vicond --listener "Your name" \
  --instrument "ACE Studio Gabriele Boschi violin" --preset "Chorus 2.7" \
  --grade "B" --audio render.wav --notes "Clear attack; held notes felt too even."
python3 benchmarks/instrument_grades.py list
```

The scorecard stays on your computer. Repeated runs add new grades instead of erasing earlier takes. See [other benchmark sources](../README.md) and the [open-source discovery prompt](../../prompts/find-open-music-for-midi-instrument-tests.md) to build another comparison.
