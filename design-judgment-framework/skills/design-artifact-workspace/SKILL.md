---
name: design-artifact-workspace
description: Publish inspectable, versioned design artifacts and feedback in an environment selected for the actual review jobs; retains optional local HTML document/workbench adapters.
---
# Make decisions inspectable without prescribing a shell

Read root references/REVIEW_ENVIRONMENTS.md. Identify the review jobs, relevant people, artifact relationships and input context before choosing a document, canvas, focused workspace, time-based view, conversational interface or another fitting environment. Preserve a user-fixed format. Do not silently infer a left rail, stage tabs or click-through pages from this skill's name or bundled templates.

Every meaningful artifact remains inspectable: problem framing, evidence, assumptions, persona/job definition, information models, alternatives, choices, governance and validation. Retain stable IDs, versions, source/provenance, review state, unresolved questions and feedback anchors. Views/modes reference the same objects rather than disconnected copies. Distinguish reviewer preferences, hypotheses, observations and verified research. Review status is not organization-policy approval or release authority.

Use representations for their jobs: readable labels and necessary prose, diagrams for meaningful relationships/processes, tables for exact comparisons, icons where understood or labeled, spacing/dividers for appropriate grouping. Follow root references/VISUAL_JUDGMENT.md. Do not turn every stage into a report section or add visuals to satisfy a quota. Full records and evidence remain accessible through progressive inspection.

For spatial or other bespoke environments, define orientation, context retention, detail/selection behavior, input equivalents, recovery and source access. Host agents author/test these interactions. This package does not supply a complete canvas engine or live collaboration/agent service.

## Optional document compatibility adapters

scripts/workbench.py produces the existing continuous outline/reference-pane view. scripts/workspace.py produces the preserved manifest/block view. Their shell is fixed **within those adapters**; their project sections remain configurable. Choose these adapters only when they fit the job or an existing workflow must remain compatible. references/WORKSPACE_CONTRACT.md describes their legacy data format.

Existing commands remain supported:

```sh
python3 scripts/workspace.py build --project project.json --policy profiles/iteration-policy.json --out review.html
python3 scripts/workspace.py record --project project.json --artifact event.json --policy profiles/iteration-policy.json --out review.html
```

Keep original records, versioned notes/statuses, local assets, accessible enlargement, keyboard/touch/focus behavior, project/policy import/export and source access where applicable. Do not automatically publish, add tracking or disclose private material. Browser edits/export do not silently change agent state or activate policy.

## Evaluation and iteration

Use the root v1.4 decision assessment before delivery evaluation. An interface is a test of whether the reasoning is expressed coherently, not a substitute for evaluating that reasoning. Test primary review jobs and important input/viewport contexts in the actual artifact. Record uncertainty; do not claim full accessibility or user success without appropriate verification.

Export version-bound feedback. The host can use scripts/ingest_reviews.py with the compatible project manifest, investigate each claim and invoke design-feedback-controller. Custom environments need an explicit adapter to that schema; do not claim the prototype's own JSON is already integrated. Mark affected artifacts stale and preserve history when re-entering a decision.
