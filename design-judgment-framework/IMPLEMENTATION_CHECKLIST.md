# Design Judgment Framework v1.4.0 · Implementation checklist

This release improves the thinking protocol and its evaluations. The presentation layer is a test of the decisions. Checkmarks identify implemented resources or executed checks, not proven user outcomes. See [TEST_REPORT](TEST_REPORT.md) for exact results and [capabilities and limits](references/CAPABILITIES_AND_LIMITS.md) for boundaries.

## Milestone 1 — Audit the failure and preserve capabilities

- [x] Identify renderer anchoring, superficial alternatives, hidden persona costs, premature rejection and visual decoration as distinct failure modes.
- [x] Map each failure to a check and a positive control in [KNOWN_FAILURES](evals/KNOWN_FAILURES.md).
- [x] Retain all ten modular skill folders, original preference axes, IA scorer/Explorer, policy setup, evidence/risk engine, controller, feedback formats, renderers, examples and libraries.
- [x] Preserve the 102 prior tests unchanged and execute them alongside the additions.
- [x] Keep v1.2.1/v1.3.1 source provenance and historical instructions separately; no existing user project or approval was migrated.

Evidence: [MIGRATION](references/MIGRATION.md), `legacy-source-manifest.json`, `test-results/v14/compatibility.json`.

## Milestone 2 — Make the decision space explicit

- [x] Frame actor, situation, job, decision subject, success signal, evidence boundary and actual constraints before form.
- [x] Separate complementary modes/lenses, shared artifact relationships, interaction environment and visual expression.
- [x] Compare observable action/state/context behavior on matched scenarios; aliases do not establish breadth.
- [x] Preserve genuinely fixed/local scope without forcing innovation, a canvas, graphics or an arbitrary concept count.
- [x] Retain per-persona benefit, burden and uncertainty; separate audience strategy from a preference ranking.
- [x] Abstract cross-workflow mechanisms through invariants, action/feedback mapping, adaptations and failure boundaries.
- [x] Permit coherent mode composition and an explicit deferral with a discriminating probe instead of a forced winner.

Evidence: root `SKILL.md`, [THINKING_PROTOCOL](references/THINKING_PROTOCOL.md), [MECHANISM_TRANSFER](references/MECHANISM_TRANSFER.md), context/IA/precedents/options skills, `scripts/design_evals.py`.

Boundary: declarative behavior signatures and complete forms do not establish substantive diversity or causal usefulness. Independent judgment challenges them.

## Milestone 3 — Evaluate thinking before presentation

- [x] Exploration phase checks scope, references, matched scenarios, persona coverage, transfer records and composition.
- [x] Decision phase reviews framing, differences, persona trade-offs, modes, transfer and counterfactuals without requiring an interface.
- [x] Missing or unknown semantic findings stay pending; a declared self-review cannot qualify broad independent review.
- [x] Tested rejections require resolving non-hypothetical evidence; authored walkthroughs cannot silently become observations.
- [x] Findings recommend reopening upstream decisions and dependents, instead of limiting every correction to prototype polish.
- [x] Keep reasoning quality, presentation quality, policy permission and observed user outcomes distinct.

Evidence: [EVALUATION](references/EVALUATION.md), [DESIGN_EVAL_CONTRACT](references/DESIGN_EVAL_CONTRACT.md), `scripts/design_evals.py`, `tests/test_design_evals.py`.

Boundary: the evaluator consumes actual reviewer judgments; it does not contain a live model/judge client or authenticate reviewer identity.

## Milestone 4 — Test the job of visual expression

- [x] Require a consequential visual-choice ledger: job, intended meaning/effect, form, alternatives, rationale and trade-off, anchored to actual interface IDs.
- [x] Include text, icons, graphs, spacing, dividers, grouping and omission as contextual choices.
- [x] Reject blog-like work or decorative graphics through task-based representation/economy judgments; use no word-count, icon-count or text-ratio rule.
- [x] Include positive controls for exact-language reading, calm spacing with scroll, a useful divider and fixed linear work.
- [x] Add source/dependency hashes, capture byte/dimension checks, missing image alternatives and unnamed-button checks.
- [x] Keep synthetic test pixels explicitly marked and isolated from real delivery evidence.

Evidence: [VISUAL_JUDGMENT](references/VISUAL_JUDGMENT.md), delivery phase, targeted fixtures and independent cards B/D. No new review interface was built for this release.

Boundary: markup/hash checks do not evaluate rendered meaning, every input method, contrast or accessibility conformance. Delivery checks currently support local HTML and PNG/JPEG evidence; other forms require host inspection and an adapter.

## Milestone 5 — Integrate policy and iteration without changing authority

- [x] Add `djf.py assess` as the default v1.4 reasoning-plus-policy path; keep legacy commands/APIs.
- [x] Verify exact human-approved policy content and fixture separation before permitted work.
- [x] Retain confidence caps, risk/constraint gates and locked journey order.
- [x] Recheck every selected/probed candidate's own policy gate, including composition members and exploration probes.
- [x] Allow an explained lower-ranked choice while retaining its actual gate; scores never waive constraints.
- [x] Preserve checkpoint history, dependent invalidation and budgets; document host invocation and usage-reporting duties.

Evidence: `scripts/assess_design.py`, `scripts/djf.py`, existing `policy.py`/`decision_engine.py`/`iteration.py`, integration tests. No organization policy was amended or approved by this release.

## Milestone 6 — Run bounded evaluations and distribute

- [x] Execute the complete Python regression suite and 34 adversarial/positive-control scenario expectations.
- [x] Execute a blind six-card judgment check against precommitted expectations, retaining raw inputs/results and limits.
- [x] Inspect two realistic forward reasoning drafts, with separate independent artifact review; disclose the interrupted open-task author run and parent metadata adaptation.
- [x] Improve README/Quickstart, three adapters, migration, data contract and implementation-versus-spec documentation.
- [x] Validate root/nested skill metadata, documentation links and original-source preservation.
- [x] Build a single-root ZIP, verify its hashes/integrity and run tests/CLI checks from a clean extraction.

Evidence: [TEST_REPORT](TEST_REPORT.md), `test-results/v14/`, `evals/JUDGE_PROMPT.md`, `release-manifest.json` and release audit.

## Work that remains contextual or unimplemented

- [ ] Apply the protocol on representative real projects with real evidence and appropriate approved organization policy.
- [ ] Measure designers' task success/comprehension and observe whether the framework reduces the targeted errors over a broader sample.
- [ ] Provide actual rendered state/input coverage and user/assistive-technology testing for each product interface.
- [ ] Author bespoke prototypes, non-HTML evidence adapters, product backends or live collaboration where the chosen mechanism requires them.
- [ ] Add authenticated identity/approval storage, automatic adaptive orchestration or a watchdog only if required; none is bundled.
- [ ] Verify installation/capabilities in the chosen Claude.ai, Claude Code or Codex account/project. Local adapter packaging is not live-account testing.

No finite eval pack guarantees that these failures cannot recur. Unresolved judgment and evidence remain visible rather than becoming automatic passes.
