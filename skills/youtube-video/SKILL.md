---
name: youtube-video
description: Edit or revise long-form, talking-head YouTube videos in DaVinci Resolve. Use for transcript-based story cuts, color review, a title behind the speaker, animated white sketches, dialogue mixing, and requested exports or YouTube publishing. Also use to plan an edit from a transcript when Resolve is unavailable.
---

# YouTube video editing

Build an editable, landscape film around the speaker’s argument. Keep the creator’s directions and existing decisions ahead of the defaults below. For a revision, start from the latest approved timeline and change only the requested elements.

**Work in this order** — story cut, color review, titles and illustrations, final mix, requested delivery. An edit request stops at a saved project. Export, upload and public release each need to be in the creator’s request. Keep planning requests entirely in text.

## 1. Establish the source and preserve the edit

- Use the supplied footage or the folder the creator identifies. For “latest take,” compare recording metadata, sequence and content. Exclude proxies and sidecars. Group spanned files together. Clarify only if plausible candidates remain.
- For removable media, copy the originals to the chosen working drive. Verify the destination is mounted, check available space and compare sizes and SHA-256 digests. Import the verified copy. Leave originals untouched.
- Inspect the current Resolve project and timeline before making changes. Save an untouched assembly and a versioned working timeline. Use native Resolve scripting where available and the interface for controls the script cannot reach. Save at each milestone.
- Check duration, rotation, resolution, frame timing, color tags and audio channels. Use 16:9 at the intended source cadence, usually 1080p or UHD when supported. Fit vertical material without stretching. Center the speaker with room for hands and type. Check the widest shot and the tightest punch-in.
- Mirror only the camera layer if the creator wants that look. Check an asymmetric detail after cuts and nesting. Keep demos, labels and screenshots readable.

If Resolve access is missing, say so. Use the available transcript or media to prepare a cut list, visual cues and review questions. Label estimated timing. Never report a timeline, grade or render as complete without verifying it.

## 2. Cut the speech before styling the picture

Transcribe the full take. Find a complete opening line that earns attention and preserve the setup needed to understand later examples. Keep qualifications, attribution and the complete closing thought. Let the material determine length.

1. Mark camera handling, abandoned openings, repetitions and distracting pauses. Look for two sentences that start alike where only the second reaches the point. Listen across the passage before choosing the better take. Leave intentional silence and natural breaths.
2. Cut linked picture and dialogue at frame boundaries. Keep a table of source file, source in, source out, timeline in and reason. Use inclusive starts and exclusive ends. For a normal-speed clip at matching frame rates, map a cue with `timeline_in + source_frame - source_in`. Use presentation timestamps for variable-rate footage and the actual retime curve for speed changes.
3. Audition every join, the first consonant and the final word’s release. Use short fades or matching room tone where needed. Check picture sync and a natural beat at the end. If listening is unavailable, inspect the waveform and transcript and report what remains unheard.
4. Correct names, technical terms and URLs against the recording. Rebuild the map after a story change, then retime graphics, masks, captions and sound cues together.

Keep the transcript for timing. Leave speech captions off by default. If requested, build editable short phrases with strong contrast, one or two lines, clear of faces and diagrams. Keep a requested subtitle file separate unless burn-in was requested.

## 3. Review the grade on the cut

Correct the input transform, white balance, exposure and highlight roll-off before adding a look. Compare skin, a known neutral and dark fabric at the same scale. If the whites look right but the midtones are yellow or green, adjust the midtones independently. Preserve warm practical lights and detail in bright clothing.

- **Camera footage** — For a soft daylight look, try a licensed Portra-style LUT if available on its own serial node after correction. Start at 0.30 Key Output Gain. Tune to the shot. Add subtle monochrome grain separately only if it improves the image.
- **Phone footage** — Check SDR, HDR or log handling and orientation first. Start with a natural, grain-free grade. Skip the film LUT, burn and extra texture. Check sync near the start, middle and end.
- **Changing light** — Compare the same frame before and after grading for each lighting state. Ease a separate correction through the change. Watch the transition in motion.

Save a review timeline. Show a matched before/after frame, the cut duration and any unavailable effects. **Pause for approval of the look** before adding graphics, music or a final render, unless the creator delegated the grade or approved this look already. Preserve later manual adjustments. Verify every camera cut, including layer-specific corrections and grain. Keep graphics outside the camera grade.

## 4. Build the visual story

Follow the [Fusion title and sketch guide](references/visuals.md). Use the [editable two-line title](assets/long-form-title.setting) and, for painted gestures, the [stroke example](assets/example-strokes.json) and [renderer](scripts/render_strokes.py). Keep title, paint, supporting media and sound on separate named tracks.

- Fit two bold white lines high in the shot. Let the speaker pass in front of part of the lower line. Check the moving composite through the entire reveal.
- Pull at least three distinct key points from a full-length talk when the material supports them. Fade each short phrase into a fixed position on its spoken cue. Match the title at a smaller size. Clear each before the next.
- Thread connected white drawings through the film, from the opening to the last thought. Tie each change to a word or gesture. Follow a narrower brief for a single sketch or a clean edit.
- Show an authentic image, demo or chart at the first meaningful mention. Preserve the full action of a requested demo. Inspect screenshots for personal details before use. Record asset sources and credits. Never invent evidence.

## 5. Mix, save and deliver

Follow the [mix, export and publishing guide](references/delivery.md). Listen to dialogue alone, then balance any authorized music and effects underneath it. Measure the complete mix. Aim for about −14 LUFS integrated with encoded peaks at or below −1 dBTP.

Review the continuous cut for timing, sync, readable text, consistent color, matte edges and a clean ending. Save the editable timeline and backups. Give the creator a short handoff with the project and timeline names, runtime, completed work, measured levels, requested files and any checks still pending. Distinguish sample checks from full playback.

Render only the requested versions. For an authorized upload, use the creator’s chosen thumbnail or ask for a selection before uploading unless the choice was delegated. Verify the destination channel and release settings for this specific video. Never infer a location, disclosure or visibility from another upload.
