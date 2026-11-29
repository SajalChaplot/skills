# v1.3 data contracts

> Compatibility scope: these are the preserved v1.3 policy/decision/project/renderer contracts. New v1.4 reasoning records use DESIGN_EVAL_CONTRACT.md and `djf.py assess`. Full-project concept counts and screen layouts below apply only to the optional legacy runner, not to every design task.

The Python validators are executable contracts. The complete synthetic examples live in `examples/v13/`; copy structure, replace facts and approval. Legacy contracts remain in `CONTRACTS.md`, `IA_CONTRACT.md`, `WORKSPACE_CONTRACT.md` and `ITERATION_POLICY.md`.

## Organization policy

`schema_version:"1.3"`, `id`, `version`, `organization`, `context`.

- `parameters[]`: unique id, definition, weight (finite 0–100), rationale. At least one positive weight.
- `principles[]`: unique id, actionable rule, contexts (`*` or specific journey/ia/concept label), exceptions[], rationale, parameters mapping `{parameter_id: strength 0–1}`, source_ids[]. At least one positive mapping. Every active parameter must map to an applicable principle at evaluation time.
- `sources[]`: unique id, title, locator, kind (observed/reported/inferred/hypothesis/org_document), limitations, recorded_at. Dates are recorded strings; freshness is reviewed by the host.
- `constraints[]`: unique id, binding rule, verification, source_ids[]. Every option must check all constraint IDs explicitly.
- `precedents[]`: unique id, principle_ids[], source_ids[], context, conditional transfer_rule, limitations.
- `collaboration`: autonomous or approval_driven. `autonomy_initiative`: 0–100.
- `allowed_project_overrides[]`: permitted parameter IDs only. `locked_journey[]`: ordered step strings. `unresolved_conflicts[]`: empty before activation.
- `governance`: risk_ceiling and minimum_confidence, both 0–1. These can tighten the preserved conservative gate; cannot waive it.
- `budgets`: positive integer per_decision, total_rework, max_stagnant_cycles, max_tool_calls, max_minutes. Limits are proposed operational settings, not validated universal defaults.
- `approval`: draft, or approved with actor_type human, actor, approved_at, digest and exact statement. fixture_only receipts are rejected in real runs.

Digest: UTF-8, recursively key-sorted compact JSON of all fields except approval, whole-valued floats normalized to integers, SHA-256. Keep machine keys ASCII for cross-runtime sorting; do not serialize NaN/Infinity. A local receipt is not a cryptographic signature.

## Decision case

`id`, `context`, `options[]`, `evidence[]`, optional `weight_overrides`. A full project supplies context automatically by stage. Evidence records need id, claim, kind, locator, limitations, recorded_at.

Each option: unique id, name, interaction_model, meaningful difference, rationale, tradeoffs[], assumptions[], reconsider_when[], constraint_checks, principle_fits, assessment. `constraint_checks` maps EVERY policy constraint to `{status:pass|fail|unknown,rationale}`. `principle_fits` maps EVERY applicable principle to `{score:0..5,rationale,evidence_ids:[]}`. Empty evidence_ids means unsupported. Unresolved references or missing fits fail validation.

Assessment: evidence_confidence and risk (0–1), separate confidence_rationale and risk_rationale, explicit boolean reversible and action_requires_approval. Hypothesis-only confidence is capped at .3; empty support at 0; inference-only at .5. These caps are conservative heuristics, not calibrated statistical confidence. Known/unknown constraints are derived from checks, not trusted from a caller's assessment.

Result: policy id/version/digest, weights/overrides, ranked and disqualified options, all option traces, preferred_option, gate, selection_status, may_continue, evidence, why_others_lost, near_tie, sensitivity changes and limitations. `agent_selected` is never human approval.

## Full project

`id`, title, brief, fixture_only, policy_ref `{id,version,digest}`, journey_strategy (discover/respect_locked/improve_existing), locked_steps exactly equal to approved locked_journey. Redesign requires baseline_journey.

`journeys`, `ia`, `concepts` are decision cases. Journeys have up to 3 options, each with user/job/entry/outcome/steps/failure_states/dependencies; locked steps are enforced in order. IA typically 2–4; concepts 3–4; fewer require fewer_reason. Each IA option references the chosen journey via upstream_id and has `nodes:[{label,depth}]`. Each concept references chosen IA, has a legacy-format wireframe and an authored prototype spec.

Validation plan: test, users, metric, guardrails, failure_criteria, owner, due_condition. These are a plan, not a claim of completed validation.

## Prototype

Title, layout (guided/workspace/timeline/board), start screen ID, screens[]. Each screen has unique id, title, body, state and actions[]. State coverage includes primary/loading/empty/error/success. Primary screens map journey_step to selected journey steps. Optional fields[] have unique id, label, type (text/email/date), required. Actions require label, target and kind (submit/navigate/reset). Optional auto_target simulates a loading transition. All targets must resolve and all screens must be reachable. The renderer is a state-machine scaffold; bespoke gestures, maps, sorting and backend behavior need host-authored code.

## Review and iteration

Existing project sections/artifact/block contracts still work. New org_policy blocks carry policy data; prototype blocks carry HTML in sandboxed iframes. Review status and notes remain bound to artifact versions; workspace review status is not organization approval. New controller events: id, stage, decision_id, artifact_version, reason, risk, constraints, optional new_evidence[], contradiction, human_override, tool_calls_since_last. See ITERATION_V13 for semantics and checkpoint limitations.
