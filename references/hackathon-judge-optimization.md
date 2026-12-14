# Hackathon Judge Optimization Engine

Use before scripting and again on the rendered cut. Keep working notes internal unless requested. For a constrained deliverable return only the requested format. For an existing edit focus on affected claims. Rapid mode can use one compact table and all three finishing passes in one session. Do not spend the deadline generating paperwork.

## 1. Find the decision the judges must make

Read official rules, scorecard, track and theme for this edition. Save source, date, exact weights or point maxima, required demonstrations, eligibility gates, AI disclosures, cap and tie rules. Resolve conflicts against current official materials. Keep gate failures separate from weighted scores. With only named criteria, review them qualitatively or mark any equal-weight estimate explicitly unofficial. Never invent event weights. With no rubric use concise qualitative panel objections; use the fallback estimate only when a numerical comparison is requested or materially useful. Identify the intended user, costly task, consequence, existing alternative and the smallest visible change worth demonstrating.

Trace the architecture from input through the team's own code to persisted or visible output. Identify external services, borrowed components, manual steps and test doubles. Inspect available repositories and diffs, README, diagrams, technical specs, screenshots, recordings, tests, logs and sample datasets. Match versions. Documentation describes intent. A screenshot proves a state. A passing unit test verifies only the tested contract. A recorded run cannot establish a live integration today. Prefer a safe reproducible local example when available. Avoid exposing credentials or personal data.

## 2. Build the claim matrix

Extend the existing board in working notes. Give each atomic assertion an ID. Include visual implications, headlines and comparative claims.

|ID and exact assertion|Criterion|Source locator, version and input|Status and scope|Allowed wording and visible qualifier|Shot and time|
|---|---|---|---|---|---|
|C1 repeated A7 skipped|Functionality|local run log line 2, A7 twice|verified for fixture|One retry skipped · local test|S3 at 10s|
|C2 cloud delivery|Integration|stub returns success|mock|Simulated response, no delivery claim|omit|

Use four states per claim. **Verified** requires implemented behavior with directly inspected evidence for the stated scope. **Unverified** means implementation exists but execution or result lacks confirmation. Show inspected code as code only. **Mock** covers simulated behavior. Label it in frame for the full relevant interval. **Planned** covers conceptual or future work. Use future tense and a roadmap label. A brief reporting a run is an attributed account only. Without inspected artifacts or direct observation, keep it outside verified behavior and label any depiction illustrative. Quarantine unknown or contradictory claims until resolved. A verified algorithm can operate on synthetic data while its integration remains mocked. Split these claims. Preserve meaning across cuts and captions using the [disclosure rules](copy.md). For performance require metric definition, baseline, method, sample size and comparable conditions. No generalization from one trial.

## 3. Rank before choosing the hero shot

Settle the concept's user value against its simplest ordinary alternative before ranking features. For a compact film compare candidates qualitatively on usefulness, demonstrability and credibility. If numerical prioritization will help, use the optional axes below: score 0 absent, 1 weak, 2 partial, 3 strong, 4 directly compelling, with a concrete reason for each number.

- Technical sophistication T — concrete implementation difficulty resolved by the team.
- Originality O — supported difference from a named, documented alternative. Unknown earns zero.
- Usefulness U — importance of the specific user decision improved.
- Demonstrability D — can the viewer follow the action and check the result within the cap?
- Relevance R — weighted share of event criteria the evidence addresses. Rate coverage per criterion 0–4 and take its weighted mean. Without weights use a labeled judgment.
- Credibility C — strength and reproducibility of the inspected evidence.

Rank by (T + O + U + D + 2R + C) / 7. Break ties on C, then D, then shorter proof. Record top three with claim IDs and limitations, or fewer if that is all the project supports. Select the strongest useful, verified and demonstrable candidate as centerpiece; do not let an easily calculated metric compensate for an unresolved reason to use the product. If a stronger candidate is unverified, try one bounded verification and rerank. Without verified behavior, make an explicitly labeled prototype cut only when the requested scope permits a prototype. For a requested working demo, finish a small real workflow or report the implementation blocker; a prototype label does not fulfill that request. Never promote visual polish into technical credit.

For differentiation, compare the same input and task against a documented competitor or a reproducible simple baseline. Show the baseline result, the changed implementation step, and resulting difference. Label a toy baseline as such. Ask which outcome the baseline cannot produce under these conditions and why. If evidence is thin, say differentiation is unestablished internally and demonstrate the specific design decision without superiority claims.

## 4. Turn evidence into pictures

For a direct competition demonstration, establish the product's job early and reserve enough uninterrupted time for the required proof. For a narrative campaign film, establish a specific subject and situation, then place product evidence where it causes the decisive change. Follow official submission requirements without imposing a universal three-second reveal. Choose one evidence row below when applicable.

|System|What to show|What to avoid implying|
|---|---|---|
|Agent orchestration|Request ID → actual tool calls and returned records → chosen action and human approval|Invented reasoning or autonomous completion after manual work|
|ML prediction|Held-out input → model version and score → observed label and resulting decision|One example establishes accuracy|
|Computer vision|Original frame → same frame with real detections → verified count or miss|An editorial overlay is model output|
|Streaming|Timestamped event → matched processing log → changed view with clock basis|A replay proves live latency|
|Robotics|Command → sensor reading → continuous physical response and endpoint|Multiple attempts form a single run|
|Developer tool|Minimal failing example → relevant code or trace → rerun with same input|Correlation establishes root cause|
|Defensive security|Sanitized fixture log → detection rule match → reviewed alert|An alert proves prevention|
|Scientific software|Dataset provenance and units → transformation → comparison with reference and uncertainty|A visualization validates a discovery|
|Complex SaaS|One record ID → real permission or workflow transition → downstream state|A stub proves external delivery|

Use real recordings for interactions, close-ups for decisive state changes, terminal or code for invisible logic and logs, and charts with units for comparisons. Animate an architecture diagram only to explain an unseen handoff, anchored to matching trace IDs. Label diagrams as explanatory. Generated context can establish stakes where original media is absent. Never use a generated interface as proof. Show why the step matters through the next visible consequence. Use short on-screen explanations for thresholds, provenance and silent viewing.

## 5. Budget attention

Set the usable total from the requested duration, event cap and export margin. Reserve sufficient readable proof for required claims. Allocate the remaining time according to the chosen form and the most consequential unanswered question. A beat can earn its time through character, place, tension, a change in understanding or checkable product evidence. Give factual claims a source; do not require a claim ID or new statistic for every narrative shot. Delete repetition before speeding up. Reorder, combine or overlap functions freely.

For a 40-second ceiling, two possible 38-second budgets in seconds are shown below. These are functions, not a shot sequence.

|Project|Problem|Introduction|Core action|Technical difference|Value|Close|
|---|---:|---:|---:|---:|---:|---:|
|Developer tool|3|3|14|11|4|3|
|Community impact|6|3|11|6|9|3|

Open on a specific situation, consequence, anomaly or result that needs explaining. Resolve the opening with a visible reason to care. When silent viewing is required, test the muted version for purpose and mechanism; otherwise assess the intended performance and sound as well. Compare alternative reveals only when the structure is unresolved. Check that required criteria have inspectable evidence within the cap. Do not optimize facts per second: comprehension, interest and credible proof determine whether the sequence works.

## 6. Simulate the panel on the export

Reuse the first watch from [finishing review](review.md). If only excerpts are available, limit observations to those excerpts. Capture three separate assessments, each with a time, specific observation, strongest objection and smallest useful edit.

1. **Technical judge** — What did this team implement? Can I follow a real example and distinguish innovation from a wrapper, replay or mock? Verify against the claim matrix after viewing.
2. **Product judge** — Who needs this, why now, and what can they do after seeing the result? Identify the first UX ambiguity.
3. **Presentation judge** — What stuck after one viewing? Where did pacing, composition, on-screen copy or unnecessary polish obscure the demonstration? Check the brief’s audio requirements. Flag forbidden content or missing required tracks.

Use official criteria and scoring when known. Otherwise a short technical, product and presentation objection is sufficient. Only when an internal numerical estimate is useful, consider technical innovation 25, demonstrated functionality 20, product clarity 15, real-world usefulness 15, storytelling 10, visual production 10, memorability 5. Score each criterion once using the relevant perspectives together. Never average three incompatible rubrics. Give zero for absent evidence, half for partial or ambiguous support and full credit only for persuasive, inspectable support. For weighted sums use [the evaluator](../scripts/judge.py) with `python scripts/judge.py template` then `python scripts/judge.py panel.json`. Supply seconds, three timed panel notes and criterion rows [name, weight, earned, maximum, timed reason]. For official scoring replace all rows and set source to the event and rubric locator. Use point maxima as weights for additive point rubrics. Apply special nonlinear formulas and tie rules separately. Keep internal estimates distinct from actual results or win probabilities.

Repair failed gates and false claims first. Then repair the most consequential observed weakness while evidence and time are available. Use recoverable weighted points only when an actual scoring task warrants that calculation. Recheck neighboring cuts, replay, rerate and report the largest change and remaining weakness. The production review still applies independently. Do not score unseen media as a finished video.
