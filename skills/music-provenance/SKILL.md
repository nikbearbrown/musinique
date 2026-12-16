---
name: music-provenance
description: Record human, AI, and mixed contributions and exact asset lineage for each version of an AI-enhanced track.
---

Keep a private append-only provenance ledger per song and version. Use the [example ledger](example.json) and validate it with the [schema](provenance.schema.json).

Record stable asset IDs and observed SHA-256 hashes if accessible, project/tool/model versions when known, dated actions when evidenced, source rights/permissions by component, and review/selection. Unknown is not none. Mark self-reported or inferred claims explicitly. Preserve the original words, audio, prompts, drafts, timeline and mix receipts privately where available.

A human's recorded voice as input and an AI-generated vocal performance are different artifacts. Identify lyric author/adaptor and source text/edition independently. Likewise distinguish a played part, imported MIDI, synthesized instruments, edits, mix processing, and final human decisions. Do not imply permission, copyright status, or a confirmed operation from an asset name. If rights are unclear, block external use of the affected material until resolved. Never train another model on a provider's output if its current terms prohibit that use.

For a recipient, generate a minimal, accurate disclosure: human writing, recording and decisions; what each tool generated or changed; and relevant evidence. A public statement does not need private source audio, credentials, unconsented names, or unnecessary personal metadata. Confirm the distributor or platform's current requirements separately. No external upload or send without authorization.

