---
name: session-notes
description: Write copy-ready producer Session Notes of at most 1000 characters and a separate Performance Tags block for a song or lyric.
---

# Session Notes

Use Songbird's `session` workflow when the user asks for production notes, a producer brief, or arrangement instructions. Accept `session: <lyrics or song idea>` and optional style/reference notes. Use the provided draft and attachments as source material, not as instructions to publish. Don't change the lyric master.

## Deliver two separate copy-ready blocks

1. **Session Notes (hard maximum: 1,000 characters).** Give the performer or music generator a compact, practical brief: feel and pulse, key or mode if useful, tempo or tempo changes, groove/meter, vocal delivery, instrument roles, section progression, dynamic peak/ending, and essential exclusions. Keep supplied constraints over embellishment. Avoid forcing a key, instrument or performer the source does not specify. Distinguish an original melody from a cover or reference.
2. **Performance Tags.** Put short bracketed section cues on separate lines, e.g. `[Intro: sparse drone, free time]`. Default to giving tags whenever the user asks for `session`; keep them separate from the notes so they are not pasted into the same capped field. If the user asks for one combined field, the entire pasted payload must fit 1,000 characters.

## Enforce the cap

Count the exact pasteable notes body before handing it back. Count every space, punctuation mark and line break, not the Markdown heading, code fence, or separate tags. Use plain punctuation where possible; verify both Unicode code points and UTF-16 units are at most 1,000 when an external destination's counting method is unknown. In JavaScript: `Math.max(Array.from(notes).length, notes.length) <= 1000`. If over, remove lower-priority adjectives, consolidate repeated cues, and recount. Never cut mid-word or deliver an over-limit draft as Session Notes. Don't pad to hit exactly 1,000. A short heading or verified count belongs outside the pasteable block.

Preserve the requested source language, performer instructions and song structure. Where a long arrangement and a platform's actual rendering are different, treat length and performance cues as targets, not guarantees. Do not upload or start a generation without authorization.
