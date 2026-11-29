# Migration and preservation · v1.4.0

New substantive design work follows root SKILL.md and the thinking protocol, using `djf.py assess` when runnable checks are appropriate. This release neither migrates user files nor changes an approved policy. Back up a real project before any later migration, preserve originals and keep its approval/version provenance.

## New path

1. Frame jobs and constraints before choosing a presentation environment.
2. Author a `design-exploration-1` record. See DESIGN_EVAL_CONTRACT.md; the organization policy and decision-case schemas remain compatible.
3. Evaluate exploration and reasoning; retain pending independent judgments. A justified probe plan can defer a winner.
4. Apply the exact approved policy and existing evidence/risk engine through `djf.py assess` before permitted actions. Recheck selected/probed members, even if another option ranks higher.
5. Use a renderer only if it suits the mechanism; delivery review is separate from reasoning review. Invoke the existing feedback/controller checkpoints for affected decisions.

The legacy `run_project.py`/`djf.py run` pipeline keeps its authored journey→IA→concept→state-machine scaffold and original field/count requirements. It does not gain all v1.4 semantic checks automatically. Its HTML document/workbench defaults are adapter behavior, not a product requirement. Existing feedback formats and policy/editor controls remain available. Custom environments need a deliberate adapter to canonical artifact/version identities.

## Preserved capabilities

| Capability | Compatibility |
|---|---|
| Ten modular skills, context/domain/precedent libraries | All folders/data retained; relevant instructions updated for v1.4. |
| Eight original interaction axes, task overrides and sensitivity | `evaluate.py` and profiles retained; IA has its independent rubric. |
| IA scorer, object modeling and Explorer | Original helpers, references and examples retained; the framework no longer mandates a tree or fixed exploration count for every task. |
| Human-approved organization policy | Import/provenance, parameters→principles→precedents, constraints, digest/version activation and existing receipt rules retained. |
| Evidence, risk, reversibility and authorization | `decision_engine.py`/`policy.py` APIs unchanged from v1.3.1; new wrapper reuses them. |
| Feedback, history, dependent rework and budgets | Existing iteration/controller/ingestion APIs retained. New findings suggest upstream re-entry; host invokes it. |
| Artifact records, original HTML shell, connected workbench and visual enlargement | Existing renderers retained as optional adapters. No new default interface was substituted. |
| Prototype generation | Original finite state-machine scaffold retained. Bespoke canvas, gestures, temporal or conversational mechanisms remain host-authored. |
| CLI and installation | Old subcommands preserved; `assess` added. Installer still refuses overwrite. |

See `test-results/v14/compatibility.json` for file hashes/missing-file checks and actual unchanged-core verification. All 102 prior tests remain byte-identical; new tests are additive. `legacy-source-manifest.json` preserves the recovered v1.2.1 provenance; it is not a claim that every instruction/template remains byte-identical after all releases.

## Historical records

README-v1.2.1.md, README-v1.3.1.md and IMPLEMENTATION_CHECKLIST-v1.3.1.md preserve earlier onboarding and scope. The legacy contracts and WORKSPACE_REDESIGN_DECISIONS describe their own adapters. They do not override the new thinking protocol. Prior tests/screenshots/approval records retain historical scope and are not fresh v1.4 user evidence.

Existing weights represent historical preferences, not approval of new principles or a new audience. Any real policy amendment still requires its exact-content human approval. A skill update, synthetic fixture, reviewer status or ZIP extraction never activates organization policy.
