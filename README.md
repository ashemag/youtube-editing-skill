# YouTube editing skill for DaVinci Resolve

This is the workflow I use to turn a talking-head recording into a YouTube video with Codex. I like to get the story right first, check the color, then build the title and drawings around what I’m saying.

Start with a transcript if you just want an edit plan. To work on a real timeline, Codex needs access to your media and a running copy of DaVinci Resolve through local scripting or desktop controls.

## Try it on a transcript

1. [Download the ZIP](https://github.com/ashemag/youtube-editing-skill/archive/refs/heads/main.zip) and unzip it, or clone this repository.
2. Open the extracted folder in Codex. Attach a transcript with timestamps.
3. Paste this prompt.

> Read [skills/youtube-video/SKILL.md](skills/youtube-video/SKILL.md) and use it to plan an edit from this transcript. Pick an opening line, identify false starts, and show me the source timestamps you’d keep. Give me three places where a drawing would help. Keep this to a plan.

## Edit in Resolve

Keep the whole [youtube-video folder](skills/youtube-video) together so the instructions can find the template, guides and script. Point Codex to your footage and a working folder. Try a short recording first.

> Use skills/youtube-video/SKILL.md to edit my attached footage in DaVinci Resolve. Leave the original intact. Cut the restarts, keep the pauses that matter, and show me a before-and-after color frame before you add graphics. Save the timeline for review.

Once you like the cut and color, you can give a second prompt.

> Keep this grade. Put the second line of the title behind me, then draw a white sketch as I explain each idea. Skip music. Export a 1080p MP4 to my project folder and check the audio. Keep the video local.

The skill is a set of instructions for Codex. It includes an editable Fusion title and a small drawing tool. You supply the footage, fonts and any licensed music or color presets. Editing, exporting and publishing are separate choices.

## Inside the edit

| Step | What the skill does |
| --- | --- |
| [Story and color](skills/youtube-video/SKILL.md) | Maps source frames to the cut, protects the meaning of each sentence and pauses for a color review. |
| [Depth title](skills/youtube-video/assets/long-form-title.setting) | Starts with two editable Text+ lines. A moving mask lets the speaker pass in front of the letters. |
| [White sketches](skills/youtube-video/references/visuals.md) | Times each stroke to the words and shows how to move the drawing behind a shoulder or across a sleeve. |
| [Sound and delivery](skills/youtube-video/references/delivery.md) | Balances dialogue, checks the encoded mix and walks through a requested release. |

## Try the brush

![A white brush draws a paper plane on a dark background](docs/white-sketch.gif)

The preview shows the included [paper plane](skills/youtube-video/assets/example-strokes.json) against charcoal. The actual MOV has a transparent background, ready to layer over footage.

The optional [renderer](skills/youtube-video/scripts/render_strokes.py) uses Python 3.9 or newer, Pillow 9.1 or newer and FFmpeg with the `prores_ks` encoder. With FFmpeg on your path, run these commands from the repository root in a Python virtual environment.

```sh
python3 -m pip install "Pillow>=9.1"
python3 skills/youtube-video/scripts/render_strokes.py skills/youtube-video/assets/example-strokes.json plane.mov --fps 30000/1001 --frames 90 --draw-frames 58 --fade-frames 8
```

Import `plane.mov` into Resolve, set its alpha mode to **Straight**, and place it on a track above the camera. Use a new output filename for each run. To draw directly in Resolve, follow the [Fusion guide](skills/youtube-video/references/visuals.md).
