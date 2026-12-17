# Choose an instrument by performance, not by price

Start with the observed MIDI and a musical role. Check separate programs and channels, note range, velocity, pitch bend, and control-change events. A recorded or transcribed stem may supply notes while leaving out articulation or dynamics. Event counts show what exists; they do not establish good phrasing.

| Part | What to inspect and compare |
|---|---|
| Piano or keys | Separate any bass program; compare soft attacks and chord decay. Check velocity response and any CC64 sustain. |
| Bass | Inspect lowest notes, duplicated keyboard bass, timing and note lengths. Confirm the patch produces audio in range. |
| Solo or section sustain | Compare an installed ACE instrument with a sampled or modeled patch. Look for CC1 dynamics and CC11 expression where the patch uses them; add a separate phrased candidate if necessary. |
| Drums and percussion | Check the kit note map and velocities. Sparse MIDI is not evidence that the WAV is quiet. Keep intentional accents; omit inaudible tracks before shopping. |

Use the same passage in the mix, same underlying arrangement, and matched playback level before judging tone. If a plug-in is a serious candidate, load and export it on the actual system; verify routing, note offsets, stability, cost and license separately. No catalog ranking or fixed buy list. Prefer the resources already installed; use a separate DAW through [ACE Bridge](https://docs.acestudio.ai/daw-integration/ace-bridge-2) only if verified routing or performance requires it.

ACE's [official plug-in guidance](https://github.com/BeatMagic/acestudio_agent_plugin/tree/main/skills/ace-studio-audio-plugins) documents VST3/AU hosting. Inspect the installed library directly rather than assuming that an online list is complete. Native instruments and third-party sample or synthesis playback should be identified separately in provenance; changing instruments does not remove the obligation to disclose prior AI use accurately.

## Finding human references

Start with a strong human recording of the same phrase. Prefer recorded performance MIDI when it exists; otherwise align the score to the recording for estimated note timing. For example, the Vicond Bach audition uses score pitches and timing estimated from the recorded performance. It does not capture a player's bowing or vibrato. Keep the reference fixed, use the same MIDI for every candidate, and match playback loudness. Check recording, score-edition, and MIDI rights separately before publishing.

Use the copy-and-paste [open music research prompt](../prompts/find-open-music-for-midi-instrument-tests.md) in Grok or another web-enabled assistant. See the [prompt index](../prompts/README.md) for other reusable research instructions.
