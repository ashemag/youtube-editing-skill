# Audio, delivery and YouTube Studio

## Balance the mix in Fairlight

Listen to the complete dialogue before adding music. Match clip levels and repair distractions locally. Patch a noise in a pause with room tone from the same take and short fades. For interference under speech, try gentle isolation on that passage. Compare at equal loudness and check soft syllables and word endings.

Use separate tracks for dialogue, music and effects. If music fits the brief and a cleared track is available, start a recognizable phrase under the first line and fade out with the title or the first natural transition. Keep the source and required credit with the edit. Honor a request for silence. Listen to the first word with all tracks on.

Check short accents under the exact overlapping speech. A click can peak sharply and still be hard to hear. Adjust its body and timing before adding gain. Skip decorative sounds that compete with the speaker.

Measure the actual stereo bus through the entire timeline. Use one controlled normalization pass. Aim for −14 LUFS integrated, give or take 1 LU, and a final encoded true peak no higher than −1 dBTP. These are working targets. Leave extra headroom if AAC encoding raises peaks. Preserve dynamics and explain any intentional difference.

If playback breaks up, compare the same passage in a clean reference print when available. Test a local intraframe proxy and cache before changing an approved mix. Match frame count, timecode and frame rate, then return to camera originals for delivery.

## Export when requested

- Set the destination and a distinct, descriptive filename before rendering. Match the requested size and timeline cadence. For multi-resolution deliveries that include 1080p, verify 1080p first.
- For SDR, start with progressive H.264 High in an MP4, correctly tagged Rec. 709, high-quality stereo AAC at 48 kHz and fast start when available. Use the appropriate color pipeline for an HDR delivery.
- Confirm the whole intended range, original media, visible title and requested subtitle treatment. Keep automatic upload off. Start the intended job and wait for completion.
- Check the file in place. Compare picture, frame count, duration, cadence, audio and caption state against the timeline. Inspect the opening, a moving mask edge, a dialogue cut and the entire closing beat. Check the mix again after encoding. Fix issues in the editable project and render a new version.

When FFmpeg and ffprobe are available, run these read-only checks from the delivery folder with the actual filename.

```sh
ffprobe -v error -show_streams -show_format -of json "finished.mp4"
ffmpeg -v error -xerror -i "finished.mp4" -map 0:v:0 -map 0:a:0 -f null -
ffmpeg -hide_banner -nostats -i "finished.mp4" -map 0:a:0 -af ebur128=peak=true -f null -
```

Read the integrated loudness and true peak in the final summary. Record the measured values separately. A small duration difference can come from AAC padding. Compare frame count and timestamps before trimming anything. Report any missing listening or playback checks.

## Prepare the cover and copy

For a timestamp selection, use the finished frame containing that instant. At constant frame rate, take the floor of elapsed seconds multiplied by the exact frame rate. For example, 70 seconds at 30000/1001 fps selects zero-based frame 2097. Add the timeline start offset when addressing Resolve. For variable-rate media, use presentation timestamps.

Preserve the selected expression, approved grade and any title already on the frame. Save a separate editable cover if lettering changes. Check the result at thumbnail size. A change in the public video title need not change the lettering in the image.

Write the title around the actual topic and a specific result or question the edit delivers. Use the creator’s supplied writing samples for tone when available. Keep descriptions conversational and concrete. Derive chapters from the final timeline. Include authorized links and required credits. Check for private details in the copy, screenshots, cover and visible demos.

## Publish only on request

1. Verify the intended channel, file, thumbnail choice, visibility and any schedule with its time zone. Ask about missing decisions that affect the release. Leave location and personal links out unless requested.
2. For an authorized upload, record the video ID locally and resume that draft if interrupted. Preserve any live edits in Studio. Set the audience, languages, category, playlist, promotion and disclosure fields from this release’s facts. Ask about unknown declarations.
3. Save and reopen the details to verify the thumbnail, title, description, chapter breaks, credits and settings. Check transfer, processing, platform checks and visibility separately.
4. For a requested public release, confirm the saved visibility and test playback signed out. Report the actual state and link. For scheduled or private videos, preserve the requested access.

## Make an excerpt when requested

Duplicate the approved timeline. Start with a complete spoken hook and keep the context that makes the payoff work. Refit graphics to the new timing. Keep the requested aspect ratio. For a portrait cut, reframe from the graded camera layer, retain correctly oriented demos and check captions at phone size. Verify the new joins, ending and duration. If a linked Short was requested, verify its related-video destination after release.
