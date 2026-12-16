---
name: track-review
description: Analyze aligned audio stems and MIDI, triage keep or mute candidates, and generate short listening comparisons before ACE Studio edits.
---

1. Confirm the source take and verify a shared start, time base, and duration. Keep the originals. Missing MIDI is unknown, not a silent part. Use source-aligned WAVs for the evidence; compare MIDI programs, channels, note range, and note density independently.
2. Run the script below. It measures quarter-second windows with a per-track floor (absolute floor and relative to the loudest window). Active time is an estimate, not proof of musical value; review sparse accents at the moment they occur. Treat clipping, cancellation, printed effects, and separation bleed as distinct hypotheses.
3. Keep voice and core arrangement by default. Mute by default in a working copy if a very quiet track has only short activity at the edges and no evident role. Never call a transient noise without hearing it. Human-audition any sustained or concentrated phrase, or potentially intentional accent. Rebuild with MIDI only when notes support the part; split unrelated instrument programs, check range and dynamics, and preserve elapsed timing. A sparse MIDI file does not mean the WAV is expendable.
4. Render the same short window with and without only the disputed stem, with common headroom and small bounded RMS compensation. Do not treat this as perceptual loudness normalization; check reported residual. Include lead vocal and neighboring musical context. Offer the human keep, lower, replace or mute. No purchase solely to reproduce a stem with no musical job.
5. Hand ACE Studio a per-track decision: source asset, window, evidence, recommendation, rendered comparison, user approval and authorized changes. Apply in a saved copy through the verified ACE Studio MIDI/track/FX controls; preserve the shared timing. Record render versions; never claim a recommendation has changed a project.

Matthew-style input layout: `suno-stems/01-vocals.wav` through `07-percussion.wav` and optional same-named MIDI in `suno-midi/`. Requirements: Python 3 and FFmpeg.

```sh
python3 skills/track-review/track_review.py /path/to/song analyze --output review.json
python3 skills/track-review/track_review.py /path/to/song audition strings 75 95 comparisons
```

An analysis run only reads sources. The audition command writes two decoded-checked MP3s and a JSON comparison receipt; use a fresh output folder. Do not commit project-specific sources or outputs into this repository.


See [instrument auditions](../../docs/instrument-auditions.md) before evaluating a plug-in or replacement.
