# Human-approved organization policy

## Two supported setup paths

**Import:** preserve original documents byte-for-byte outside the extraction and record SHA-256, name, page/section locator and access date. `policy.py import` captures UTF-8 MD/TXT/JSON without interpreting it. For PDF/DOCX use host extraction, compare excerpts to the original, and disclose missing pages/OCR uncertainty. The agent semantically classifies claims; the importer does not pretend to do this automatically.

For each extraction record `{source_id, locator, original, classification, interpretation, suggested_change, disposition}`. Classification is parameter, principle, binding_constraint, precedent, exception, approval_rule or ambiguous. Disposition is pending/accepted/rejected with human rationale. Distinguish explicit source requirements from inferred preferences. Do not silently rewrite the organization's language. No supplied numeric weights means proposed weights, never approved defaults.

**Research:** establish domain, personas (role/familiarity/context), job, product goals and consequences first. Search primary published principles, documented product decisions and relevant precedents. Record claim, URL/section, retrieval date, evidence type, context, exceptions, limitations and conflicts. Research includes persona and task context, not just superficial competitor similarity. Missing browsing means a hypothesis library and research blocker, not invented citations.

Both paths converge on a reviewable policy: parameter definitions + recommended weights/rationale; actionable principles with many-to-many parameter strengths, contexts, exceptions and sources; conditional precedents; immutable binding constraints with verification instructions; permitted project overrides; autonomy mode; evidence/risk thresholds; locked journeys; budgets; unresolved conflicts and approval provenance.

## Parameters are not principles

Focus=85 expresses priority. "Reveal secondary detail while keeping essential information visible" guides action. One parameter can emphasize several principles and one principle can support several parameters. Domain/task context selects applicable principles before weights prioritize them. Weights alone do not invent a rule. Example numbers are heuristics requiring human approval, not industry measurements.

For delight, suggest meaningful progress feedback, responsiveness and considerate language only with source type and exceptions. Do not treat animation or personality as universal delight. Task completion, accessibility and binding constraints remain guardrails.

## Approval and versioning

Validate a proposal, surface unresolved conflicts, show original/imported versus suggested content and a diff against the last approved version. Review parameter sliders, included principles, conditional precedents, constraints, thresholds, autonomy, override permissions and all budgets. Obtain explicit approval of the exact policy ID/version/content hash. An "approved" label alone is insufficient.

`policy.py approve` requires a named human and exact statement. The HTML policy editor can export a content-bound human receipt after a named, explicit checkbox action. The agent must not perform that action. Either route is a local attestation, not authenticated identity. A production organization must protect activation/storage through its own access control. Reject fixture receipts for real work.

Keep each approved version as a separate immutable file. The digest covers all fields except approval. Changing principles, sources, weights, budgets, constraints or mode invalidates approval. A project can change only explicitly permitted weight keys and records its override alongside the approved baseline digest. A missing mapping or new domain can require an amendment; it is not permission to invent a new approved rule.

Policy research and proposed improvements can continue while safe project work proceeds, but a material proposal cannot activate until the human approves it. Source freshness and contradictions are reviewed by the host agent; the current engine validates provenance links, not factual truth or automatic expiry.
