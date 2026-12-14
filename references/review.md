# Review the film, not the checklist

Identify the actual file and revision. Separate rough passages, masters and derivatives. Start with normal-speed viewing when supported, without the creator's rationale. State what was inspected. Sparse frames can locate issues; they do not establish continuous playback, smoothness or sound. If audio is inaccessible, say so and do not infer what narration explains.

## Three useful passes

**Story and evidence.** Can a first viewer identify the product, the user task, the meaningful change and the useful result? Does the demonstrated value survive comparison with the ordinary alternative? Inspect visible strings and implications against original inputs and behavior. Distinguish a prepared example from evidence of general operation. A real image and correct number do not by themselves establish a useful product or a functioning application. Keep scope and uncertainty readable. Valid UI labels are not automatically placeholders.

**Direction and pacing.** Inspect the sequence at full and likely viewing sizes. Identify where attention goes, what changes and what each hold allows the viewer to understand. Compare the actual sequence with the chosen direction and the user's specific objection. Name any static explanation that outlasts its information, repeated next-button progression, weak product identity, rushed operation, unreadable result or ending that loses the product. Preserve useful continuous proof and reading holds; do not add motion for its own sake. Two good stills cannot establish a good film.

For a campaign film also inspect the situation, viewpoint, physical continuity, performance and turning point using [campaign films](campaign-films.md). Judge a hold by what develops within it, including an observed reaction or tension, rather than by screen activity alone. Check that the story earns attention and the product proof supports the claimed consequence. Attractive context footage cannot repair absent functionality or an unconvincing use case.

For pointer footage use [interaction](interaction.md). Check travel, intended target, activation, response, crop transforms and settled reading separately. Do not call an app slow because the cursor travels slowly, or claim a cursor is fake from a prepared-looking workflow. Check relevant audio before shortening holds. For repeated rejected work use an independent reviewer when available, supplying the brief and raw video without the creator's self-assessment.

**Delivery and sound.** Follow [local](local.md) or equivalent. Check actual dimensions, aspect, frame rate, duration, streams, credits, missing assets, fonts, corrupt frames, tails and the brief's audio policy. Report export resolution separately from native source detail. Inspect the actual replacement after edits and any delivered derivatives. A filename, container resolution or source-code test establishes no artistic quality.

## Act on observations

Report each consequential finding with its source interval, visible problem, effect on the viewer, smallest useful edit and recheck result. Include the strongest remaining weakness even when the cut is technically clean. Distinguish completed fixes from recommendations. Do not manufacture faults or infer implementation failures from a recording alone.

Fix fabricated claims, unreadable critical information and delivery failures first. Then repair the most consequential editorial weakness. Rerender, inspect affected intervals and adjacent cuts, and review the replacement as a whole. If only samples were inspected, full playback remains unverified. Do not describe improved instructions or a new review record as a repaired master.

A numerical production score is not a release decision. Prefer a short judgment grounded in the actual sequence: what works, what remains weak, and what should change. Keep official judging estimates separate from factual checks and editorial opinion.

## Optional structured record

For a structured handoff use `python scripts/review.py template` and fill it from observations. This is a completeness aid, not an artistic test.

- Supply measured seconds, the real cap or agreed production bound, and an explicit audio mode: silent, speech_allowed or vocal_free. Use true only for verified factual or coverage checks. Explain inapplicable checks; unknown stays unknown.
- Record story, visual and technical coverage in passes. Identify the inspected master and intervals. Missing full playback or listening must not become true through a note.
- In design, record scope (new_or_rejected, established, limited_edit or source_locked), reason, viewed references, selected direction and actual render comparison. Alternatives are optional; name them only if they were used.
- In editorial, describe purpose, sequence, weakest_point and next_edit. These are timecoded judgments, not pass/fail booleans. For a new or rejected film, identify the rough playable sequence and what its review changed. For a limited edit, record the actual affected passage.
- For interaction.mode pointer, record timing, target_response and reading_hold. For none, explain why there is no pointer.
- Leave scores empty unless an explicit numerical comparison is useful. Legacy category scores are accepted only as optional subjective notes and never determine clearance.

Run `python scripts/review.py review.json`. Exit 0 means the record is complete with no failed recorded factual/coverage checks; it says nothing about whether the film is compelling. Exit 2 means recorded checks or evidence are missing, and 1 means invalid input. Apply the same distinction manually if Python is unavailable.
