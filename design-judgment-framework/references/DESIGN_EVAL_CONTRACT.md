# Runnable design-evaluation record

The record makes a decision auditable; filling it does not establish good thinking. Use concise references/action traces, not essays. `examples/v14/review-record.demo.json` is explicitly synthetic. `evals/cases/` contains adversarial and positive controls. These are not actual user findings.

## Entry and scope

`schema_version: design-exploration-1`, `id`, `author_id`, boolean `fixture_only`.

`scope`: `kind` is new_experience/refinement/fixed, `basis` states the real scope, `decision_subject` identifies what is being decided, booleans `innovation_requested` and `persona_tradeoffs_relevant` establish applicability. Narrow/fixed scope needs `constraint_ref` identifying the user or existing-system constraint. Optional `locked_persona_ids` must resolve. A `renderer_lock`, if used, needs source=user and a locator; a template is not authority.

## Thinking artifacts

- `jobs[]`: unique id, question, success_signal; required defaults true.
- `personas[]`: unique id, label, basis. Hypothetical roles remain hypotheses.
- `scenarios[]`: unique id, job_id, persona_id, start, goal.
- `artifacts[]`: unique id, positive version, kind, related_ids; reasoning may be embedded as content or linked to a local record. An interface has a relative HTML path and source_files listing its local CSS/JS dependencies.
- `lenses[]`: unique id, purpose, job_ids, artifact_ids. Modes are complements when their jobs differ; all views reference canonical artifacts.
- `candidates[]`: unique id, name, environment, rationale, job_ids, lens_ids. `behaviors` contains nonempty action-mechanism lists for navigation, manipulation, disclosure, state_retention and collaboration. These values describe behavior; changing a name/color does not alter the signature. Custom mechanisms are allowed and require substantive judgment.
- Candidate `trials[]`: scenario_id, basis (authored_walkthrough/prototype_observation/user_observation), actions with before/action/after, artifact_ids, retained_context, failure_or_limit. Trace every scenario applicable to that candidate's jobs. Observation claims need evidence_ids referring to matching evidence kinds in optional `evidence[]`; an authored trace is not an observation.
- `persona_impacts[]`: candidate_id/persona_id, benefit, burden, uncertainty, basis (observed/reported/documented/inference/hypothesis). Relevant people remain separate. Optional audience_decision contains primary_persona_ids and status/actor_type; it cannot silently replace locked personas or claim agent-authored human approval.
- `mechanism_transfers[]`, when applicable: source_workflow, mechanism, preserved_invariant, adaptation, breaks_when, target_job_ids, candidate_id; action_mapping entries each have source_action, target_action, target_feedback.
- `counterfactuals[]` for a broad decision: what_changes, decision_effect, why. A justified invariant is valid; no compulsory preference change is implied.
- `selection`: candidate_ids (can be a coherent composition), rationale and optional rejections. A tested rejection needs evidence_refs resolving to non-hypothetical records; a decisive speculative rejection remains pending judgment. Selected candidates together must cover required jobs. Selection can remain unset during exploration. A justified deferral uses decision_state=deferred_for_probe, empty candidate_ids, probe_candidate_ids, rationale and next_probe {question,scenario_ids,decision_rule}; a reviewed plan to reduce uncertainty need not invent a product winner. Delivery in this state assesses only provisional probe artifacts, not a selected final design.

## Independent judgment

For decision and delivery phases, `review` contains reviewer `{id, independent_from_author}` and `checks`. Each applicable criterion in references/EVALUATION.md has `{status:pass|revise|unknown, observation, artifact_ids}`. Broad work requires a different, declared-independent reviewer. No interface or screenshot is needed for decision-phase thinking evaluation. A missing/unknown judgment remains pending rather than being auto-scored from keywords.

## Interface as a test

Delivery adds `visual_decisions[]`: artifact_id, locator (a real #element-ID or family-container ID), form, job, job_ids, intended_effect, rationale, alternatives (plausible forms), tradeoff. Text, omission, spacing or dividers may be correct. This is a record of consequential choices/families, not every repeated control.

`review.captures[]`: artifact_id, relative PNG/JPEG path, sha256 of capture bytes, surface_sha256 from scripts/design_evals.py `bundle_digest(surface, project_folder, source_files)`, viewport `{width,height}`, optional device_scale_factor. Include relevant states/input contexts in the review; a screenshot count is not coverage. The checker verifies known HTML stylesheet/script dependencies are declared and hashes the HTML plus declared dependencies. It does not discover every dynamic/transitive dependency; the host must include those and recapture affected states when they change.

Synthetic contract-test pixels carry `synthetic_capture:true` and work only with fixture_only plus the explicit --allow-fixture/--demo boundary. They are never browser evidence or a real delivery pass. Capture dimensions/hashes do not prove the image is meaningful; the independent reviewer inspects it.

## Commands

```sh
python3 scripts/design_evals.py --input design.json --phase exploration --out exploration-eval.json
python3 scripts/design_evals.py --input design.json --phase decision --out decision-eval.json
python3 scripts/design_evals.py --input design.json --phase delivery --out delivery-eval.json
python3 scripts/djf.py assess --policy approved.json --design design.json --phase decision --out assessment.json
```

The approved-policy path additionally needs exact policy_ref `{id,version,digest}` and decision_cases[] using the existing decision-case contract. Each case states decision_question; `compares:environment` identifies an environment choice. Compare substitutes for a defined question, not all complementary modes. A lower-ranked selected option needs selection.ranking_overrides with decision_id, chosen_id, rationale and reconsider_when; its own policy gate is rechecked. Every selected/probed candidate needs a matching environment policy assessment in every phase, including an exploration probe. Locked policy journeys must appear unchanged in scope.locked_journey and in each candidate's ordered journey_steps when present in the approved policy. The host authors scores/evidence; the tool invents none. `assess` keeps policy/risk/constraint gates separate and never renders a required shell.

Outputs: findings with code, severity and path; coverage counts; one of blocked, needs_judgment, ready_for_probe, reasoned_provisional or reviewed_provisional. Wrapper policy/selection conflicts may require review separately. Exit 0 means the requested checks permit the next scoped action, not that the design is proven or approved for release. Exit 2 retains failures/pending judgments. Run scripts/run_evals.py for regression expectations.
