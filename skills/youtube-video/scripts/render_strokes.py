#!/usr/bin/env python3
"""Render ordered M/L/C brush paths to a silent, white, straight-alpha ProRes MOV."""

import argparse
from bisect import bisect_left
from fractions import Fraction
import json
import math
from pathlib import Path
import random
import re
import shutil
import subprocess
import tempfile

from PIL import Image, ImageChops, ImageDraw


TOKEN = re.compile(r"[MLC]|[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?")
SCALE = 2  # Supersample the brush silhouette and its partial bristle edges.


def path_points(path, canvas):
    """Flatten a single absolute move/line/cubic path; return its arc lengths."""
    if not isinstance(path, str) or TOKEN.sub("", path).strip(" ,\t\r\n"):
        raise ValueError("use explicit absolute M, L and C commands in each path")
    tokens = iter(TOKEN.findall(path))

    def point():
        try:
            xy = float(next(tokens)), float(next(tokens))
        except (StopIteration, ValueError) as exc:
            raise ValueError("each path command needs complete coordinate pairs") from exc
        if not all(0 <= v <= limit for v, limit in zip(xy, canvas)):
            raise ValueError("path coordinates and control points must lie within the canvas")
        return xy

    if next(tokens, None) != "M":
        raise ValueError("each stroke starts with one M command")
    points = [point()]
    for command in tokens:
        start = points[-1]
        if command == "L":
            points.append(point())
        elif command == "C":
            a, b, end = point(), point(), point()
            length = math.dist(start, a) + math.dist(a, b) + math.dist(b, end)
            steps = max(2, math.ceil(length / 3))
            for step in range(1, steps + 1):
                t = step / steps
                weights = ((1-t)**3, 3*(1-t)**2*t, 3*(1-t)*t*t, t**3)
                points.append(tuple(sum(w * x for w, x in zip(weights, axis))
                                    for axis in zip(start, a, b, end)))
        else:
            raise ValueError("after M, use explicit L or C commands; split pen lifts into strokes")
    unique = [points[0]]
    lengths = [0.0]
    for xy in points[1:]:
        distance = math.dist(unique[-1], xy)
        if distance > 0:
            unique.append(xy)
            lengths.append(lengths[-1] + distance)
    if lengths[-1] < 1:
        raise ValueError("a stroke needs at least one pixel of length")
    return unique, lengths


def brush_segments(stroke, canvas, rng):
    """Precompute each nib cross-section and fixed streaks of split bristles."""
    points, lengths = path_points(stroke["path"], canvas)
    width = stroke["width"]
    weight = stroke["weight"]
    if any(type(v) not in (float, int) or not math.isfinite(v) or v <= 0
           for v in (width, weight)) or width > min(canvas):
        raise ValueError("use a positive brush width within the canvas and a positive timing weight")
    count = max(2, math.ceil(lengths[-1] / 1.35))
    phase = rng.uniform(0, math.tau)
    bristles = []
    for _ in range(max(3, round(width * .8))):
        begin = rng.uniform(.02, .83)
        bristles.append((begin, begin + rng.uniform(.08, .28),
                         rng.choice((-1, 1)) * rng.uniform(.22, .44), rng.randint(55, 165)))
    sections = []
    for i in range(count + 1):
        u = i / count
        distance = lengths[-1] * u
        j = max(1, min(len(lengths) - 1, bisect_left(lengths, distance)))
        x, y = points[j-1]
        dx, dy = points[j][0] - x, points[j][1] - y
        step = lengths[j] - lengths[j-1]
        along = (distance - lengths[j-1]) / step
        nx, ny = -dy / step, dx / step
        wobble = .34 * math.sin(phase + distance / 19) + .17 * math.sin(distance / 7)
        x, y = x + along*dx + wobble*nx, y + along*dy + wobble*ny
        pressure = min(1.0, .12 + u / .13, .08 + (1-u) / .2)
        nib = width * pressure * (.7 + .3*abs(.94*nx + .34*ny)) * (1 + .05*math.sin(phase + 8*u))
        sections.append((x*SCALE, y*SCALE, nx*nib*SCALE, ny*nib*SCALE))
    return sections, bristles, weight


def nib_point(section, offset):
    x, y, dx, dy = section
    return x + offset*dx, y + offset*dy


def draw_segment(draw, start, end, progress, bristles):
    draw.polygon([nib_point(start, -.5), nib_point(end, -.5),
                  nib_point(end, .5), nib_point(start, .5)], fill=250)
    for begin, finish, offset, opacity in bristles:
        if begin <= progress <= finish:
            draw.line([nib_point(start, offset), nib_point(end, offset)], fill=opacity, width=1)


def render_masks(strokes, canvas, frames, draw_frames, fade):
    size = tuple(d * SCALE for d in canvas)
    finished = Image.new("L", size)
    # Texture is fixed in drawing space so deposited pigment never shimmers.
    rng = random.Random(3901)
    grain = Image.frombytes("L", size, rng.randbytes(size[0] * size[1])).point(
        [50 + 18*i if i < 6 else 242 + i//20 for i in range(256)])
    weight_sum = sum(weight for _, _, weight in strokes)
    running_weight = 0.0
    end_frame = 0
    last_held = None
    for index, (sections, bristles, weight) in enumerate(strokes):
        # Reserve at least one frame for every path, distributing the rest by weight.
        start_frame = end_frame
        running_weight += weight
        end_frame = index + 1 + round((draw_frames - len(strokes)) * running_weight / weight_sum)
        layer = Image.new("L", size)
        pen = ImageDraw.Draw(layer)
        segments = len(sections) - 1
        painted = 0
        for f in range(start_frame, end_frame):
            progress = (f-start_frame+1) / (end_frame-start_frame)
            eased = progress - .065*math.sin(progress*math.tau)
            stop = min(segments, max(1, round(segments * eased)))
            for i in range(painted, stop):
                draw_segment(pen, sections[i], sections[i+1], (i+1)/segments, bristles)
            painted = stop
            combined = ImageChops.lighter(finished, layer)
            textured = ImageChops.multiply(combined, grain)
            last_held = textured.resize(canvas, Image.Resampling.LANCZOS)
            yield last_held
        finished = combined
    for _ in range(draw_frames, frames-fade):
        yield last_held
    for f in range(fade):
        yield last_held.point(lambda opacity: round(opacity*(fade-f-1)/fade))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--fps", required=True, type=Fraction)
    parser.add_argument("--frames", required=True, type=int)
    parser.add_argument("--draw-frames", type=int, help="frames for drawing; default about 70%%")
    parser.add_argument("--fade-frames", type=int, help="frames for exit; default about 0.17 seconds")
    args = parser.parse_args()
    try:
        data = json.loads(args.drawing.read_text())
        canvas = data["canvas"]
        if not isinstance(canvas, list) or len(canvas) != 2 or any(
                type(d) is not int or not 2 <= d <= 4096 for d in canvas):
            raise ValueError("canvas needs two integer dimensions between 2 and 4096")
        canvas = tuple(canvas)
        if not isinstance(data["strokes"], list) or not data["strokes"]:
            raise ValueError("supply at least one stroke")
        if args.fps <= 0 or args.frames < 3:
            raise ValueError("use positive fps and at least three frames")
        fade = args.fade_frames
        if fade is None:
            fade = max(1, min(args.frames//6, round(float(args.fps)/6)))
        draw = args.draw_frames
        if draw is None:
            draw = min(args.frames-fade-1, max(len(data["strokes"]), round(args.frames*.7)))
        if draw < len(data["strokes"]) or fade < 1 or draw + fade >= args.frames:
            raise ValueError("allow at least one frame per path, one held frame and one fade frame")
        rng = random.Random(3901)
        strokes = [brush_segments(s, canvas, rng) for s in data["strokes"]]
        if args.output.suffix.lower() != ".mov" or args.output.exists():
            raise ValueError("output must be a new .mov file")
        with tempfile.TemporaryDirectory(dir=args.output.parent, prefix=".paint-") as scratch:
            temp = Path(scratch) / "overlay.mov"
            command = ["ffmpeg", "-v", "error", "-f", "rawvideo", "-pixel_format", "rgba",
                       "-video_size", f"{canvas[0]}x{canvas[1]}", "-framerate", str(args.fps),
                       "-i", "pipe:0", "-an", "-c:v", "prores_ks", "-profile:v", "4444",
                       "-pix_fmt", "yuva444p10le", "-alpha_bits", "16", str(temp)]
            white = Image.new("RGBA", canvas, (255, 255, 255, 0))
            with subprocess.Popen(command, stdin=subprocess.PIPE) as process:
                with process.stdin as pipe:
                    for alpha in render_masks(strokes, canvas, args.frames, draw, fade):
                        white.putalpha(alpha)
                        pipe.write(white.tobytes())
                if process.wait() != 0:
                    raise ValueError("FFmpeg could not encode the paint animation")
            # Exclusive create also prevents a concurrent invocation from overwriting.
            with args.output.open("xb") as dest:
                try:
                    with temp.open("rb") as source:
                        shutil.copyfileobj(source, dest)
                    dest.flush()
                except BaseException:
                    args.output.unlink(missing_ok=True)
                    raise
    except (OSError, ValueError, TypeError, KeyError, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
