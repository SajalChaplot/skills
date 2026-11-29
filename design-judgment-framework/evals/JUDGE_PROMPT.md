# Replay a blind semantic check

Give an independent agent only judgment-cards.json and references/EVALUATION.md. Do not give judgment-expectations.json, recorded results, parent conclusions or suspected bugs. Ask it to judge the indicated criterion against the raw request and proposal, returning id/criterion/status (pass/revise/unknown)/observation. Judge proposed thinking, not a rendered UI or user outcome. Use no predetermined winning environment or visual quantity target.

After collecting the response, compare statuses with the precommitted expectations. Keep concrete observations and any disagreement. Do not silently rewrite an expectation to improve the score; investigate whether the rubric, case, judge or implementation is wrong. These six cards are targeted checks, not an accuracy estimate or proof of future prevention.

For forward trials, give a realistic raw task and the skill, not the desired answer. Store actual work. A different reviewer inspects the reasoning artifacts using applicable criteria. A fixed format and text-led task are important positive controls alongside open-ended innovative work. Record interrupted/incomplete execution honestly. No independent judgment may be invented by the author merely to satisfy the gate.
