"""Author a synthetic exploration record. All scenarios below are authored, not observed."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def action(before, verb, after):
    return {"before": before, "action": verb, "after": after}


def trial(sid, steps, context, limit):
    return {"scenario_id": sid, "basis": "authored_walkthrough", "actions": steps,
            "artifact_ids": ["a-model", "a-comparison", "a-probes"],
            "retained_context": context, "failure_or_limit": limit}


model = {
    "truth_boundary": "Synthetic proposed information model, not an inventory of an existing lab system.",
    "objects": [
        {"id": "anomaly", "version": 1, "meaning": "Anomaly identity, observed event time, ingestion time, source and triage state; sample and batch links can be unresolved."},
        {"id": "sample-batch", "version": 1, "meaning": "Stable sample/batch identities, memberships with effective dates and explicit ambiguous/missing links."},
        {"id": "instrument-change", "version": 1, "meaning": "Instrument identity and versioned change event; event time, recorded time and effective time remain distinct."},
        {"id": "incident", "version": 1, "meaning": "Prior investigation with its own scope, evidence and outcome; similarity does not assert equivalence."},
        {"id": "evidence", "version": 1, "meaning": "Immutable source-version reference with locator, author/source, event/ingest times, access state and supersession relation; source absence is visible."},
        {"id": "claim", "version": 1, "meaning": "Hypothesis with support and contradiction edges to exact evidence versions; confidence is asserted with its basis, never inferred from position or link count."},
        {"id": "review", "version": 1, "meaning": "Versioned snapshot of question, case, selected claims/evidence, unresolved issues and decisions; newer evidence creates a visible delta."},
        {"id": "action", "version": 1, "meaning": "Proposed next action with stable ID, owner acknowledgement, check-back condition/date and links to review/claim versions; no operational command is executed."}
    ],
    "relationship_types": ["anomaly concerns sample", "sample belongs to batch", "batch processed on instrument", "change affects instrument", "incident concerns related entity", "evidence supports/contradicts claim", "review cites claim/evidence version", "action follows review"],
    "invariants": [
        "Views resolve shared IDs and versions; changing view retains case, working question, selected sources, unresolved flags and navigation return point.",
        "User-added relationship, suggested similarity and source-documented relationship have different provenance and can be contested.",
        "Review snapshots remain reproducible; a later source revision is a delta rather than silent replacement.",
        "Chat discussion can annotate a stable claim or evidence anchor; it does not overwrite evidence or count as an accepted action.",
        "Permissions and missing source access travel with references; the system cannot promise sources that the role cannot inspect.",
        "Proposed lab actions remain separate from authority to carry them out; actual operational approval rules are unknown."
    ],
    "minimal_states": ["new", "triage-in-progress", "investigation", "ready-for-joint-review", "review-needs-revisit", "action-proposed", "action-acknowledged", "reopened"],
    "transition_rules": [
        "Missing evidence can produce explicit escalation rather than forcing a completed triage answer.",
        "A correction to cited evidence flags affected claims/reviews; it does not automatically invalidate or confirm them.",
        "An action is accountable only when an identified owner acknowledges it; a proposal remains visibly unaccepted.",
        "Any role's change is attributed, versioned and recoverable; conflicting edits require resolution rather than last-write wins."
    ]
}

probes = [
    {"id": "p-orient-relate", "candidate_ids": ["c-case", "c-field"], "scenario_ids": ["s-triage", "s-relate"],
     "hypothesis": "A guided case helps newcomers orient; a persistent field helps familiar scientists keep relational context. Both effects may depend on task familiarity rather than role alone.",
     "method": "Proposed counterbalanced storyboard/state probes using the same synthetic evidence and goals, followed by a partial mechanism prototype only if needed. Include newly assigned technicians and familiar scientists when actual participants are available; none have been recruited or tested.",
     "inspect": ["Correct case/sample/batch identification", "A justified next action or explicit escalation", "Return to the original question after inspecting multiple sources", "Ability to challenge a misleading relationship", "Role-specific assistance, context-reconstruction burden and elapsed task time"],
     "discriminator": "Prefer the case for organizing work only if it supports novice orientation without materially suppressing scientist investigation. Prefer the field only if its relational benefit survives novice entry and source-verification tasks; first test a focus route if orientation fails.",
     "stop_condition": "Unnoticed wrong case identity or treating a suggested relationship as a sourced fact requires redesign before further fidelity.",
     "results": "Not run."},
    {"id": "p-time", "candidate_ids": ["c-time"], "scenario_ids": ["s-relate", "s-reopen"],
     "hypothesis": "Aligned changes across time can expose useful comparisons without inviting causal certainty from coincidence.",
     "method": "Proposed synthetic replay with a relevant change, a coincidental change, uncertain clock alignment, incomplete timestamps and an undated source; compare an event-led versus non-temporal explanation task.",
     "inspect": ["Explicitly checks competing explanations", "Finds the undated source", "Distinguishes effective time from recorded time", "Recovers the exact comparison scope", "Cites evidence rather than temporal proximity"],
     "discriminator": "Advance time as the organizing environment only if both temporal and non-temporal tasks work. If value is narrow, test it as an evidence-comparison lens inside the case or field; if timestamps cannot support it, omit temporal comparison until source quality improves.",
     "stop_condition": "False causal commitment caused by alignment or silent omission of undated evidence.",
     "results": "Not run."},
    {"id": "p-review-action", "candidate_ids": ["c-case", "c-field", "c-time"], "scenario_ids": ["s-review", "s-action"],
     "hypothesis": "An anchored review snapshot with explicit deltas and owner acknowledgement can preserve disagreement while producing an accountable next step.",
     "method": "Proposed joint-review role simulation followed by actual role-based research if authorized. Inject a source correction after a snapshot; have the suggested owner decline the action once. Scripted role simulation is not user evidence.",
     "inspect": ["Correction noticed and affected claim revisited", "Disagreement and missing evidence stay visible", "All reviewers can retrieve the same source version", "Declined action remains unaccepted", "Next action has acknowledged owner and check-back condition"],
     "discriminator": "Every organizing environment must meet these minimums. If all fail, reopen the shared model and collaboration mechanism before choosing a shell.",
     "stop_condition": "Stale evidence accepted as current, erased disagreement or an unowned action presented as committed.",
     "results": "Not run."},
    {"id": "p-return-access", "candidate_ids": ["c-case", "c-field", "c-time"], "scenario_ids": ["s-reopen", "s-triage"],
     "hypothesis": "A stable saved scope and explicit version delta reduce context reconstruction across shifts, including non-pointer operation.",
     "method": "Proposed interrupted/re-entry probe, including keyboard-only inspection, linear relationship navigation and source access denial. Test relevant devices once their constraints are known.",
     "inspect": ["Recovers original question and working set", "Identifies changed evidence without losing old review", "Equivalent expansion/comparison and no hover-only source detail", "Predictable focus and recovery from wrong expansion", "Understands unavailable source and can escalate"],
     "discriminator": "Use failure to revise the particular retention/access mechanism. Do not infer that the entire field or time paradigm is inaccessible without this probe.",
     "stop_condition": "Important evidence or actions cannot be reached with the intended input method.",
     "results": "Not run."}
]

record = {
    "schema_version": "design-exploration-1", "id": "lab-anomaly-open-20261129", "author_id": "framework-forward-open",
    "fixture_only": True,
    "scope": {"kind": "new_experience", "basis": "Synthetic request: investigate lab sample-processing anomalies across event list, documents and chat; navigation and interface format are explicitly open. Only reasoning artifacts and the author's evaluator output are requested.",
              "decision_subject": "Which organizing mechanisms to explore for shared anomaly investigation, and which assumptions should discriminate them before interface selection.",
              "innovation_requested": True, "persona_tradeoffs_relevant": True},
    "evidence_boundary": {"supplied_context": "The request describes current fragmentation and role needs; it is synthetic evaluation material, not verified field research.",
                          "authored_material": "Candidate mechanisms, information model, scenarios, persona effects and probe criteria are hypotheses or inference.",
                          "actual_execution": "Only authoring and deterministic record evaluation are performed. No prototype/user observations, independent review, policy approval or operational action.",
                          "policy": "No approved organization policy is supplied or needed for this exploratory reasoning comparison. The available demo policy fixture is not used."},
    "jobs": [
        {"id": "j-triage", "question": "What anomaly is this, what is known now, and what is the justified next step or escalation?", "success_signal": "Technician identifies the correct anomaly/sample/batch scope, finds the source and can name the next step with explicit uncertainty; no actual improvement measured."},
        {"id": "j-investigate", "question": "How might batches, prior incidents, instrument changes and evidence relate to this anomaly?", "success_signal": "Scientist can compare and challenge explanations, retrieve exact supporting/contradicting versions and return to the working question across interruptions; unmeasured."},
        {"id": "j-review", "question": "What does the team agree or disagree about, using which evidence and unresolved questions?", "success_signal": "Lead conducts a scoped review where participants inspect the same references, notice corrections and preserve dissent; unmeasured."},
        {"id": "j-commit", "question": "What accountable next action follows, who accepts it, and when or under what condition will the team revisit?", "success_signal": "Review yields an acknowledged owner, next step and check-back condition linked to evidence; unaccepted proposals remain explicit; unmeasured."}
    ],
    "personas": [
        {"id": "p-tech", "label": "Newly assigned technician", "basis": "Role/situation supplied by synthetic request. Limited local familiarity is a hypothesis, not a permanent expertise label."},
        {"id": "p-scientist", "label": "Familiar scientist investigating an anomaly", "basis": "Role/situation supplied by synthetic request. Associative investigation and context recall needs are hypothesized."},
        {"id": "p-lead", "label": "Team lead facilitating joint review", "basis": "Role supplied by synthetic request. Review facilitation, action acceptance and interruption patterns are hypothesized."}
    ],
    "scenarios": [
        {"id": "s-triage", "job_id": "j-triage", "persona_id": "p-tech", "start": "An incoming anomaly refers to a sample whose batch link is ambiguous; one source is unavailable.", "goal": "Identify the case and known scope, inspect provenance, and propose a justified triage step or explicit escalation without inventing a batch link."},
        {"id": "s-relate", "job_id": "j-investigate", "persona_id": "p-scientist", "start": "An anomaly may relate to two batches, a prior incident and an instrument change; a similar-looking incident contains contradictory evidence and one source is undated.", "goal": "Compare competing explanations, challenge an apparent relationship and retain the original question while traversing sources."},
        {"id": "s-review", "job_id": "j-review", "persona_id": "p-lead", "start": "The review packet is assembled but a cited evidence version is superseded just before discussion and two team members disagree.", "goal": "Bring participants to the same review scope, inspect the delta and decide whether affected claims need revisiting while preserving dissent."},
        {"id": "s-action", "job_id": "j-commit", "persona_id": "p-lead", "start": "Review ends with uncertainty; a suggested owner declines a proposed follow-up.", "goal": "Keep the action unaccepted until an owner acknowledges a specific next step and check-back condition; link it to the review and unresolved evidence."},
        {"id": "s-reopen", "job_id": "j-investigate", "persona_id": "p-scientist", "start": "After a shift interruption the scientist returns to the case; new source evidence changes an instrument relation while the earlier review remains archived.", "goal": "Recover the original working scope, inspect the change and reopen the affected claim without rewriting the earlier evidence snapshot."}
    ],
    "artifacts": [
        {"id": "a-brief", "version": 1, "kind": "decision_brief", "path": "decision-brief.md", "related_ids": ["a-model", "a-comparison", "a-probes", "a-counterfactuals"], "content": "Concise decision on what to explore, role costs, experiments and limits."},
        {"id": "a-model", "version": 1, "kind": "information_model", "related_ids": ["a-comparison", "a-probes"], "content": model},
        {"id": "a-comparison", "version": 1, "kind": "candidate_comparison", "related_ids": ["a-model", "a-probes"], "content": "The candidates array is the authoritative comparison: three substitute organizing environments, identical scenario goals, authored state traces, shared complementary lenses, and separate persona costs."},
        {"id": "a-probes", "version": 1, "kind": "probe_plan", "related_ids": ["a-model", "a-comparison"], "content": probes},
        {"id": "a-counterfactuals", "version": 1, "kind": "counterfactual_analysis", "related_ids": ["a-comparison", "a-probes"], "content": "The counterfactuals array records how different work contexts change the exploration recommendation."}
    ],
    "lenses": [
        {"id": "l-triage", "purpose": "Orient to the anomaly and missing information; supports escalation and expert direct entry.", "job_ids": ["j-triage"], "artifact_ids": ["a-model"]},
        {"id": "l-evidence", "purpose": "Inspect source provenance, compare explanations and evidence deltas; can include temporal comparison when useful.", "job_ids": ["j-investigate"], "artifact_ids": ["a-model"]},
        {"id": "l-review", "purpose": "Freeze a scoped shared review, inspect contested claims and later source deltas.", "job_ids": ["j-review"], "artifact_ids": ["a-model"]},
        {"id": "l-action", "purpose": "Propose and acknowledge an action with a check-back condition anchored to the review.", "job_ids": ["j-commit"], "artifact_ids": ["a-model"]}
    ],
    "audience_decision": {"status": "proposed", "actor_type": "agent", "primary_persona_ids": ["p-tech", "p-scientist", "p-lead"],
                          "rationale": "No strategic primary audience is fixed. Preserve minimum technician orientation and lead accountability while testing scientist investigation depth; do not average away a role's failure."},
    "candidates": [], "persona_impacts": [], "mechanism_transfers": [],
    "counterfactuals": [
        {"what_changes": "Most work becomes repetitive, single-step triage under an established procedure, with scientists rarely investigating.", "decision_effect": "Prioritize the guided case and consider fixed procedural steps; reduce broad field exploration to exceptions.", "why": "Predictable routing and correct escalation dominate associative exploration. Evidence IDs and review/action accountability remain invariant."},
        {"what_changes": "Experienced scientists become the only users and frequently reason across non-temporal, many-to-many relationships.", "decision_effect": "Prioritize the relationship field and a keyboard/list equivalent; keep guided entry as an optional route rather than the organizing spine.", "why": "The benefit of spatial working-set persistence becomes more relevant while novice entry cost falls. This is a proposed change, not an approved audience decision."},
        {"what_changes": "Instrument telemetry has reliable effective timestamps and most anomalies concern change boundaries.", "decision_effect": "Move temporal comparison into the broad organizing-environment comparison alongside the case and field, rather than only a targeted probe.", "why": "The temporal invariant aligns with the dominant question; retain checks for coincidence and non-temporal explanations."},
        {"what_changes": "Timestamp quality is poor, links are incomplete or important documents cannot be accessed by technicians.", "decision_effect": "Deprioritize time as the main environment and probe provenance/missingness in every candidate before relational expansion. If most links cannot be sourced, prefer explicit unresolved questions over a dense field.", "why": "A representation must not turn absent data into reassuring structure. A reliable identity/version model remains necessary across all forms."},
        {"what_changes": "Technicians work mainly on a small touch device or with gloves; direct manipulation proves impractical.", "decision_effect": "Give the case an earlier device probe and test field expansion through stable lists and explicit actions before abandoning the field mechanism.", "why": "Input cost may alter the preferred environment; persistent relationships are separable from drag gestures or hover details."}
    ],
    "selection": {"candidate_ids": [], "rationale": "No environment winner is selected. Explore case versus field on the broad shared scenarios; use a targeted temporal probe to determine whether time should organize work or complement another environment. All remain plausible until discriminating evidence exists.", "rejections": []},
    "review": {"reviewer": {"id": "framework-forward-open", "independent_from_author": False}, "kind": "author_self_assessment", "checks": {}},
    "execution_limits": ["No external research or services were contacted.", "No actual people, sessions, measurements or prototype observations exist.", "No final interface or product was implemented.", "No policy or operational authority is inferred.", "Independent decision judgment remains unresolved; no approval request is manufactured to fill that record."]
}

jobs = [x["id"] for x in record["jobs"]]
lenses = [x["id"] for x in record["lenses"]]

case = {"id": "c-case", "name": "Guided investigation case", "environment": "Question-led case dossier with reversible progression and expert direct entry",
        "rationale": "Explicit unanswered questions can give a newcomer a starting point and turn evidence into an inspectable account; skipping and revisiting must preserve scientists' open investigation.",
        "job_ids": jobs, "lens_ids": lenses,
        "behaviors": {
            "navigation": ["Advance among explicit investigation questions; jump to unresolved questions or cited sources and return to the same question."],
            "manipulation": ["Attach source-version evidence to a claim, mark a question unresolved, reorder the proposed account and undo a step."],
            "disclosure": ["Show a minimal case orientation first; open source details or competing explanations on demand without closing the working question."],
            "state_retention": ["Save answers, unanswered questions, selected evidence versions and the active question as one versioned case state."],
            "collaboration": ["Review a frozen case packet together, anchor dissent to claims and propose an action that becomes accepted only after owner acknowledgement."]},
        "trials": [
            trial("s-triage", [action("New anomaly; batch unresolved", "Enter case and inspect identity/source question", "Case identity retained; batch ambiguity and missing access visible"), action("Orientation question unresolved", "Record missing link and propose escalation rather than a guessed answer", "Triage-in-progress with explicit unresolved question and proposed next step")], "Anomaly ID, original source, missing batch and active question survive source inspection.", "Questions may encourage mechanical completion. Source denial and escalation must not be presented as a completed diagnosis; untested."),
            trial("s-relate", [action("Case question: explain anomaly", "Jump to related entities and attach incident, batch and change evidence to competing claims", "Two claims cite exact versions; working question remains anchored"), action("Prior incident seems similar", "Inspect contradictory and undated sources, then return to the claim", "Contradiction retained; claim remains uncertain rather than accepted")], "Question, entity IDs, source versions and open contradictions persist across source jumps.", "Narrative structure may impose a premature sequence or make open exploration laborious. Expert bypass needs probing."),
            trial("s-review", [action("Case packet cites evidence v1; v2 arrives", "Open review snapshot and inspect changed-source marker", "Packet remains reproducible; affected claim and delta are linked"), action("Reviewers disagree", "Record both positions and mark claim for revisit", "Review-needs-revisit; dissent and evidence versions retained")], "Review ID, v1 citations, v2 delta, claim anchors and unresolved disagreement stay shared.", "A tidy dossier may conceal unresolved issues if summary rules omit them; authored behavior requires testing."),
            trial("s-action", [action("Uncertain review; action proposed to an owner", "Record owner decline", "Action remains proposed/unaccepted with review link"), action("Follow-up refined", "Capture a new owner's acknowledgement and check-back condition", "Action-acknowledged with specific next step, named owner and review version")], "Review version, unresolved evidence, acceptance history and check-back condition remain attached.", "Completing the case may feel like closure before action acceptance. The distinction needs a direct probe."),
            trial("s-reopen", [action("Paused case; earlier review archived; new evidence changes instrument link", "Resume saved question and inspect version delta", "Original working state restored alongside changed relation"), action("Claim affected", "Reopen claim and create a new case revision", "Reopened investigation linked to immutable earlier review")], "Earlier question, old citations, source return point and new change remain inspectable.", "Long cases can bury the original question; persistence alone does not prove easy recovery.")
        ]}

field = {"id": "c-field", "name": "Persistent relationship field", "environment": "Typed relationship field with saved working sets, focus route and equivalent linear traversal",
         "rationale": "Persistent related objects may let scientists move between evidence and overview without reconstructing their investigation. A suggested focus route must make entry and meaning legible for newcomers.",
         "job_ids": jobs, "lens_ids": lenses,
         "behaviors": {
             "navigation": ["Enter at the anomaly; expand a typed relationship in place, collapse irrelevant branches, traverse the same links through a stable list and return to saved scope."],
             "manipulation": ["Collect objects into a working set, add or contest a typed relationship, compare selected evidence and undo expansion without losing objects."],
             "disclosure": ["Select an object or relation for exact-source detail; a focus route suggests an inspectable starting link while preserving the wider field."],
             "state_retention": ["Persist working-set IDs, relation provenance, expanded scope, question and personal arrangement; shared data changes produce explicit deltas."],
             "collaboration": ["Lead creates a shared review selection from the field; collaborators follow a focus anchor or inspect independently, with comments and actions anchored to versioned objects."]},
         "trials": [
             trial("s-triage", [action("Anomaly focus; batch edge unresolved", "Follow the suggested identity/source route and inspect the edge provenance", "Known sample link and unresolved batch remain distinct; wider scope unchanged"), action("Source unavailable", "Mark missing evidence and propose escalation from the anomaly anchor", "Explicit unresolved state and triage next-step proposal")], "Anomaly focus, expanded sample relation, ambiguity and return point remain stable.", "A newcomer may follow the most salient edge or read proximity as proof. Focus-route effectiveness is an open probe, not a disqualification."),
             trial("s-relate", [action("Anomaly focus with original question", "Expand batch, incident and instrument links and collect them into a working set", "Related objects remain present with typed, sourced or suggested relations"), action("Incident suggests an explanation", "Inspect contradictory and undated sources, contest the suggested link and compare claims", "Competing explanations remain visible; contested edge does not become fact")], "Working question, entities, supporting and contradicting source versions stay in the saved field.", "Expansion can overwhelm or imply spurious relationships; typed links and collapse/recovery must be tested with real input needs."),
             trial("s-review", [action("Review selection points to object/evidence v1; v2 arrives", "Follow lead focus anchor and open delta for the selected claim", "All see the same review scope; old snapshot and new source remain distinct"), action("Reviewers disagree about a link", "Anchor each position to the relation and mark it contested", "Review-needs-revisit with dissent and source versions preserved")], "Review selection, shared focus anchor, original object versions and personal return scope are retained.", "Personal arrangements can create mismatched spatial references. Stable IDs and leader focus must carry shared meaning."),
             trial("s-action", [action("Contested relation in review; action proposed", "Record the owner's decline on the review-linked action", "Unaccepted action remains distinct from an acknowledged action"), action("Action revised and assigned", "Capture acknowledgement and a check-back condition against the selected claim", "Accepted next step remains anchored to review/claim versions")], "Contested relationship, review ID, acceptance history and next check-back remain connected.", "An action object could vanish outside the visible field; review/action lens must keep unaccepted work discoverable."),
             trial("s-reopen", [action("Saved field interrupted; source revision changes instrument relation", "Restore working set and inspect explicit changed-edge delta", "Original question and selected objects restored; old and new link versions distinguishable"), action("Explanation no longer supported", "Reopen the affected claim without moving or overwriting archived review objects", "Reopened state linked to earlier review and new evidence")], "Scope, object identities, personal arrangement, evidence versions and archived review remain stable.", "Stable coordinates may outlive their useful meaning. Return-to-question recovery is untested; list equivalence must expose deltas too.")
         ]}

time = {"id": "c-time", "name": "Temporal comparison investigation", "environment": "Reversible event/cohort comparison with saved scopes and undated-evidence shelf",
        "rationale": "Before/after and cohort comparison can expose what changed around an anomaly. Temporal ordering is a clue requiring non-temporal comparison, timestamp uncertainty and contradictory evidence.",
        "job_ids": jobs, "lens_ids": lenses,
        "behaviors": {
            "navigation": ["Enter at anomaly time; move comparison boundaries or switch cohorts, with discrete keyboard steps and explicit ranges rather than only free scrubbing."],
            "manipulation": ["Align two evidence scopes by effective time or cohort, branch a comparison, pin a competing explanation and restore the previous range."],
            "disclosure": ["Inspect an event's exact version and time basis alongside changes; open undated or non-temporal evidence from a persistent shelf."],
            "state_retention": ["Persist reference point, ranges, cohort filters, alignment basis, selected evidence versions, question and saved comparison branches."],
            "collaboration": ["Share a reproducible comparison snapshot, replay a change in scope, annotate a difference and acknowledge review-linked follow-up actions."]},
        "trials": [
            trial("s-triage", [action("Anomaly is incoming; sample/batch identity ambiguous", "Inspect anomaly identity and time provenance before setting a comparison range", "Identity anchored; unresolved batch and uncertain scope visible"), action("Source unavailable", "Record missingness and propose escalation without default cohort assignment", "Triage next-step proposal with no fabricated batch alignment")], "Anomaly identity, time basis, source denial and unassigned scope remain anchored.", "A time-first entry can draw attention away from identity and missing evidence. Basic triage may require too much scope setup."),
            trial("s-relate", [action("Anomaly selected; two batches, incident and change are possible factors", "Set two cohorts/ranges and inspect aligned changes with their time bases", "Saved comparison distinguishes effective and recorded times; original question retained"), action("Instrument change appears near anomaly", "Open contradictory incident evidence and undated shelf; pin a non-temporal alternative", "Coincidence and competing explanation remain explicit, with versioned citations")], "Question, reference point, scope/filter/alignment settings and undated evidence remain available.", "Alignment may bias causal interpretation; incomplete time data or off-axis explanations may make this a lens rather than a suitable spine."),
            trial("s-review", [action("Shared comparison cites v1; corrected v2 changes effective time", "Open review snapshot and replay only the scope/evidence delta", "Original comparison remains reproducible; changed alignment and affected claim exposed"), action("Reviewers disagree on cause", "Annotate the difference with both interpretations and mark for revisit", "Review-needs-revisit; temporal proximity does not become agreed causation")], "Snapshot ranges, cohorts, evidence versions, time basis and dissent remain shared.", "A compelling replay can imply causation or divert attention from undated sources. A review must challenge the alignment itself."),
            trial("s-action", [action("Uncertain comparison; owner declines proposed follow-up", "Record decline on action linked to comparison/review snapshot", "Action remains proposed; reproducible comparison retained"), action("Follow-up revised", "Capture owner acknowledgement and check-back condition", "Accepted action cites the review version and unresolved alternative")], "Comparison scope, unresolved alternative, review version and action acceptance history persist.", "A temporal event marker is insufficient for action accountability; a separate action state is necessary."),
            trial("s-reopen", [action("Interrupted comparison; new evidence revises instrument relation/time", "Restore saved ranges, cohorts and original versions; inspect new-source delta", "Old comparison remains available beside revised time/relation basis"), action("Earlier comparison misleading", "Branch a new comparison and reopen affected claim", "Earlier review reproducible; new branch and claim reference the correction")], "Question, boundaries, filters, alignment choice, versions and previous review remain recoverable.", "Clock corrections and shifted boundaries may confuse users; visible scope/version labels need a discriminating recovery probe.")
        ]}

record["candidates"] = [case, field, time]

impacts = {
    "c-case": {
        "p-tech": ("Explicit starting questions and unresolved states may support orientation and escalation.", "Question progression may be work when the anomaly is familiar; labels may require local knowledge.", "Can newly assigned people skip safely and recognize that unknown is an acceptable state?"),
        "p-scientist": ("Evidence-to-claim attachments may support a coherent, inspectable investigation.", "A linear account may force premature structure or repeated navigation during associative work.", "Does expert direct entry actually preserve context, or merely add another navigation path?"),
        "p-lead": ("A bounded packet may help focus review and action ownership.", "Someone must maintain the account; a tidy summary could hide dissent.", "Can the lead spot evidence corrections and incomplete ownership without re-reading everything?")},
    "c-field": {
        "p-tech": ("A focus route and typed relationships may expose what to inspect next while retaining the anomaly.", "Open scope, relation semantics and arranging objects may add learning cost.", "Does the focus route work without help, and can a novice tell sourced links from suggestions?"),
        "p-scientist": ("Persistent related objects may preserve associative context and competing explanations.", "Expansion management, provenance checks and personal arrangement may become overhead.", "Does persistent scope improve recovery over stable case anchors on realistic investigations?"),
        "p-lead": ("A shared selection may focus discussion while preserving the wider investigation.", "Participants may use different arrangements or follow different branches.", "Do stable IDs and focus anchors keep the review aligned without forcing synchronized navigation?")},
    "c-time": {
        "p-tech": ("An anomaly-anchored comparison may make immediate changes easier to inspect.", "Time/cohort setup may delay basic identity checking and triage.", "Can entry stay simple while avoiding guessed scope or false causal confidence?"),
        "p-scientist": ("Reversible comparisons may expose change boundaries and reproducible explanations.", "Non-temporal relations, undated evidence and clock uncertainty require extra attention.", "When is time the dominant reasoning axis, and when does it bias or exclude useful work?"),
        "p-lead": ("A saved comparison can make the evidence behind a decision reproducible.", "A compelling replay can dominate discussion and obscure unresolved alternatives.", "Can the lead challenge the comparison basis and leave with an accepted action rather than a persuasive story?")}
}
for cid, people in impacts.items():
    for pid, (benefit, burden, uncertainty) in people.items():
        record["persona_impacts"].append({"candidate_id": cid, "persona_id": pid, "benefit": benefit,
                                         "burden": burden, "uncertainty": uncertainty, "basis": "hypothesis"})

record["mechanism_transfers"] = [
    {"source_workflow": "Inspect-before-commit execution plan and reversible checklist", "candidate_id": "c-case", "target_job_ids": jobs,
     "mechanism": "Represent intended reasoning steps and unresolved prerequisites before committing an outcome; inspect sources and revise without losing the active question.",
     "preserved_invariant": "A visible plan and its unresolved state remain distinct from execution/commitment; going back does not erase completed inspection.",
     "adaptation": "Lab anomaly reasoning is not a fixed algorithm: questions can be skipped, reordered or marked unknown; operational action is proposed separately from authority to perform it.",
     "breaks_when": "Open-ended investigation cannot be represented without forcing premature conclusions or excessive question maintenance. Probe s-relate and expert bypass.",
     "action_mapping": [
         {"source_action": "Inspect a proposed step's prerequisite", "target_action": "Open the source-version evidence behind an investigation question", "target_feedback": "Question remains active; supported, contradicted and missing evidence are explicit."},
         {"source_action": "Revise the plan before commit", "target_action": "Reopen a claim and revise proposed follow-up", "target_feedback": "New revision preserves earlier review and leaves action unaccepted until acknowledgement."}]},
    {"source_workflow": "Persistent workbench with reversible object grouping", "candidate_id": "c-field", "target_job_ids": ["j-triage", "j-investigate", "j-review"],
     "mechanism": "Keep inspected objects present while expanding relationships, selecting working groups and moving between detail and overview.",
     "preserved_invariant": "Inspection changes the working set without destroying the original object identities or return context; grouping is a view operation, not a factual relationship.",
     "adaptation": "Use typed sourced/contested edges, saved IDs and a keyboard/list equivalent; object position never asserts causality or importance. Shared reviews use focus IDs rather than coordinates.",
     "breaks_when": "Object management costs exceed context benefit, or users infer truth from proximity. Probe newcomer entry, misleading links and interrupted return.",
     "action_mapping": [
         {"source_action": "Bring a related object onto the workbench", "target_action": "Expand a batch/incident/instrument relation in place", "target_feedback": "Original anomaly remains; new object's type, source and uncertainty are visible."},
         {"source_action": "Select a group for discussion", "target_action": "Create a review selection from claim/evidence IDs", "target_feedback": "Participants share a versioned scope and focus anchor while personal working context is retained."}]},
    {"source_workflow": "Debugger snapshot comparison and reversible replay", "candidate_id": "c-time", "target_job_ids": ["j-investigate", "j-review"],
     "mechanism": "Save comparison scopes and inspect what differs across state snapshots without destroying a previous state.",
     "preserved_invariant": "A comparison is reproducible only when reference point, scope, alignment assumptions and source versions are retained.",
     "adaptation": "Lab events cannot be deterministically replayed like software: this is evidence inspection only. Show effective/recorded time, clock uncertainty and undated evidence; add cohort and non-temporal alternatives.",
     "breaks_when": "Data cannot support reliable alignment or users equate temporal proximity with cause. Probe coincidental changes and missing timestamps.",
     "action_mapping": [
         {"source_action": "Compare before and after snapshots", "target_action": "Align two batch/time scopes and inspect instrument/evidence differences", "target_feedback": "Differences cite exact versions and time basis; non-temporal and contradictory evidence remain accessible."},
         {"source_action": "Restore a saved inspection state", "target_action": "Resume a comparison after a shift and open the source delta", "target_feedback": "Original question, filters and earlier review are retained alongside the revised evidence."}]}
]

record["review"]["checks"] = {
    "problem_framing": {"status": "pass", "observation": "Author self-assessment: the brief treats navigation as open and separates the three role situations, four jobs, organizing environment and evidence boundary. No renderer is a constraint; operational authority is unknown.", "artifact_ids": ["a-brief", "a-model"]},
    "behavioral_diversity": {"status": "pass", "observation": "Author self-assessment: question progression, in-place relationship expansion and reversible cohort/time comparison cause different actions, retained states and collaboration behavior across the same five authored scenarios. Diversity does not establish usability.", "artifact_ids": ["a-comparison"]},
    "persona_tradeoffs": {"status": "pass", "observation": "Author self-assessment: nine separate candidate/role entries retain benefits, burdens and unknowns; no fit score averages away technician entry cost or scientist exploration burden, and no audience is approved.", "artifact_ids": ["a-comparison", "a-brief"]},
    "mode_composition": {"status": "pass", "observation": "Author self-assessment: triage, source inspection, review and action are complementary lenses in all three substitutes. Shared IDs/versions and review deltas preserve identity; time may be retained as a specialist lens if its benefit is narrow.", "artifact_ids": ["a-model", "a-brief", "a-probes"]},
    "mechanism_transfer": {"status": "pass", "observation": "Author self-assessment: each candidate maps source action to target action and feedback with a useful invariant and explicit failure boundary. The debugger analogy excludes deterministic causal replay; the field excludes meaning from position. Mappings are plausible design inferences, untested.", "artifact_ids": ["a-comparison", "a-model", "a-probes"]},
    "counterfactual_sensitivity": {"status": "pass", "observation": "Author self-assessment: procedural triage, expert-only work, reliable time data, poor source quality and device/input changes alter probe priority or composition. Stable provenance and accountable actions remain justified invariants.", "artifact_ids": ["a-counterfactuals", "a-model", "a-probes"]}
}

(BASE / "design-exploration.json").write_text(json.dumps(record, indent=2) + "\n")
