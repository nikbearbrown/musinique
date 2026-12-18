---
name: respell
description: Prepare a voice-only pronunciation copy of lyrics using Anglicized syllables, with either full or randomized percentage respelling.
---

# RESPell

Use for how lyrics should sound, not for rewriting or translating them. Keep the original as the lyric master for captions, credits, and distribution. Apply this skill to a separate performance copy. This ports the original RESPell command (built using the Songbird command template) into Musinique.

- `respell <lyrics>` respells all lyric-word occurrences by default.
- `respell X <lyrics>` respells a random subset of word occurrences, where X is an integer from 1 through 100; `10%` is accepted as shorthand for `10`.
- `input: <lyrics>` stores the source for this session only. `respell` without inline lyrics uses the stored source.
- `mode: full` or `mode: percent X` sets the default when no inline percentage is specified. An explicit percentage takes precedence.
- `list` and `help` explain the commands. `status` reports whether text is stored, the default mode and the last applied percentage. `reset` clears the stored lyrics and mode.

## Percentage and pronunciation rules

1. Identify lyric word spans using Unicode letters and combining marks, including joiners and internal apostrophes or hyphens. Exclude section headings, performance tags, and punctuation. Count repeated occurrences separately. Let N be the count; sample precisely floor(N × X / 100 + 0.5) positions uniformly without replacement, using a tool to count and draw. Preserve the selected positions for repeat requests with the same source and percentage in the session; redraw only on request or reset.
2. Respell only sampled words with standard English letters, with spaces between syllables where useful. Capitalize the stressed or emphasized syllable when appropriate to the language and singing style. No IPA or newly added punctuation. Preserve pronunciation, syllable count, names, word order and meaning. Do not turn pronunciation cues into added beats, translated words or extra lyrics.
3. Apply replacements by original source offsets; verify the number of modified source spans. Copy untouched spans exactly, including non-Latin script, punctuation, section labels and blank lines. Existing punctuation can mark phrasing; do not normalize the canonical lyric. Do not count added syllable spaces as new lyric words.
4. For non-English lyrics, follow the source language, dialect and meter. Anglicized spellings are recording cues, not exact pronunciation. In Awadhi, preserve final vowels when metrically voiced, vowel length and nasalization, and aspirated/retroflex consonants as closely as the engine allows. Don't normalize into modern Hindi or add an English accent on purpose. Audition a short passage before approving a take. If code-switching degrades a particular voice engine, use a native-script master plus a separate pronunciation map rather than changing the source.
5. Return the full performance copy alone in its own copy-ready block. Report the counted fraction or audition needs outside the block. Never overwrite or publish the singer's lyric master automatically. No pasted lyrics go into this public repo.
