# Evaluate thinking; use presentation as a probe

The suite is an anti-regression aid, not a guarantee that bias or poor design cannot recur. Keep three separate conclusions:

| Layer | It can establish | It cannot establish |
|---|---|---|
| Deterministic coverage/contract checks | Resolved references, behavior signatures, scenario/persona coverage, action transfer mappings, declared composition, accessible markup basics, evidence freshness | That a novel mechanism is substantively useful or a visual communicates the intended meaning |
| Independent artifact-based judgment | A reasoned assessment of framing, causal mechanism, trade-offs, representation and counterfactuals in the inspected artifacts | Representative user comprehension or measured usability improvement |
| Actual user evidence | Outcomes for the observed people, tasks and conditions | Universal correctness or transfer beyond its limits |

Do not average these into a single confidence number or call fixture success a user study.

## Phases and outcomes

- exploration: structured coverage; `ready_for_probe` permits experiments, not a final recommendation.
- decision: independent judgment of thinking with no interface prerequisite; `reasoned_provisional` retains evidence uncertainty.
- delivery: test an interface as an expression of that decision; `reviewed_provisional` is neither policy approval nor release authority.
- a justified decision to defer names the candidates/scenarios to probe and a decision rule; it does not invent a winner to satisfy the eval. Presentation review can assess those probe artifacts without implying a final product selection.
- missing semantic judgment produces `needs_judgment`; a material failure produces `blocked`. Missing tools may leave a qualified provisional result, but must not be reported as a passed gate. Do not create a routine human approval request merely to fill an eval record.

Run scripts/design_evals.py for the design record. scripts/assess_design.py or `djf.py assess` adds exact approved-policy verification and the unchanged decision/risk engine. The legacy v1.3 runner remains compatible and does not enforce this new protocol.

## Judgment rubric

Inspect the request and actual artifacts. For each applicable criterion record pass/revise/unknown, a concrete observation and artifact references. Broad new experiences require an independent reviewer when available; the fallback is a disclosed unresolved assessment, not invented independence. Reviewer identity is a declaration, not authenticated authority.

- **Problem framing:** actor/job/decision and constraints reflect the request. Alternatives address that decision; reviewer and end user are not conflated. A template has not become a constraint.
- **Behavioral diversity:** action/state/context differences are substantive. Renaming the same behavior does not count. A local/user-fixed scope may justify one approach.
- **Persona trade-offs:** relevant people retain separate benefits, burdens and unknowns. Aggregate preference has not hidden a material loser or quietly changed a locked audience.
- **Mode composition:** substitutes are compared; complementary modes are retained/omitted for job-related reasons. The selected combination covers critical jobs and preserves shared identity.
- **Mechanism transfer:** a source invariant maps causally to target action and feedback, with adaptations and failure boundaries. A reskin or unrelated analogy fails. No particular source workflow is preferred.
- **Counterfactual sensitivity:** a changed persona, goal or context changes the recommendation where relevant, or has a justified invariant. A generic unchanged answer is not automatically robust.

Delivery additionally checks:

- **Information hierarchy:** entry, task, outcome, meaningful differences and uncertainty are discoverable in the appropriate sequence.
- **Representation fit:** each meaningful visual family does a user job using a suitable form. A graph/icon is not automatically better than text, a table or omission. A blog-like interface fails when prose makes the actual work hard to perceive or perform, not merely because it has many words.
- **Visual economy:** grouping, spacing, lines, color and motion earn their presence. More whitespace/scroll can correctly serve calm focus. Multiple separators can be valid when they do different jobs; no blanket divider ban applies.
- **Context continuity:** switching modes, personas, artifacts or detail retains the right task, identity, version and feedback target.
- **Accessible interaction:** real controls have understandable names, stable focus and relevant input equivalents; important content is not available only on hover or through an unlabeled icon.

## Regression and forward trials

The shipped adversarial cases reconstruct known failures and positive controls. Expected rejection of a bad case is a successful eval; it is not a design pass. Include controls where a text-led interface, linear flow, canvas or extra spacing is appropriate so the suite does not encode the opposite bias.

For substantial skill revisions, give an independent agent a realistic raw request and the skill, not the intended answer or suspected bug. Inspect the work it actually produces. Use a separate reviewer to apply this rubric without a predetermined winning form. Store prompts, raw artifacts, findings and resulting changes. Record model/runtime coverage and do not generalize a few trials into a reliable prevention rate.
