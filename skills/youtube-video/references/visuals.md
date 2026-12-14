# Fusion titles and white sketches

## Cue the visual before building it

Work from the locked dialogue. Give each cue a word, a frame, an action and an exit. A sketch can explain a change that would take several sentences to describe. Let a screenshot show the actual evidence.

For example, suppose the speaker says “I sent a draft, got notes, and changed the ending.” At 24 fps, this could become the following six-second sequence. Move the cues to the actual words.

| Edit frames | Spoken cue | Action |
| --- | --- | --- |
| 0–47 | “sent a draft” | Draw the outline of a folded paper plane beside the speaker. |
| 48–95 | “got notes” | Carry the plane behind a shoulder. Let its trail turn into a margin note on the other side. |
| 96–143 | “changed the ending” | Let the underline pass in front of a sleeve and trace a new final line. |

Use straight cuts for dialogue. For a brisk opener, try hard steps from wide to 106% at 1 second, 121% at 1.75 seconds and back to wide at 2.5 seconds. Adjust for headroom and speech. A brief original textured film burn can lead into a hard cut if it fits the piece. Keep the first word clear. For an evidence insert, try an instant entrance, a readable hold and a clean removal.

## Build an editable depth title

1. Make a transparent Fusion composition over the opening shot. Drag [long-form-title.setting](../assets/long-form-title.setting) into the node graph. It contains two Text+ nodes. Match the 3840 × 2160 starting canvas to the working timeline.
2. Connect `Top_Line` and `Behind_Head_Line` to the background and foreground inputs of a Merge. Feed its output to MediaOut. Use Helvetica Neue Bold if installed, or agree on a similar bold sans serif. Replace the sample words and refit the gap in the lower line for the actual shot.
3. Keep both lines large, uppercase and white with clean edges. Place the first above the crown and let the second sit just behind it. Keep enough of each letter visible to read at thumbnail size. Hold through a comfortable reading and fade out.
4. Duplicate the exact camera range above the title. Isolate the speaker on the duplicate with a tracked subject mask and alpha output. Use Magic Mask when available or a tracked, keyframed polygon in Fusion. Match source in, speed, framing, mirror, grade and grain on both camera layers.
5. Inspect the matte at the fastest head movement, during punch-ins and on both sides of cuts. Compare against a clean frame of the same pose. If the hairline doubles or the image brightens, check offsets, transforms, opacity and the grade before softening the mask.

The setting supplies typography. The moving silhouette comes from the new shot. When reliable masking is unavailable, move the title into clear space and disclose the simpler treatment.

## Animate the brush

Use Fusion Paint write-on or render a transparent gesture with the included Python helper. From the `youtube-video` skill folder, with Python 3.9+, Pillow 9.1+ and FFmpeg with `prores_ks` on the path, run the following command.

```sh
python3 scripts/render_strokes.py assets/example-strokes.json plane.mov --fps 30000/1001 --frames 90 --draw-frames 58 --fade-frames 8
```

Choose a new MOV filename in an existing folder. The [renderer](../scripts/render_strokes.py) draws the [paper plane](../assets/example-strokes.json) over 58 frames, holds for 24 and fades over 8. It creates a silent ProRes 4444 overlay. Set alpha mode to **Straight** in Resolve. Match the timeline cadence and adjust the frame budget for each gesture.

Copy the JSON into the edit folder and replace its paths. Set the canvas in pixels. Start each stroke with `M x y` and follow with explicit `L x y` lines or `C x1 y1 x2 y2 x y` cubic curves. Use a new stroke for every pen lift. Keep all points on the canvas. Set `width` for brush size and `weight` for relative drawing time. Allow at least one frame per stroke plus a hold and fade. Use heavier outlines, fine details and transparent loops.

## Make the drawing travel through the shot

Stack the graded camera, rear ink and title, isolated speaker, then front ink, from bottom to top. Keep key phrases legible above the action. Animate placement in Resolve. The renderer produces individual gestures. Use the timeline to connect them.

- Match the silhouette to the final crop and source frame. Switch depth at an overlap. Keep direction and speed continuous across the crossing. Reserve the eyes, mouth, type and important props.
- Begin the next moving gesture before the previous one stops. Let a contour extend slowly during a pause. Keep motion visible against the background, especially over light clothing or a full-frame insert.
- Inspect the beginning, crossings, cuts and last frame at full resolution and small-player size. Check for unintentional empty or frozen sections. Watch the sequence with sound to verify that each reveal lands on the intended word.

For a new take or framing change, rebuild the cue map and recheck the moving silhouette. A matte that fits one held frame can slip badly in motion.
