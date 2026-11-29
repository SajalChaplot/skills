---
name: design-judgment
description: Frame substantive product-design decisions, explore interaction mechanisms, expose persona trade-offs, and evaluate design judgment under human-approved policy. Use for design strategy, experience/IA/concept decisions and policy setup; not unrelated coding or automatic cosmetic restyling.
metadata:
  version: 1.4.0
---

# Design Judgment Framework v1.4

Improve the quality of decisions. The presentation is one experiment that exposes that judgment, not the central product or proof that the thinking is sound. Keep evidence, inference, hypothesis, preference, fit, confidence, risk and authority separate. Expose concise decision rationales and inspectable artifacts; do not produce a transcript of private deliberation.

Locate this folder and read the matching [adapter](adapters/README.md). Preserve the user's task, explicit constraints and prior approvals. Author outputs in the project folder. No service, runtime enforcement or external-action authorization is implied by this skill.

## Policy

For organization setup/amendment read [POLICY_SETUP](references/POLICY_SETUP.md). Import existing documents with original wording/locators retained; research gaps and distinguish interpretation from additions. Propose parameters, many-to-many actionable principles, precedents, constraints, confidence/risk rules, autonomy and budgets. A human approves exact content/version. Agents never manufacture that approval. Reuse a valid receipt; changing its content invalidates it. Updating this skill or testing synthetic fixtures does not amend an organization's approved policy.

## Frame before choosing a form

For materially new experience decisions read [THINKING_PROTOCOL](references/THINKING_PROTOCOL.md). Establish:

- whose job and situation are being improved, the decision being made and observable success;
- important competing people, jobs and constraints, including unresolved audience choices;
- which review/work modes are complements and which alternatives are substitutes;
- the shared information/artifact relationships and what must remain stable across views.

A renderer, common product category or familiar precedent is not a product constraint. Preserve an explicitly fixed interface when the user requires it; do not force paradigm exploration onto a local refinement. Record the source of that scope. For innovation or substantial uncertainty, abstract mechanisms from other workflows using [MECHANISM_TRANSFER](references/MECHANISM_TRANSFER.md). Transfer actions, state, feedback and useful invariants; do not merely borrow appearance or a product name.

## Explore and compare

Use the preserved context, domain, precedent and IA skills as needed. Compare behaviorally different ways to support the relevant jobs before committing to a shell. The useful count depends on uncertainty and constraints; a new open experience needs a real comparison, while a constrained refinement may have one justified approach. Renamed models, colors or the same click-to-open structure do not establish paradigm breadth.

Trace the same critical scenarios through applicable candidates: entry, user action, changed state, retained context, failure and outcome. Keep authored walkthroughs distinct from prototype observations and actual user evidence. Evaluate each relevant persona separately; do not average away a material loser. A product's primary audience is a strategic decision, not an automatic result of a UX preference score.

Keep complementary modes available in a coherent composition when they serve different jobs. A canvas, linear document, focused workspace, conversation or other environment can be appropriate. None is the default winner. Views should refer to shared artifact IDs/versions rather than duplicate disconnected copies.

Run [EVALUATION](references/EVALUATION.md)'s exploration checks before selection. Untested concerns about a plausible candidate identify a discriminating probe; they do not justify treating the candidate as disproven. Make exclusions, remaining uncertainty and conditions to reconsider visible. A decision to defer can be sound: identify the next probe, candidates, scenarios and decision rule rather than inventing a winner.

## Judge the design, then test its expression

Use [VISUAL_JUDGMENT](references/VISUAL_JUDGMENT.md) when creating or assessing an interface. Every meaningful visual element or repeated family needs a user job, intended meaning/effect, appropriate form and trade-off. This includes text, icons, graphs, images, whitespace, dividers, grouping, motion and deliberate omission. Do not add graphics merely to reduce a word count or apply a text/visual ratio.

Examples: a graph may expose relationships; a table may support precise comparison; labels may make an unfamiliar icon understandable; spacing may create calm separation even when it adds scroll. A divider can be right when a stronger boundary matters. Test the fit to the job and context, not a universal style rule.

The evaluation has three distinct phases:

1. **Exploration:** coverage of the decision space, scenario traces, persona effects, mechanism transfer and composition. It permits probing; it does not certify a winner.
2. **Decision:** an independent assessment of the framing, substantive differences, transfer validity and trade-offs, with observations tied to actual decision artifacts. No interface is required to evaluate thinking.
3. **Delivery:** inspect the rendered expression of that decision. Check hierarchy, representation/visual economy, context, and accessible interaction. Capture affected states/viewports and verify source freshness. Attractive output cannot compensate for a framing failure.

Read [DESIGN_EVAL_CONTRACT](references/DESIGN_EVAL_CONTRACT.md) only when authoring the runnable record. Use `scripts/design_evals.py` for coverage/assessment records, and the new default `scripts/djf.py assess --policy APPROVED.json --design DESIGN.json --phase exploration|decision|delivery --out REPORT.json` to combine them with the unchanged evidence/risk/constraint engine. Fit estimates do not measure user outcomes. Explicitly document any reasoned choice that differs from a ranking; recheck the chosen option's policy gate.

## Build, inspect and revisit

After a policy gate permits internal work, prototype the mechanism that most reduces the uncertainty. This may be a spatial probe, state machine, physical/storyboard simulation, conversation or another relevant form. Do not force a page/state representation when the chosen mechanism needs persistent spatial objects, gestures, time, or direct manipulation. Native keyboard/touch/focus equivalents and evidence provenance still matter.

The host authors and tests bespoke interactions. The old state-machine renderer and connected document workbench remain optional compatibility adapters, not the boundaries of the design space. Read [REVIEW_ENVIRONMENTS](references/REVIEW_ENVIRONMENTS.md) to select an environment and modes. All meaningful work remains inspectable with stable IDs, versions, sources, uncertainty and feedback anchors. Organization approval and release authorization are separate from review status.

When feedback contradicts the framing, interaction mechanism or persona assumptions, reopen those decisions and their dependents, not only spacing/copy. Use the preserved [ITERATION_V13](references/ITERATION_V13.md) controller and approved budgets; keep rejected alternatives and history. No counters may be reset to evade limits. Missing evidence calls for validation, not endless self-revision. A host must invoke/report controller checkpoints; JSON alone cannot control an agent's time.

## Handoff and limits

Deliver the decision, alternatives, persona trade-offs, transfer/probe records, evaluation findings and limits; include a presentation/prototype only as appropriate to the task. Run relevant regression and scenario evals. For materially revised skills use independent forward trials when available; report observed failures as well as successes. Do not call fixture expectations, passing markup checks or an agent's judgment a user study.

[CAPABILITIES_AND_LIMITS](references/CAPABILITIES_AND_LIMITS.md) distinguishes code, host responsibilities and unsupported services. All ten preserved skills and prior helper APIs remain available. [MIGRATION](references/MIGRATION.md) explains legacy compatibility; `run_project.py` and the old demo retain their v1.3 contracts and fixed pipeline and do not enforce all v1.4 thinking gates. New work uses the assessment path above. No install, publication or production authority follows from design autonomy.
