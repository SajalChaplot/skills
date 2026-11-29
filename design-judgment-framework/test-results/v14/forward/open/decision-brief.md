# Sample-anomaly investigation: decision brief

Synthetic exploration, 29 November 2026. Author: framework-forward-open. No user research, prototype trial, operational approval or independent review has occurred.

## Decision and scope

Explore how an investigation retains shared context, before selecting navigation or a screen format. Compare **guided case**, **relationship field** and **temporal comparison** as alternative organizing mechanisms. Use the first two for a broad comparison; give temporal comparison a targeted probe to decide whether it should organize the whole experience or become an investigation lens in either alternative. This is a decision about the next experiments, with no winning interface selected.

The provided request establishes three jobs: technicians orient and triage; scientists investigate relationships and evidence; a lead brings the team to a focused review and accountable action. It does not establish their relative priority, device constraints, operating procedures or the quality of source data. Treat newly assigned technicians and familiar scientists as different situations, not permanent skill levels. Proposed audience strategy: protect technicians' minimum safe orientation while testing scientists' depth; no audience change is approved.

## What to explore

| Mechanism | How work changes | Benefit hypothesis and material cost |
|---|---|---|
| Guided case | Start with an anomaly, answer or skip explicit investigation questions, attach evidence to claims, advance a review packet. Experts can jump directly to unresolved questions. | Gives newcomers a starting point and leads an inspectable account. Scientists may be constrained by the question sequence or duplicate their reasoning to fit it. |
| Relationship field | Enter at the anomaly, expand typed batch/incident/instrument links, hold a working set in place, challenge links and collect a review selection. A focus route offers a starting point. | Preserves scientists' associative context. Technicians may not know which relationship deserves attention; teams may disagree on the meaning of proximity. Typed links, provenance and a list equivalent must carry meaning. |
| Temporal comparison | Select before/after or two cohorts, align events and source versions, inspect differences, then commit a review snapshot. Keep undated evidence alongside the comparison. | May reveal instrument changes and recurring patterns. Missing timestamps or a visually convincing coincidence may bias the investigation; non-temporal explanations may be harder to express. |

These are substitutes for the organizing environment. Triage, source inspection, evidence comparison, joint review and action commitment are complementary modes available in each. They refer to the same anomaly, evidence, claim, review and action IDs/versions. No copied chat summary becomes the source of truth. A lead's review freezes referenced versions, shows later corrections, preserves disagreement and records an owner-acknowledged next action with a check-back condition. Evidence can be missing, contradictory or superseded; none is silently promoted to a fact.

## Assumptions to test first

1. **Orientation versus open investigation:** Walk the same ambiguous anomaly through the guided case and relationship field. Test whether a new technician can identify the case, inspect the source and state a justified next step or escalation; whether a familiar scientist can connect and challenge related incidents without losing the initial question. A field failure should trigger a scaffold probe, not automatic rejection.
2. **Time as cause versus clue:** Give temporal comparison both a relevant instrument change and a coincidental change, plus an undated document. Retain it as the main environment only if participants can test non-temporal explanations and preserve uncertainty. Otherwise test it as a specialist lens, or omit it if the data cannot support reliable comparisons.
3. **Evidence correction during joint review:** Change a cited source after the packet is assembled. In every candidate, test whether the team notices the version difference, revisits the affected claim and leaves with an acknowledged owner and check-back condition. A stale citation accepted as current, or an unowned action, is a material failure.

The runnable record includes five matched scenarios, separate effects on all three roles, transferred mechanisms, counterfactuals and probe criteria. Start with reversible storyboards and structured interaction traces; build only enough of a mechanism to answer a specific unresolved question. Proposed future probes are not completed trials. Record correctness, uncertainty handling, context recovery and role-specific burden alongside time; speed alone is insufficient.

## Evaluation and limits

Run `design_evals.py` against `design-exploration.json` with `--allow-fixture` for both exploration and decision phases. The exploration check can establish coverage. The decision check must retain unresolved independence because this author is the only reviewer. No policy comparison is needed for this reasoning-only request; the available demo policy is unused and confers no organization authority. No final product, interface, delivery evaluation or release decision is included.
