# Design Judgment Framework v1.4.0

A portable skill for better design decisions. Frame the right job, explore genuinely different mechanisms, expose persona costs, abstract useful interactions across workflows, and evaluate the reasoning before its presentation.

This release strengthens the framework after its own review-workspace experiments revealed premature convergence and presentation bias. It does not ship a new preferred review interface.

## What changed

- Separate user/reviewer jobs, complementary modes, shared information relationships, interaction environment and visual expression. No mandatory left rail, document shell or canvas.
- Compare action/state/context behavior, not different names or colors. Keep a fixed format when the user actually requires one.
- Keep persona benefits, burdens and unknowns separate. A fit score cannot silently select the product's audience.
- Transfer mechanisms across workflows through invariants, target actions/feedback, adaptations and failure probes. A borrowed appearance is insufficient.
- Assess reasoning without requiring an interface. A justified deferral with a discriminating next probe is a valid decision.
- Inspect the job of meaningful visual elements/families. Text, icons, graphs, spacing, dividers and omission can each be appropriate. No visual quota, word-count rule or automatic penalty for extra scroll.
- Route framing/mechanism failures back upstream rather than repeatedly polishing a weak premise.

## Use the skill

Install the **whole** `design-judgment/` folder, including scripts, references and resources:

| Host | Location/use |
|---|---|
| Codex | `.agents/skills/design-judgment/`; invoke `$design-judgment` |
| Claude Code | `.claude/skills/design-judgment/`; invoke `/design-judgment` |
| Claude.ai | Upload the single-folder skill ZIP; use the capability fallbacks in `adapters/claude-ai.md` |

See `adapters/README.md`. No install into your account/project was performed. The optional `python3 scripts/djf.py install --destination PATH` refuses to overwrite an existing folder. Core helpers use Python3.9+ and the standard library; there is no bundled model/API client.

Example request:

> Use design-judgment to frame this decision before choosing a format. Compare relevant behaviors on the same jobs, keep persona trade-offs separate, abstract useful mechanisms where innovation is needed, and identify a discriminating probe. Evaluate the thinking before creating a polished view. Preserve our explicit constraints and supplied evidence; mark hypotheses and pending judgments.

For organization setup, import existing documents or research a reviewable policy proposal. A human approves exact content/version. Existing valid approval avoids repeated permission requests. No demo receipt or skill update approves a real organization policy. The original policy import, digest, activation and governance commands remain supported; see `references/POLICY_SETUP.md`.

## Three evaluation phases

1. **Exploration** checks coverage and action traces. `ready_for_probe` permits an experiment, not a final winner.
2. **Decision** uses independent artifact-based judgment of framing, diversity, persona effects, composition, transfer and counterfactuals. No interface is required. `reasoned_provisional` retains evidence uncertainty.
3. **Delivery** uses an interface as a probe of that decision: hierarchy, visual-job fit/economy, context and accessibility. Source/capture checks catch stale or missing evidence. `reviewed_provisional` is not user validation, policy approval or release authority.

Read `references/DESIGN_EVAL_CONTRACT.md` when writing the runnable record. Decision rationales can be concise; the record links evidence and artifacts rather than demanding long reports.

```sh
python3 scripts/design_evals.py --input design.json --phase exploration --out exploration-eval.json
python3 scripts/design_evals.py --input design.json --phase decision --out decision-eval.json
python3 scripts/djf.py assess --policy approved-policy.json --design design.json --phase decision --out assessment.json
```

The final command additionally verifies the exact approved policy and applies the unchanged constraint/evidence/risk engine. Scores are estimates; a reasoned ranking override rechecks the chosen option's actual gate. Every selected/probed candidate must be assessed. Complementary modes need not be forced into a single winner. The helpers do not choose/render a shell or call a live judge.

A missing semantic judgment remains pending. Fixtures, self-reviews and attractive output cannot silently become independent evidence. When the runtime cannot provide a needed check, disclose the limitation instead of inventing a pass or adding a routine approval request.

## Run the shipped checks

```sh
python3 -m unittest discover -s tests -v
python3 scripts/run_evals.py --out eval-results.json
python3 scripts/djf.py assess --policy examples/v13/policy.demo.json --design examples/v14/review-record.demo.json --phase exploration --demo --out demo-assessment.json
```

The demo is an unreviewed synthetic record and isolated fixture approval; its decision-phase check correctly needs independent judgment. `evals/` contains adversarial/positive-control fixtures, a blind judgment-card pack and replay instructions. Expected rejection of a bad fixture is an eval success, not a design pass. See `TEST_REPORT.md` for actual executed results, interrupted-run provenance and limits.

## Preserved capabilities and migration

The ten skill resources, v1.2.1 helper APIs/libraries, existing policy approval/versioning, evidence tracing, sensitivity, risk/constraints, locked journeys, feedback ingestion and bounded controller remain. The full original regression suite is retained.

`run_project.py`, the state-machine prototype renderer, document/workbench renderers and `demo/` retain their v1.3 behavior for compatibility. They are optional adapters and do **not** enforce all v1.4 reasoning checks. Historical examples/decisions are not default recommendations. New work uses the thinking protocol and assessment path. Existing HTML feedback schemas still work; custom environments need an explicit adapter rather than an invented live connection.

`references/README-v1.3.1.md` and `references/README-v1.2.1.md` preserve historical onboarding. `legacy-source-manifest.json` records original provenance, not an assertion that every instruction is byte-identical today.

## Boundaries

Deterministic checks cannot prove the right problem was framed, an analogy transfers usefully, a graph communicates, or spacing feels calm. Independent judgments assess the supplied artifacts at their inspected scope; representative user outcomes require actual research. Reviewer identity/independence are declarations, not authentication.

No automatic canvas application, adaptive orchestration service, production backend, live collaboration, authenticated policy service or full accessibility certification was added. The host still researches, creates, probes and invokes checkpoints under policy. `references/CAPABILITIES_AND_LIMITS.md` and `IMPLEMENTATION_CHECKLIST.md` map implementation and remaining work.
