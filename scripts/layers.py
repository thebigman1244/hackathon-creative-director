"""Composite delivery-size plates and animated alpha PNGs. Python 3.11+."""
import json
from pathlib import Path
import sys
from cut import run, number, source, inspect


def coordinate(a, b, start, end):
    if not all(type(x) is int for x in (a, b)):
        raise ValueError("Use integer pixel coordinates")
    if a == b:
        return str(a)
    if end <= start:
        raise ValueError("Motion requires two distinct frame times")
    return f"{a}+({b-a})*(1-cos(PI*clip((t-{start})/{end-start},0,1)))/2"


def render(plan, out):
    d = json.loads(plan.read_text(encoding="utf-8-sig"))
    w, h = d.get("size", [3840, 2160])
    if any(type(n) is not int or n <= 0 or n % 2 for n in (w,h)):
        raise ValueError("Use positive even composition dimensions")
    fps = d.get("fps", 30)
    if type(fps) is not int or fps <= 0 or out.exists() or out.suffix.lower() != ".mp4":
        raise ValueError("Use a fresh MP4 and positive integer fps")
    frames = round(number(d["seconds"])*fps)
    if frames < 1 or not d["layers"]:
        raise ValueError("Empty composition")
    args, graph = [], []
    for i, layer in enumerate([{"file": d["plate"]}] + d["layers"]):
        path = (plan.parent/layer["file"]).resolve(strict=True)
        if path.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
            raise ValueError("Use still layers")
        args.extend(["-loop", 1, "-framerate", fps, "-i", path])
        if not i:
            plate = source(path, (w,h))
            if (plate["width"], plate["height"]) != (w, h):
                raise ValueError("Prepare a delivery-size plate with documented source history")
            graph.append("[0:v]format=rgba[b0]")
            continue
        start = number(layer.get("at", 0))
        end = number(layer.get("until", frames/fps))
        move = number(layer.get("move", 0))
        if not start < end <= frames/fps or start+move > end:
            raise ValueError("Layer timing outside shot")
        x, y = layer.get("xy", [0, 0])
        u, v = layer.get("to", [x, y])
        X = coordinate(x, u, start, start+move)
        Y = coordinate(y, v, start, start+move)
        graph.append(f"[b{i-1}][{i}:v]overlay=x='{X}':y='{Y}':format=rgb:"
                     f"enable='gte(t,{start})*lt(t,{end})'[b{i}]")
    run("-n", *args, "-filter_complex", ";".join(graph), "-map", f"[b{i}]",
        "-frames:v", frames, "-an", "-pix_fmt", "yuv420p", "-c:v", "libx264",
        "-crf", 12, "-preset", "veryfast", out)
    stats = inspect(out)
    if (stats["width"], stats["height"], stats["fps"], stats["frames"]) != (w, h, fps, frames):
        raise ValueError(f"Check render {stats}")
    print(json.dumps(stats))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Use layers.py shot.json new.mp4")
    render(*[Path(x).resolve() for x in sys.argv[1:]])
