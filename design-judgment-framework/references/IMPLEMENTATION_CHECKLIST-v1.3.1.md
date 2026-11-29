# Design Judgment Framework v1.3 · Implementation checklist

Release scope: a complete portable skill with deterministic local helpers, reference contracts, synthetic worked examples, tests and three host adapters. Research, creative authorship and live agent orchestration run in the host. See `references/CAPABILITIES_AND_LIMITS.md` for every boundary.

## Milestone 1 — Audit and preserve v1.2.1

- [x] Retrieve earlier discussion and inspect available source packages.
- [x] Confirm recovered package README identifies v1.2.1; record ZIP and per-file SHA-256 provenance in `legacy-source-manifest.json`.
- [x] Retain all 70 source files in the skill folder; preserve original README separately.
- [x] Preserve ten skill capabilities, eight stable preference axes, task overrides, independent IA rubric/Explorer, domain/precedent libraries, governance and validation.
- [x] Preserve original controller, iteration profiles, artifact recording/versioning, review export/triage and accessible left-nav/visual viewer.
- [x] Run all 48 original regressions without changing their tests.
- [x] Document changed legacy files: README, QUICKSTART, workspace template, and malformed-review validation in ingest_reviews.py. No original source files are missing.

Evidence: `references/MIGRATION.md`, legacy source manifest, original tests and release integrity audit.

## Milestone 2 — Human-approved organization policy

- [x] Research-led and imported-document setup protocols, with context/persona/job/goal and evidence boundaries.
- [x] Lossless MD/TXT/JSON import with checksum and original source text; extraction ledger separates original, interpretation, suggestion and human disposition.
- [x] Parameter definitions and configurable weights; many-to-many actionable principles with contexts, exceptions, rationale and provenance.
- [x] Conditional precedents, conflicts, explicit binding constraints and verification instructions.
- [x] Sliders, live principle priorities, principle inclusion and policy export in the HTML workspace.
- [x] Explicit named HUMAN approval tied to ID/version/content hash; agent approval and fixture receipts rejected for real runs.
- [x] Every content change invalidates approval; immutable activation registry rejects changed content under an existing version.
- [x] Reuse approved profiles; permitted project weight overrides retain baseline digest and cannot change constraints.

Evidence: `scripts/policy.py`, `profiles/organization-policy.proposal.json`, POLICY_SETUP reference, browser/Python approval hash parity test.

Boundary: semantic document extraction and research are agent procedures. PDF/DOCX need host extraction first. Local receipts are not authenticated identity or protected enterprise storage. No real organization policy has been approved in this build.

## Milestone 3 — Core decision engine and iterative governance

- [x] Context selects approved applicable principles before weights prioritize them.
- [x] Constraints/locked steps checked before preference ranking; failed or unknown constraints cannot win.
- [x] Fit estimates, evidence confidence, risk, reversibility, authorization and organization preferences remain separate.
- [x] Trace chosen design → principle → parameter weight → source/evidence → trade-offs; keep all alternatives and rejection reasons.
- [x] Require confidence/risk rationale and resolving evidence IDs; cap confidence for absent/hypothetical/inferred support.
- [x] Preserve conservative risk/external-action gates; organization thresholds can tighten them.
- [x] Near-tie flag and sensitivity probes; no calibrated probability or measured outcome claim.
- [x] Agent-selected versus requires-review status; autonomous versus approval-driven mode.
- [x] Dependency-aware controller charges full affected rework, enforces per-decision/total/time/reported-tool/stagnation budgets, and preserves terminal escalation.
- [x] Stable decision identities, strict event types, stale/duplicate rejection and collision-safe history artifacts.
- [x] Initial runner refuses existing history folders; feedback bridge preserves state and marks only dependent artifacts stale.
- [x] Human override/reconsideration protocol cannot silently change organization policy or locked journeys.

Evidence: `decision_engine.py`, `iteration.py`, `djf.py feedback`, `tests/test_v13.py`, independent forward-test scenarios.

Boundary: source truth/freshness, fit quality, risk classification and meaningful contradictions still require judgment. The controller acts at checkpoints; it cannot interrupt a stuck tool or count unreported usage. Live scheduling and regeneration are host-managed.

## Milestone 4 — Autonomous journey through prototype

- [x] Discover up to three primary journeys; distinguish competing designs from additional product goals.
- [x] Respect ordered locked flows; redesign against a retained baseline.
- [x] Explore IA before screen concepts and validate upstream decision links.
- [x] Three to four interaction concepts where meaningful; fewer need explicit justification; duplicate model identifiers rejected.
- [x] Carry rationale, assumptions, trade-offs, reconsideration triggers, failure states and dependencies.
- [x] Select and continue within approved autonomous policy without routine approvals.
- [x] Generate chosen concept as local clickable HTML covering selected journey steps, validation/back/edit, loading, empty, error/retry, reset and success.
- [x] Require an explicit discriminating validation plan and guardrails.
- [x] Acceptance fixtures: new travel product with synthetic trip CSV, locked enterprise onboarding, evidence-sparse redesign, prototype contradiction reopening upstream work within budget.

Evidence: `run_project.py`, `prototype.py`, prototype template, `examples/v13/`, synthetic `demo/`, Python and browser tests.

Boundary: helpers consume agent-authored alternatives; they do not include a model API. Prototype is a state-machine scaffold, with bespoke interactions and product visual design authored by the agent. General workflow adaptation remains v1.4. Narrow IA skips use the single-case v1.3 engine under approved policy; the full runner expects an IA case.

## Milestone 5 — Dynamic accessible review workspace

- [x] Project-defined grouped left navigation, search, mobile drawer and import/export.
- [x] Evidence/decisions/alternatives, policy configuration, validation plan and iteration history are inspectable.
- [x] IA, wireframes, images and clickable prototype can enlarge; zoom, keyboard shortcuts, Escape and focus restoration retained.
- [x] Native high-contrast review selects, labeled ranges/fields, keyboard-focusable tables, reduced-motion behavior and mobile no-root-overflow checked.
- [x] Version-bound review notes and explicit feedback export; malformed review payloads fail clearly.
- [x] Prototype iframe has script-only sandbox; structured payloads escape script delimiters.
- [x] Desktop/mobile/prototype behavior checks and settled screenshot inspection executed; see TEST_REPORT for exact scope.

Evidence: extended `web/workspace-template.html`, original workspace tests, `tests/browser_v13.cjs` (legacy fallback coverage), and current `test-results/workbench/` captures.

Boundary: browser export cannot directly restart an agent. No WCAG conformance certification or representative screen-reader/cross-browser acceptance is claimed.

## Milestone 6 — Portable distribution and verification

- [x] Single root SKILL.md with progressive reference loading; no host account path assumptions.
- [x] Claude.ai, Claude Code and Codex adapters with concrete install/invoke/fallback steps and official documentation links.
- [x] Python 3.9+ standard-library core; no network/API credentials needed by helpers.
- [x] Complete-folder installer refuses overwrite; no live installation or publication performed.
- [x] Improved README/Quickstart, migration audit, data contracts and capability-versus-limit matrix.
- [x] Unit/integration tests, independent behavioral review, browser interactions and skill metadata validation; executed results in TEST_REPORT.
- [x] Final downloadable ZIP, file-hash manifest and clean-extraction verification; release checksums accompany distribution.

## Deployment and validation work deliberately remaining

- [ ] Replace synthetic organization/trip/fit data with actual evidence and obtain real human policy approval.
- [ ] Protect policy activation using the organization's review, identity and access-control system if required.
- [ ] Confirm installation and runtime capabilities inside the chosen Claude.ai, Claude Code or Codex account/project.
- [ ] Integrate live callbacks/watchdogs only if the organization needs them; no such service is bundled.
- [ ] Conduct representative user task testing, screen-reader testing, broad browser/device checks and domain-specific assurance.
- [ ] Author any product-specific backend, direct manipulation, production code or external deployment under separate authorization.

## v1.3.1 — Connected review improvement

- [x] Human-approved project-scoped policy recorded before comparing design structures.
- [x] Compare continuous dossier, artifact map and connected workbench; retain rationale and uncertainty.
- [x] Lead with the visual, selected direction, concise why, trade-off and visible uncertainty.
- [x] Replace disconnected primary tabs with a continuous outline and direct relationships.
- [x] Keep comparison/evidence in a reference pane; pinned reference survives navigation.
- [x] Back restores outline/hash/position; mobile references sit immediately beside the active artifact with explicit Return.
- [x] Preserve all source records, policy controls, versioned feedback and legacy formats.
- [x] Add projection/escaping/provenance/feedback-identity tests; 102 Python tests pass.
- [x] Exercise browser review tasks, mobile navigation, zoom/focus and feedback export.
- [ ] Validate improved review speed and comprehension with representative designers; no outcome improvement is yet claimed.
