# ACE Studio instrument benchmark

The initial suite tests three materially different inputs: **score notes**, **performance-timed MIDI**, and **real-world transcriptions**. A MIDI-only playback check does not establish similarity to a human reference. Record input features such as velocity, sustain and expression, and keep the strength of the claim proportional to the evidence.

| Dataset | Best use | Source and access |
|---|---|---|
| URMP | Score MIDI + isolated chamber performance; later replace one player and compare within the same ensemble. | [University of Rochester](https://labsites.rochester.edu/air/projects/URMP.html) · [paper](https://arxiv.org/abs/1612.08727). Publisher sample URL returned 404 in the first check. Full set is about 12.5 GB and linked through the publisher's form; confirm access and reuse before acquiring. |
| Bach Violin | Solo violin score, expressive human reference and estimated performance alignment. Treat alignment as an estimate and inspect it visually/by ear. | [Dataset](https://hermandong.com/bach-violin-dataset/) · [pinned source](https://github.com/salu133445/bach-violin-dataset/tree/36d687439af24112722e9f0832dfe2157280883c/bach-violin). Rights vary by recording. Starter uses Emil Telmányi BWV 1004, which the source labels public domain. Check jurisdiction before redistribution. No audio is mirrored. |
| MAESTRO v3 | Piano dynamics and sustain from human performances. The initial tests use MIDI only; matched acoustic recordings are in the separate ~101 GB package. | [Google Magenta](https://magenta.tensorflow.org/datasets/maestro) · [56 MB MIDI archive](https://storage.googleapis.com/magentadata/datasets/maestro/v3.0.0/maestro-v3.0.0-midi.zip). CC BY-NC-SA 4.0; keep use within terms. |
| Groove v1 | Drum maps, microtiming, velocity and hi-hat pedal CC4. The separately available audio is electronic kit playback, not acoustic drums. | [Magenta and mapping table](https://magenta.tensorflow.org/datasets/groove) · [3.11 MB MIDI archive](https://storage.googleapis.com/magentadata/datasets/groove/groove-v1.0.0-midionly.zip). CC BY 4.0; credit Google and dataset authors. |
| MOSA | Candidate for professionally performed articulation and dynamics. | [Publisher and research scope](https://github.com/yufenhuang/MOSA-Music-mOtion-and-Semantic-Annotation-dataset) · [archive](https://zenodo.org/records/11393449). Review permitted research scope before acquiring or using. |
| Lakh MIDI | Real-world MIDI stress tests; not a human-recorded reference. Separate the dataset's licensing from rights in individual works or transcriptions. | [Author’s dataset page](https://colinraffel.com/projects/lmd/). Optional after the paired tests. |

## Local starter

Keep upstream files outside this repo. Place the two MIDI ZIPs above into a local data directory under `archives/`. Use Python 3.11+:

```sh
python3 benchmarks/stage_starter.py /path/to/musinique-benchmark-data
```

The helper checks published checksums, extracts six deterministic held-out MIDI cases, checks note counts and records source paths, hashes, controller events, and missing audio in a local JSON receipt. MAESTRO's short, median and long cases cover load variation. Groove starts with soul and funk beats and a gospel fill. Clip musically coherent 20–40 second windows where valid; use an entire shorter fill, and keep both raw and correctly mapped drummer MIDI. Public repo stores links, code and protocol only.

## Run and score

1. Freeze an excerpt and input variants. For alignment-based MIDI, document how events were created, align against the real recording where available, and record drift. Never pretend score MIDI and performance-timed MIDI are interchangeable.
2. Use a duplicate ACE Studio project, confirmed native or plug-in instrument, and consistent rendering settings. Export without shared processing for the solo test. Check note coverage, overlaps or dropped chords, audible latency, clipping, and file duration. Keep dry and mixed conditions separate.
3. Compare randomized, level-matched renditions. Solo: judge attack, timbre, transitions, phrasing and decay. Ensemble: change exactly one part. Stress: repeated notes, leaps, soft entries, long sustains and double stops or chords where supported. Note any non-equivalent samples and failures. A listener's preference is not a general quality ranking.
4. Save instrument/version, score, listening note, resource use, and source/reference permission in the evidence record. Use a hidden reference and anchor only when appropriate; a casual A/B is not a formal MUSHRA study.

This initial suite stages and verifies inputs; it does not render ACE outputs or claim listening-test results.
