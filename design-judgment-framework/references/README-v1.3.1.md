# Design Judgment Framework v1.3.1

A portable design decision skill with a tested local engine and review workspace, evolved directly from the recovered v1.2.1 package. People approve how their organization makes decisions. The agent then explores, compares, selects, prototypes and revisits within that policy.

## New: review decisions without reconstructing the report

The default workspace now leads with visuals and a short choice, reason and trade-off. Its outline scrolls through one continuous review. Evidence and alternatives open in a persistent reference pane, with Back and Return controls to preserve context. On narrow screens the reference moves beside the active artifact in document order. Full original records and policy editing remain available in full-record.html.

The user approved a project-scoped review policy before this redesign. Three interaction structures were compared: continuous dossier, artifact map and connected review workbench. The workbench was selected as a reversible prototype; no measured improvement in review speed is claimed. See references/REVIEW_WORKBENCH.md for generation and content requirements.

## Start here

**Try the result:** open `demo/review.html` in a modern browser. Use the outline to move through the connected decisions. Choose Why this choice, Evidence, Pin artifact, or an alternative to inspect it alongside the current artifact. Visuals enlarge; review notes export as JSON. `demo/prototype.html` also opens independently. All demo approvals, trip data and usability fit estimates are synthetic. No policy has been approved for your organization.

**Use it in a real project:** install the complete `design-judgment/` folder using one adapter below. Ask the agent to import your existing policy or build a researched proposal. Review weights, principles, precedents, constraints, risk rules and budgets; explicitly approve the proposed version. The agent then authors project alternatives and applies that approved policy. Every changed policy needs a new version and approval.

Example first request:

> Use design-judgment to establish a reusable policy for our developer platform. Import our principles document, preserve its wording and constraints, research gaps, propose parameters and weights, and show the HTML policy review. Wait for my explicit policy approval. After approval, explore journeys, IA and meaningful concepts and build a clickable prototype for our onboarding task. Select and continue within policy; expose evidence, trade-offs and uncertainty.

## Choose your platform

| Platform | Installation | Runtime behavior |
|---|---|---|
| Claude.ai | Upload the provided ZIP containing the single `design-judgment/` skill folder under Customize → Skills → Create skill → Upload a skill. Enable it. | Code execution/file creation and research depend on account capabilities. Follow `adapters/claude-ai.md`; download changed project files before the session ends. |
| Claude Code | Copy the WHOLE folder to `.claude/skills/design-judgment/` in the project, or use the installer below. Invoke `/design-judgment`. | Reads references and executes Python helpers when available. No API key needed by this package. |
| Codex | Copy the WHOLE folder to `.agents/skills/design-judgment/` in the project. Invoke `$design-judgment`. | Uses the same data files and helpers. `adapters/codex.md` covers capability checks and user approval. |

Keep one installed orchestrator. The ten nested legacy skill directories are retained resources; do not install them separately without their shared framework files. No installation, account mutation or publication was performed as part of building this ZIP.

Optional safe installer (run from this folder; destination must not exist):

```sh
python3 scripts/djf.py install --destination /path/to/project/.agents/skills/design-judgment
# For Claude Code, use /path/to/project/.claude/skills/design-judgment instead.
```

Python 3.9+ is sufficient for the core, with no third-party packages or network calls. The engine does not call an LLM. Research, semantic extraction and creative design are performed by the host agent following the skill. Browser checks use optional Playwright; details below.

## Run a demonstration

```sh
python3 scripts/djf.py demo --out /path/to/project/design-review-demo
python3 -m unittest discover -s tests -v
```

This writes self-contained `review.html`, `prototype.html`, project manifest, selected decisions, run status and controller state. The demo runner is explicitly allowed to use a fixture approval; ordinary execution rejects it. Do not rename a demo policy as a production policy.

## Configure a real policy

1. Supply organization/product context and existing documentation, or ask for research-led setup. Use `scripts/policy.py import SOURCE.md --out import.json` for lossless UTF-8 capture. JSON/TXT also work. PDF/DOCX need host extraction first, retaining page/section locators and the original file.
2. The agent fills the structured policy proposal, preserves original versus interpretation versus additions, maps parameters to principles and sourced precedents, flags conflicts, and shows the review workspace. `profiles/organization-policy.proposal.json` is an example starting point, not a universal default.
3. Adjust sliders, principle inclusion and permitted project overrides. Binding constraints are separate. Review all governance settings and budgets. The UI exports a new draft or an explicit human approval receipt; unsupported browser hashing falls back to the CLI.
4. Validate and activate a human-approved policy. Approval is tied to exact content, ID and version. Keep previous versions in your policy repository. The activation command refuses different content under an existing ID/version.

```sh
python3 scripts/policy.py validate organization-policy.proposal.json
python3 scripts/policy.py approval-text organization-policy.proposal.json
# Human reviews and supplies the exact printed statement, then runs:
python3 scripts/policy.py approve organization-policy.proposal.json --actor "Your Name" --statement "EXACT PRINTED STATEMENT" --out approved-policy.json
python3 scripts/djf.py check --policy approved-policy.json
python3 scripts/policy.py activate approved-policy.json --store /path/to/org-policy-registry
```

A local receipt prevents accidental approval drift; it is not authenticated identity or a security boundary against an agent with filesystem write access. Use protected review/SSO/signed receipts in a production integration. Agents are instructed never to generate human approval themselves.

## Apply the decision system

Author project data using `references/DATA_CONTRACT.md` and `examples/v13/travel.project.json` as structural examples. Replace synthetic evidence and context; reference the actual approved policy hash. Author journey alternatives, then IA alternatives for the selected journey, then concepts for the selected IA. The runner verifies upstream links; it does not convert mismatched alternatives into compliant ones.

```sh
python3 scripts/run_project.py --policy approved-policy.json --project project.json --out /path/to/project/run-001
```

The engine first disqualifies failed/unknown constraints and locked-flow violations. It compares eligible alternatives through contextual principles, weights and justified fit estimates. Risk/confidence gates remain separate from score ranking. It records rejected options, sensitivity, assumptions, reconsideration triggers and traceability. Autonomous mode continues only for permitted reversible internal work. Approval-driven mode stops for human review; its per-decision approval/resume bridge is a host-agent procedure, not a bundled authenticated service.

The prototype renderer supplies an accessible state-machine scaffold with form validation, retained values, back/edit, loading, error/retry, empty and success states. The agent adapts it to the selected interaction model and verifies the actual primary job. No live booking, backend or production deployment is included.

## Review and revise

The dynamic workspace uses project-authored sections rather than fixed process tabs. Inspect evidence and decisions, enlarge IA/wireframes/images/prototype, and export versioned review feedback. Browser edits do not silently change agent files or organization policy. Existing v1.2 review import/triage remains supported.

```sh
python3 scripts/ingest_reviews.py --help
python3 scripts/djf.py feedback --policy approved-policy.json --state run-001/iteration-state.json --event event.json --project run-001/project.json --out run-002
```

The event must identify its stage, decision, artifact version and reason. The controller checks revision, total dependent rework, stagnation, time and reported tool-call budgets. It marks only affected artifacts stale. The host regenerates affected artifacts using preserved state/history and updates decisions.json, selection.json, run-status.json and the workspace together. `examples/forward-test/regenerate.py` demonstrates this synchronization on a synthetic onboarding task. It must not rerun initial generation to reset budgets. Standalone HTML exports feedback but cannot independently invoke an agent.

## What is preserved

All ten v1.2.1 skills, original preference/IA APIs, domain and precedent libraries, legacy workflow, feedback controller, review ingestion, HTML block formats and 48 legacy regression tests remain. Existing scripts keep their names and valid input contracts; review ingestion now rejects malformed records. `references/README-v1.2.1.md` retains the earlier guide; `legacy-source-manifest.json` records original file hashes and ZIP provenance. See `references/MIGRATION.md` for the compatibility audit.

## Evidence of implementation

- `IMPLEMENTATION_CHECKLIST.md`: six completed milestones, requirement-to-file/test mapping, and remaining manual/integration work.
- `TEST_REPORT.md`: executed verification and honest limits.
- `references/CAPABILITIES_AND_LIMITS.md`: deterministic code versus agent instructions versus unsupported runtime services.
- `tests/test_v13.py`: governance, traceability, data validation, four acceptance scenarios, prototype graph, review/staleness and portability tests.
- `tests/browser_v13.cjs`: optional browser interactions and accessibility mechanics. Use `npm install --no-save playwright-core` in a test environment and set `BROWSER_EXECUTABLE` to a Chromium executable; run `node tests/browser_v13.cjs`. If Playwright lives elsewhere, set `PLAYWRIGHT_MODULE` to its absolute module directory. No browser dependency is needed to use the generated HTML.

No automated test establishes design quality, representative-user success, cross-browser parity or WCAG conformance. Those remain explicit validation work.

Platform instructions checked against [Claude.ai Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [Claude Code Skills](https://code.claude.com/docs/en/skills), and [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills) on 29 November 2026. Account UI and capabilities can vary.
