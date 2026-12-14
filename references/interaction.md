# Capture useful interactions with natural pacing

Treat the pointer as the user's input, not as a cinematic object. Prefer the native pointer in a recording of the working product. Rehearse the shortest honest path from the chosen input to its result. Preserve actual application behavior, tooltips, errors and response time when those affect the claim. Follow [picture](picture.md) for scope and [copy](copy.md) for recorded, replayed and recreated status.

## Separate the five events

For each essential action record movement start, arrival at target, activation, first visible response and end of the settled reading hold. These are different events. Put time into understanding the result rather than stretching cursor travel to fill a shot.

Use the following as rehearsal estimates for ordinary desktop pointing, not universal timing rules or human-performance measurements:

- Try roughly 0.2–0.55 seconds for a nearby target and 0.35–0.75 for a longer traverse. Tiny targets, accessibility needs, touch input and genuine drag operations may need more time. Flag ordinary non-drag transit above about 0.8 seconds for review rather than automatically speeding it up.
- Let the pointer arrive accurately and settle briefly, often about 0.08–0.2 seconds, before a discrete click. Preserve a natural recorded gesture when it already reads well. Do not impose the same settle on every action.
- Show the actual response. Hold until a viewer can locate the changed region, read it and understand its significance. A number may need a short hold; a report row or comparison needs longer. Verify at playback size rather than padding every click by a fixed number of seconds.

At 24, 30 or 60 fps derive frame counts from the selected timing; never reuse frame numbers from another rate. Distinguish a dataset's replay speed from the recording's playback speed. A visible data-time multiplier does not disclose a sped-up interface.

## Keep intent legible

Use one pointer at a consistent size relative to the interface and crop. Check its hotspot, contrast and visibility after scaling. Avoid an oversized arrow, persistent glow, trail, repeated click rings or a cursor that floats across the scene with a long ease-in and ease-out.

Take a direct comfortable route. Avoid sightseeing over unrelated filters, accidental hover states and redundant moves after the result appears. Do not move the pointer, camera and explanatory labels at the same time. Arrive, act, reveal the consequence, then let the frame settle. Park once in unused space if necessary; leave it still during reading. Hide the pointer on independent title cards or deliberate cuts, not by silently erasing it midway through proof. Do not add random jitter or fake hesitation to imitate a person.

When controlling the real app through automation, trigger the actual control, wait for its real state change and capture it. Replace multi-second interpolated travel with shorter purposeful actions. Do not animate an arrow over a still and call it a live demonstration. For an explicitly permitted recreation, map actions to verified source behavior, disclose the recreation and transform the pointer with the same crop/zoom as the UI. The generic easing in layers.py is for graphic layers; it is not a cursor-capture system.

## Repair timing honestly

Prefer recapturing a clumsy gesture from the real app. If only footage is available, remove idle handles or use a deliberate cut while preserving the cause-and-effect sequence. Do not accelerate a whole operation to imply better product latency. Disclose removed waits when speed would reasonably be inferred; keep an uncut proof interval when responsiveness is part of the claim. For a source-locked edit, explain a remaining capture limitation rather than fabricating missing states.

Avoid spending several seconds traversing a screen and then rushing the actual result. Preserve longer holds when the content needs reading. On a final report, stop moving once the relevant row or value is clear.

## Inspect motion as motion

Watch the representative interaction at normal speed, then inspect a dense short window around arrival, activation and response. Use video-understanding when available and follow its inspection rules. Sparse overview frames can locate a problem but cannot establish click timing or smoothness. Confirm every shown target, actual state change, cursor scale and settled hold; check both sides of edits and crop transforms.

Log measured or bounded times and distinguish observation from inference. A pointer over a button does not by itself prove a click. A fast visible response should not be described as lag because the pointer travelled slowly beforehand. Do not claim full playback or smooth motion from a contact sheet. Recheck the exported replacement, not just the timeline.
