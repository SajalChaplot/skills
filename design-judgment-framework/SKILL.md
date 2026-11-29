---
name: design-judgment
description: Frame and evaluate product design decisions, compare journeys and interaction models, and review prototypes under a user-approved design policy. Use the included domain library when proposing policy parameters and principles.
metadata:
  version: 1.4.0
---

# Design Judgment Framework

Use the smallest combination of modules that can resolve the user's decision. Start with the brief and actual product artifacts. Carry forward approved policy and scope. A local revision can use one approach when the structure is fixed. For an open design problem, compare materially different ways to accomplish the same jobs.

## Set policy when needed

Read the [domain library](library/README.md) and [governance module](skills/design-governance/SKILL.md). The library is the only source for proposing new framework parameters and principles. When it lacks suitable support, record the gap. With sourcing available, verify primary sources and add domain knowledge or a named product precedent to the library before drafting a proposal. Do not fill gaps with generic values, the current design request, unsourced advice, or sample weights. Project evidence still informs context, fit, risk and validation. Preserve requirements and approvals supplied directly by the user. Obtain approval for new policy or amendments and identify the approved version or exact text. An instruction to explore or design can authorize provisional project work within its scope.

## Frame, compare, decide

1. Use [context](skills/design-context/SKILL.md) to identify the actor, job, entry, constraints, success signal and open assumptions. Distinguish strategic audience decisions from local design fit.
2. Use [information architecture](skills/design-information-architecture/SKILL.md) when grouping, finding or moving between objects matters. Use [options](skills/design-options/SKILL.md) to compare different mechanics. Trace the same critical tasks, including a failure or recovery, and keep the costs for each relevant persona visible. Distinguish competing approaches from modes that can coexist. Use [precedents](skills/design-precedents/SKILL.md) to transfer mechanisms with limits.
3. Use the [decision record](skills/design-judgment/SKILL.md) to capture a provisional choice or a testable deferral. Keep binding constraints, estimated fit, evidence strength, reversibility and authority separate. An attractive interface or a high score cannot resolve a constraint violation.
4. When a prototype helps, choose the fidelity and output medium that answer the question. Keep user tasks in the product interface and decision evidence in the handoff. Inspect the actual result with [validation](skills/design-validation/SKILL.md). Obtain independent judgment when available and useful. Name which checks were observed, who reviewed them and what remains unknown. Framework coverage, design judgment and user outcomes are separate.
5. Use [iteration](skills/design-feedback-controller/SKILL.md) when evidence changes a decision. Reopen the earliest affected decision and its dependents. Retain decision history.

## Choose capabilities at runtime

Use a suitable capability already available in the agent harness. An editor can author a deliverable, a browser or renderer can inspect it, search can verify a public source, and an available reviewer can assess an artifact. Pick by task and permission. Tool choice, rendering format and file layout remain open. This package ships instructions and library records. If a capability is unavailable, use a compatible available medium or record the specific unverified step. A tool result never grants release authority.
