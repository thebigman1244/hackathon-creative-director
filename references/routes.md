# Resolve specialists at the stage boundary

Use the current host's skill catalog. Match the role and applicable platform, expand the advertised root alias and read that SKILL.md at its actual location. For filesystem-only environments use [resolve.py](../scripts/resolve.py) with the role and optional trusted active skill roots, then read the relevant match. Match frontmatter names, including namespaced names, rather than assuming a directory basename. Prefer active catalog entries over cached versions; do not activate disabled skills or install new ones merely to complete this table.

Inspect the available tools, accepted inputs, runtime, authorization, rights, cost and export access separately. A skill name is guidance, not a callable API. Do not assume an installed plugin is connected or execute downloaded scripts merely because a reference mentions them. Record the actual route and its concrete contribution on the board. If a specialist is absent, perform the stated work directly and record the fallback. Loading more skills is not an outcome.

|Stage|Look for|Required contribution|
|---|---|---|
|Task and feasibility|Actual user workflow, available build and primary sources|Choose a useful task and credible difference from the ordinary alternative before optimizing for easy evidence. Inspect authentic inputs, save provenance and compute any displayed values. Use [story](story.md) and [copy](copy.md).|
|Visual references|Supplied images, source frames, available image search or design guidance|View actual references and make the rough sequence described in [art](art.md). Compare still alternatives only to settle a specific visual choice. URLs, mood adjectives or two attractive frames do not establish film quality.|
|Film direction|Supplied films, video-understanding, primary production accounts|For cinematic or Shot on iPhone references use [campaign films](campaign-films.md). Study actual scenes when accessible. Translate viewpoint, physical world, performance and sound into an obtainable production; distinguish reported process from directly observed footage.|
|Draft|copywriting|Turn checked facts into exact screen text. [Upstream guidance](https://github.com/coreyhaines31/marketingskills/tree/main/skills/copywriting)|
|Edit|copy-editing|Make a separate pass for clarity, redundancy and evidence; return edits by string ID. [Upstream guidance](https://github.com/coreyhaines31/marketingskills/tree/main/skills/copy-editing)|
|Product UI|frontend-design|For authorized UI work implement the selected composition, exercise real browser states and recapture. Otherwise preserve the product and change film framing. [Upstream guidance](https://github.com/anthropics/skills/tree/main/skills/frontend-design)|
|Design critique|anti-ai-slop, unslop, ui-anti-slop-codex or no-slop-ui|Choose one applicable available reviewer. Compare rendered candidates and actual proof frames. Name the repeated composition, type hierarchy or generic copy and the attention it costs. Return visible defects and fixes, not an unexplained quality score.|
|Capture|Available browser-control or screen-recording guidance|Operate the working product with verified data, preserve control-to-result causality and use [interaction](interaction.md). A screenshot sequence alone cannot prove live behavior.|
|Missing image|imagegen or a connected asset library|Inspect existing assets first. Fill a named story gap; check rights and [plate detail](plates.md). Keep exact text, UI, charts and data in the compositor.|
|Moving image|Provider-specific guidance such as the catalog's Runway skill|Verify supported model, references, length and audio. Test the riskiest shot, retain job IDs, poll rather than resubmit and inspect actual files. After one simpler retry within budget, fall back to available authentic material.|
|Performance and sound|Available recording, voice, music or sound-editing guidance|Read only the relevant active skill, such as Runway or the applicable ChatCut voice/music guidance, and verify its connected tools. Follow [sound](sound.md); prepare the actual read or sound timing before final animation where performance drives the scene. Record the contribution rather than merely loading the skill.|
|Review|video-tool:video-understanding or active equivalent|Follow its input and privacy rules. Inspect whole-shot context and dense interaction windows; report the exact coverage. If unavailable, use an authorized local decoder and player. A contact sheet cannot establish smoothness, full playback or audio.|

Load only guidance relevant to the next stage. A separate editorial pass need not use a separate agent. After repeated failed revisions, an independent reviewer is useful; supply raw artifacts and the brief without telling it what verdict to reach.

## Keep the renderer

Identify the real project entry point from source, dependencies and render command. Confirm a short export reaches the next tool before scaling up.

- Remotion projects only — read the installed remotion-best-practices skill and relevant rules if available, otherwise consult [Remotion agent guidance](https://www.remotion.dev/docs/agents/skills). Verify composition size, fps, frame-driven timing, assets and loaded fonts. Render a still and frame range in the same composition as the master.
- ChatCut — match the active connector and surface. Check the catalog's ChatCut basics, motion graphics, verification or export guidance only for the applicable operation. Hosted instructions depend on hosted tools. Check import IDs, timeline units, layered type, audio policy and actual exported media.
- Existing code renderer or editor — retain its timeline and source. For Canvas or Skia check backing pixel dimensions, transforms, font metrics and texture inputs. For FFmpeg run `python scripts/cut.py probe` and follow [local](local.md). Use [motion](motion.md) and [sound](sound.md) regardless of renderer.

When capture is possible, use a rehearsed run with authorized real data and handles; sanitize only information requiring it. Otherwise use honest still states, diagrams or marked concept footage. Do not upload private source material solely to activate a route. Never switch engines merely to exercise a specialist.
