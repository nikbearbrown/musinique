# Find open recordings with matching scores and MIDI

**Run in:** Grok or another assistant with web search. No uploads required.
**Purpose:** Find human reference performances that other people can reproduce and compare with virtual instruments in Musinique’s MIDI Instrument Tests.

Copy the prompt below into the research tool. Change the instrument list or number of cases as needed.

```text
Build a source list for Musinique’s MIDI Instrument Tests. We play a real musician first, then feed the same passage to several virtual instruments so listeners can compare them by ear.

Find 12 promising cases. Start with solo violin, harmonica, pedal steel, steel-string acoustic guitar, piano, cello, and trumpet. Prioritize excellent performances, clear isolated audio, and a 10–25 second passage that makes an instrument’s strengths audible: bowing, bends, strumming, sustain, dynamics, or fast note transitions. Return fewer than 12 rather than padding the list with weak matches.

Search Wikimedia Commons, IMSLP, Musopen, Internet Archive, university archives, and research datasets such as MAESTRO, GuitarSet, URMP, and the Bach Violin Dataset. Follow aggregator links back to the performer, publisher, or dataset release when possible.

Rank each case by what it actually includes:
A. Human recording + MIDI captured from that same performance + matching score.
B. Human recording + matching score + checked note timing or MIDI derived from the recording. Label it derived, not captured.
C. Human recording + matching score, but no MIDI yet. Say whether MusicXML, MEI, or another machine-readable score is available to align to the recording.
D. Human recording + original performance MIDI, but no score. Keep it if the pair is strong.

For each candidate, give the performer, instrument, piece and movement, suggested timestamps, what to listen for, and direct links to the recording, score, and MIDI or annotation files. Say how you checked that they match: same movement, arrangement, key, and passage. State whether you opened the files or only verified the listing. Record access requirements, and use “unknown” for anything you couldn’t verify.

Check rights for the recording, score edition, and MIDI separately. A public-domain composition does not make its recording public domain. For the YouTube shortlist, prefer CC0, CC BY, or explicit permission for an edited, potentially monetized video. Give the license and its source link. Flag unclear rights, noncommercial or no-derivatives terms, and jurisdiction issues. Don’t treat a streaming link as permission, or a synthesized demo as a human performance.

Return a ranked table, then pick the three we should test first. For each, name the exact files to download and what still needs checking or alignment. If you find no good harmonica or pedal-steel match, say so and give the best lead without pretending it’s a complete test case.
```

Treat the output as a shortlist, not cleared source material. Verify license and matching passage before download or publication. Keep prompt text public; keep private recordings, account details, and artist files out of this folder.
