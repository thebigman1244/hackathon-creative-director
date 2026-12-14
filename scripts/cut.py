"""Local, frame-counted assembly. See references/local.md."""
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def ffmpeg():
    binary = shutil.which("ffmpeg")
    if binary:
        return binary
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def run(*args, cwd=None):
    result = subprocess.run([ffmpeg(), "-nostdin", "-hide_banner", "-xerror",
                             *map(str, args)], cwd=cwd, capture_output=True,
                            encoding="utf8", errors="replace")
    if result.returncode:
        raise ValueError(result.stderr[-1600:])
    return result.stdout + result.stderr


def number(value):
    if type(value) not in (float, int) or not math.isfinite(value) or value < 0:
        raise ValueError(f"Invalid nonnegative number {value!r}")
    return value


def stamp(t):
    hours, ms = divmod(round(t * 1000), 3600000)
    minutes, ms = divmod(ms, 60000)
    seconds, ms = divmod(ms, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02},{ms:03}"


def source(path, target=(3840, 2160)):
    log = run("-i", path, "-map", "0:v:0", "-frames:v", 1, "-vf", "showinfo",
              "-an", "-f", "null", "-")
    match = re.search(r"showinfo.*?\bs:(\d+)x(\d+)", log)
    if not match:
        raise ValueError(f"No decoded picture in {path}")
    w, h = map(int, match.groups())
    return dict(file=str(path), width=w, height=h,
                fit_scale=min(target[0]/w, target[1]/h),
                fill_scale=max(target[0]/w, target[1]/h),
                provenance="requires source history")


def inspect(path):
    log = run("-i", path, "-map", "0:v:0", "-map", "0:a:0?",
              "-af", "ebur128=peak=true", "-fps_mode", "passthrough",
              "-progress", "pipe:1", "-f", "null", "-")
    frames = int(re.findall(r"^frame=(\d+)", log, re.M)[-1])
    duration = float(re.search(r"Duration: (\d+):(\d+):([\d.]+)", log)[3])
    h, m = re.search(r"Duration: (\d+):(\d+):", log).groups()
    result = dict(frames=frames, seconds=3600*int(h)+60*int(m)+duration)
    streams = log.split("Stream mapping:")[0]
    video = next(line for line in streams.splitlines() if "Stream #" in line and "Video:" in line)
    width, height = re.search(r",\s+(\d+)x(\d+)\b", video).groups()
    rate = re.search(r"([\d.]+) fps", video)
    result.update(width=int(width), height=int(height), fps=float(rate[1]) if rate else None,
                  audio_streams=len(re.findall(r"Stream #.*Audio:", streams)),
                  metadata="FFmpeg rounded input metadata")
    if shutil.which("ffprobe"):
        raw = subprocess.check_output(["ffprobe", "-v", "error", "-show_streams",
                                       "-show_format", "-of", "json", str(path)])
        info = json.loads(raw)
        v = next(x for x in info["streams"] if x["codec_type"] == "video")
        a, b = map(int, v["avg_frame_rate"].split("/"))
        result.update(width=v["width"], height=v["height"], fps=a/b if b else None,
                      seconds=float(info["format"]["duration"]), metadata="ffprobe average fps")
    for name, pattern in [("LUFS", r"I:\s+(\S+) LUFS"), ("dBTP", r"Peak:\s+(\S+) dBFS")]:
        values = re.findall(pattern, log)
        if values:
            result[name] = values[-1]
    return result


def build(plan, out):
    data = json.loads(plan.read_text(encoding="utf-8-sig"))
    if out.suffix.lower() != ".mp4" or out.exists() or out.with_suffix(".srt").exists():
        raise ValueError("Use a fresh .mp4 basename")
    w, h = data.get("size", [3840, 2160])
    fps = data.get("fps", 30)
    if any(type(n) is not int or n <= 0 for n in (w, h, fps)) or w % 2 or h % 2:
        raise ValueError("Use even dimensions and positive integer fps")
    scenes = data["scenes"]
    frames = [round(number(s["seconds"])*fps) for s in scenes]
    total = sum(frames)/fps
    cap = number(data["limit"])
    if not frames or min(frames) < 1 or total > cap:
        raise ValueError("Empty scene or runtime exceeds limit")
    cues, last = [], 0
    for i, (a, b, line) in enumerate(data.get("captions", []), 1):
        if not last <= number(a) < number(b) <= total or not line.strip() or stamp(a)==stamp(b):
            raise ValueError(f"Invalid cue {i}")
        last = b
        if len(line)/(b-a)>17 or len(line.splitlines())>2 or any(len(x)>42 for x in line.splitlines()):
            print(f"Check readability of cue {i}", file=sys.stderr)
        cues.append(f"{i}\n{stamp(a)} --> {stamp(b)}\n{line.strip()}\n\n")
    if data.get("burn") and not cues:
        raise ValueError("Burn requested without captions")
    mode = data.get("audio_mode", "vocal_free")
    if mode not in ("vocal_free", "silent", "speech_allowed") or (mode == "silent" and data.get("audio")):
        raise ValueError("Invalid audio mode or tracks in silent plan")
    for track in data.get("audio", []):
        if mode == "speech_allowed" and track.get("role") == "speech" and track.get("content_checked") is True:
            continue
        if track.get("role") not in ("instrumental", "sfx", "ambience") or track.get("vocal_free_checked") is not True:
            raise ValueError("Require auditioned vocal-free instrumental, sfx or ambience")
    sources = []
    for scene in scenes:
        report = source((plan.parent / scene["file"]).resolve(strict=True), (w, h))
        report["limitation"] = scene.get("limitation", "")
        if report["fit_scale"] > 1 and not str(report["limitation"] or "").strip():
            raise ValueError(f"Upscale requires explicit limitation or replacement: {report}")
        sources.append(report)
    cache = plan.parent / ".shots"
    cache.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        folder = Path(tmp).resolve()
        if cues:
            (folder/"text.srt").write_text("".join(cues), encoding="utf8")
        listing = []
        for scene, count in zip(scenes, frames):
            src = (plan.parent / scene["file"]).resolve(strict=True)
            start = number(scene.get("in", 0))
            with src.open("rb") as f:
                digest = hashlib.file_digest(f, "sha256").hexdigest()
            still = src.suffix.lower() in {".png", ".jpg", ".jpeg", ".bmp"}
            key = hashlib.sha256(str((digest, start, count, w, h, fps, still, 2)).encode()).hexdigest()
            clip = cache / (key+".mp4")
            if not clip.exists():
                raw = folder/"shot.mp4"
                opts = ["-loop", 1, "-framerate", fps] if still else ["-ss", start]
                vf = (f"fps={fps},scale={w}:{h}:force_original_aspect_ratio=decrease:"
                      f"flags=lanczos:force_divisible_by=2,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p")
                run(*opts, "-i", src, "-map", "0:v:0", "-an", "-vf", vf,
                    "-frames:v", count, "-c:v", "libx264", "-crf", 14, "-preset", "veryfast", raw)
                if inspect(raw)["frames"] != count:
                    raise ValueError(f"Short take {src.name}, need {count} frames from {start}s")
                shutil.move(raw, clip)
            listing.append("file '" + clip.as_posix().replace("'", "'\\''") + "'\n")
        (folder/"list.txt").write_text("".join(listing), encoding="utf8")
        args = ["-f", "concat", "-safe", 0, "-i", "list.txt"]
        filters, mix = [], []
        for i, track in enumerate(data.get("audio", []), 1):
            src = (plan.parent/track["file"]).resolve(strict=True)
            delay = number(track.get("at", 0))
            gain = number(track.get("gain", 1))
            if delay >= total:
                raise ValueError("Audio begins outside cut")
            args.extend(["-i", src])
            filters.append(f"[{i}:a]aresample=48000,asetpts=PTS-STARTPTS,volume={gain},"
                           f"adelay={round(delay*1000)}:all=1[a{i}]")
            mix.append(f"[a{i}]")
        args += ["-map", "0:v:0"]
        if mix:
            filters.append("".join(mix)+f"amix=inputs={len(mix)}:normalize=0,apad,"
                           f"atrim=duration={total},alimiter=limit=0.82:level=false:latency=1[m]")
            args += ["-filter_complex", ";".join(filters), "-map", "[m]", "-c:a", "aac",
                     "-ar", 48000, "-b:a", "192k"]
        if data.get("burn"):
            args += ["-vf", "subtitles=text.srt:force_style='FontSize=17,Outline=1,MarginV=18'"]
        run(*args, "-c:v", "libx264", "-crf", 17, "-preset", "veryfast",
            "-r", fps, "-movflags", "+faststart", "cut.mp4", cwd=folder)
        stats = inspect(folder/"cut.mp4")
        stats["sources"] = sources
        if (stats["width"], stats["height"], stats["fps"]) != (w, h, fps):
            raise ValueError(f"Export format mismatch {stats}")
        if stats["frames"] != sum(frames) or stats["seconds"] > cap:
            raise ValueError(f"Check cut length or leave more margin {stats}")
        if mix and stats.get("LUFS", "-70.0") in ("-70.0", "-inf"):
            raise ValueError("Expected audio but measured silence")
        if cues:
            shutil.move(folder/"text.srt", out.with_suffix(".srt"))
        shutil.move(folder/"cut.mp4", out)
        print(json.dumps(stats))


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["probe"]:
            print(ffmpeg())
            for group, names in [("-filters", ["subtitles", "fps", "scale", "ebur128", "alimiter"]),
                                 ("-encoders", ["libx264", "aac"])]:
                listing = run(group)
                print({name: name in listing for name in names})
        elif len(sys.argv)>=3 and sys.argv[1]=="source":
            print(json.dumps([source(Path(x).resolve()) for x in sys.argv[2:]], indent=2))
        elif len(sys.argv)==3 and sys.argv[1]=="inspect":
            print(json.dumps(inspect(Path(sys.argv[2]).resolve())))
        elif len(sys.argv)==3:
            build(*[Path(x).resolve() for x in sys.argv[1:]])
        else:
            sys.exit("Use probe | source files... | inspect cut.mp4 | plan.json new.mp4")
    except (ValueError, KeyError, TypeError, OSError, ImportError, IndexError, AttributeError) as error:
        sys.exit(f"Cut failed: {error}")
