# Local rendering and verification

Use Python 3.11+ with FFmpeg on PATH or imageio-ffmpeg. Run from the skill directory with absolute project paths. Keep plans beside trusted local square-pixel SDR media outside the skill. Run `python scripts/cut.py probe`. Check filters and encoders. Use a compatible editor if unavailable.

## Optional shot compositor

Run `python scripts/layers.py shot.json shot.mp4` for a delivery-size plate with independent masked PNG layers. Example shot.json follows.

```json
{"size":[3840,2160],"plate":"location.png","seconds":3,"fps":30,"layers":[
  {"file":"foreground.png","xy":[-40,0],"to":[0,0],"move":0.8},
  {"file":"headline.png","xy":[220,180],"at":0.8,"until":3}
]}
```

Use oversized foreground cutouts with edge clearance. Rasterize vector artwork at final pixel size with transparency. Layers stack in order at integer pixel coordinates. Timing uses seconds relative to the shot. Motion eases between positions from at over move seconds then holds. Check for jitter, clipping and exposed seams. Use a full motion editor for tracked perspective, animated paths and subpixel motion. This cosine easing is a simple graphic-layer utility, not a natural cursor system. Capture real pointer actions and follow [interaction](interaction.md); do not default to moving a pointer PNG over still UI. The compositor does not choose a visual direction.

## Assemble

Run `python scripts/cut.py plan.json v1.mp4` with a fresh basename. Example excerpt after auditioning both stems follows.

```json
{
  "limit":10,"size":[3840,2160],"fps":30,
  "scenes":[{"file":"shot.mp4","seconds":3},{"file":"capture.mp4","in":1.5,"seconds":6.5}],
  "audio":[
    {"file":"bed.wav","role":"instrumental","vocal_free_checked":true,"gain":0.4},
    {"file":"tap.wav","role":"sfx","vocal_free_checked":true,"at":3.4}
  ]
}
```

Default UHD at 30 fps. Set size explicitly from the brief for both master and derivatives. The historical default applies only to omitted size. Times round per scene to frames. Leave margin under caps. PNG, JPEG and BMP hold still. Video trims from in without extending a short take. Hard cuts, fit and pad. Inspect borders. Cache lives in .shots beside the plan. Rebuild changed takes only. When enlargement is unavoidable add a scene limitation string naming original size, reason and impact. Retain source history even when no warning fires.

This helper discards clip sound. Extract and explicitly mix approved production sound, or use an editor that preserves it, when a scene depends on dialogue or location sound. Set audio_mode explicitly to vocal_free, silent, or speech_allowed from this brief. The helper's historical vocal_free default is not a creative policy. Instrumental, ambience and sfx tracks need vocal_free_checked true. Only speech_allowed accepts an extra speech track with content_checked true. Route audible voices appropriately rather than marking them vocal-free. Silent accepts no tracks. Check required stems separately. The flag records a listening check and cannot detect vocals. Set at in timeline seconds and gain as linear amplitude. Prepare fades upstream. Mix pads or trims to picture. Omit audio for silence. Optional captions are [start,end,text] rows for SRT. Optional burn requires subtitles support. Keep key typography in the composition.

## Verify each file

Run `python scripts/cut.py inspect v1.mp4`. It decodes the first video and optional first audio stream, reports width, height, fps, frame count, container seconds, audio stream count and available loudness readings. Uses ffprobe when installed, otherwise FFmpeg rounded metadata. For variable rates, rotation, multiple streams or strict limits inspect stream details separately with `ffprobe -v error -show_streams -show_format -of json v1.mp4` when available. Remove unexpected tracks. Flag missing or uncertain measurements. Verify the actual delivery file after any transcode. Follow [review](review.md).
