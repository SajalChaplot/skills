#!/usr/bin/env python3
"""Apply approved policy to authored journey, IA and concept alternatives; build review artifacts."""
import argparse
import copy
import hashlib
from pathlib import Path
from policy import read, write, validate, digest
from decision_engine import evaluate
from prototype import render, validate_spec
from iteration import initial
import workspace

ROOT = Path(__file__).resolve().parent.parent


def explore(policy, project, allow_demo=False):
    validate(policy, approved=True, allow_demo=allow_demo)
    if not project.get("id") or not project.get("title") or not project.get("brief"):
        raise ValueError("Project needs id, title and brief")
    if project.get("policy_ref") != {"id": policy["id"], "version": policy["version"], "digest": digest(policy)}:
        raise ValueError("Project policy_ref must match approved policy content")
    if project.get("fixture_only", False) != bool(policy.get("approval", {}).get("fixture_only", False)):
        raise ValueError("Demo/real project and policy cannot be mixed")
    if project.get("journey_strategy") not in ("discover", "respect_locked", "improve_existing"):
        raise ValueError("Journey strategy must be explicit")
    if project["journey_strategy"] == "improve_existing" and not project.get("baseline_journey"):
        raise ValueError("Redesign needs a comparison baseline")
    if project["journey_strategy"] == "respect_locked" and not project.get("locked_steps"):
        raise ValueError("Locked flow needs ordered locked_steps")
    if project.get("locked_steps") != policy.get("locked_journey", []):
        raise ValueError("Project must preserve the approved organization journey")
    results, selected = {}, {}
    for stage, context in (("journeys", "journey"), ("ia", "ia"), ("concepts", "concept")):
        case = copy.deepcopy(project[stage])
        case["id"] = stage
        case["context"] = context
        opts = case["options"]
        if stage == "journeys" and len(opts) > 3:
            raise ValueError("Explore up to three meaningful primary journeys")
        if stage == "ia" and (len(opts) < 2 or len(opts) > 4) and not case.get("fewer_reason"):
            raise ValueError("Explore 2–4 IA alternatives or justify narrower scope")
        if stage == "concepts":
            if len(opts) > 4 or (len(opts) < 3 and not case.get("fewer_reason")):
                raise ValueError("Explore 3–4 concepts or explain why fewer are meaningful")
        models = [o.get("interaction_model") for o in opts]
        if any(not m for m in models) or len(models) != len(set(models)):
            raise ValueError("Alternatives must have distinct interaction/organization models")
        for o in opts:
            if not o.get("difference"):
                raise ValueError("Explain each alternative's meaningful structural difference")
            if stage == "journeys":
                for k in ("user", "job", "entry", "outcome", "steps", "failure_states", "dependencies"):
                    if k not in o:
                        raise ValueError(f"Journey needs {k}")
            if stage != "journeys" and o.get("upstream_id") != selected.get("journeys" if stage == "ia" else "ia"):
                raise ValueError("Downstream alternative refers to a different selected upstream decision")
        if stage == "journeys":
            case["required_steps"] = project.get("locked_steps", [])
        results[stage] = evaluate(policy, case, allow_demo)
        selected[stage] = results[stage]["preferred_option"]
        if not results[stage]["may_continue"]:
            return results, selected, None
    chosen = next(o for o in project["concepts"]["options"] if o["id"] == selected["concepts"])
    spec = chosen.get("prototype")
    validate_spec(spec)
    journey = next(o for o in project["journeys"]["options"] if o["id"] == selected["journeys"])
    represented = {s.get("journey_step") for s in spec["screens"]}
    if set(journey["steps"]) - represented:
        raise ValueError("Prototype must represent every selected primary journey step")
    plan = project.get("validation_plan", {})
    if not all(plan.get(k) for k in ("test", "users", "metric", "guardrails", "failure_criteria", "owner", "due_condition")):
        raise ValueError("Project needs a discriminating validation plan")
    return results, selected, spec


def manifest(policy, project, results, spec):
    sections = []
    def add_section(id, title, artifacts, group="Design"):
        sections.append({"id": id, "title": title, "group": group, "artifacts": artifacts})
    def art(id, title, blocks, stage="context", summary=""):
        return {"id": id, "title": title, "summary": summary, "version": 1, "review_status": "pending", "origin_stage": stage,
                "decision_id": stage, "evidence_level": "synthetic_fixture" if project.get("fixture_only") else "see_evidence_record", "blocks": blocks}
    add_section("policy", "Organization policy", [art("policy", "Policy and approval boundary", [{"type": "org_policy", "policy": policy}], summary="Adjusting controls creates a new proposal. Organization changes always require explicit human approval.")], "Setup")
    add_section("brief", "Brief & evidence", [art("brief", project["title"], [{"type": "text", "text": project["brief"]}, {"type": "callout", "heading": "Evidence boundary", "text": "Synthetic acceptance example; no user research or measured outcomes are claimed." if project.get("fixture_only") else project.get("evidence_boundary", "Inspect source types and limitations before committing.")}])], "Setup")
    for stage, title in (("journeys", "Journey exploration"), ("ia", "Information architecture"), ("concepts", "Concept comparison")):
        if stage not in results:
            continue
        r = results[stage]
        preferred_name = next((o["name"] for o in r["ranked_options"] if o["id"] == r["preferred_option"]), "None eligible")
        blocks = [{"type": "callout", "heading": r["selection_status"].replace("_", " ").capitalize(), "text": f"Preferred: {preferred_name} · Next: {r['gate'].replace('_', ' ')}. Scores are estimates. You can challenge this choice in the review notes."},
                  {"type": "table", "columns": ["Alternative", "Estimated fit /100", "Trade-off", "Next step"], "rows": [[o["name"], f"{o['score']:.1f}", "; ".join(o["tradeoffs"]), o["gate"].replace("_", " ")] for o in r["ranked_options"]]},
                  {"type": "text", "title": "Sensitivity", "text": "Preference-sensitive under ±10 slider probes." if r["preference_sensitive"] else "No winner change in the limited ±10 single-parameter probe; this is not exhaustive."}]
        if stage == "journeys":
            blocks += [{"type": "steps", "title": o["name"], "steps": o["steps"]} for o in project[stage]["options"]]
        elif stage == "ia":
            blocks.append({"type": "ia", "variants": [{"title": o["name"], "summary": o["difference"], "nodes": o["nodes"]} for o in project[stage]["options"]]})
        else:
            blocks.append({"type": "wireframes", "screens": [o["wireframe"] for o in project[stage]["options"]]})
        add_section(stage, title, [art(stage, title, blocks, stage)])
    traces = []
    for stage, r in results.items():
        for o in r["all_option_traces"]:
            traces.append(art(stage + "-" + o["id"], o["name"] + " — Why this decision?", [
                {"type": "table", "columns": ["Principle", "Weights → priority", "Fit /5 + rationale", "Evidence IDs / policy source IDs"], "rows": [[t["rule"], str(t["parameter_weights"]) + " → " + str(t["priority"]), str(t["fit"]["score"]) + " · " + t["fit"]["rationale"], ", ".join(t["fit"]["evidence_ids"]) + " / " + ", ".join(t["policy_source_ids"])] for t in o["principle_trace"]]},
                {"type": "text", "title": "Risk, confidence and reconsideration", "text": str(o["assessment"]) + "\nReconsider when: " + str(o["reconsider_when"])},
                {"type": "bullets", "title": "Evidence records", "items": [f"{e['id']} · {e['kind']} · {e['claim']} · {e['locator']} · {e['recorded_at']} · Limits: {e['limitations']}" for e in r["evidence"]]}], stage))
    add_section("trace", "Why these decisions?", traces, "Review")
    if spec:
        add_section("prototype", "Clickable prototype", [art("prototype", spec["title"], [{"type": "prototype", "title": spec["title"], "html": render(spec)}], "prototype")])
    add_section("validation", "Validation plan", [art("test-plan", "Next discriminating test", [{"type": "table", "columns": ["Field", "Plan"], "rows": [[k, str(v)] for k, v in project.get("validation_plan", {}).items()]}], "validation")], "Review")
    add_section("history", "Decision & iteration history", [art("initial-run", "Initial autonomous comparison", [{"type": "table", "columns": ["Decision", "Preferred", "Status", "Policy version"], "rows": [[k, str(v["preferred_option"]), v["selection_status"], policy["version"]] for k, v in results.items()]}, {"type": "text", "text": "Offline review exports structured feedback. A host agent must consume it, invoke the controller and regenerate dependent artifacts."}], "validation")], "Review")
    return {"project_id": project["id"], "title": project["title"], "version": 1, "domain": policy["context"],
            "project_status": "provisional" if spec else "blocked", "sections": sections,
            "workflow_history_section_id": "history", "organization_policy_digest": digest(policy)}


def run(policy, project, out, allow_demo=False):
    out = Path(out)
    if any((out / name).exists() for name in ("project.json", "iteration-state.json", "decisions.json")):
        raise ValueError("Run folder already contains project history; use feedback for revisions or a new folder for an explicit new run")
    results, selected, spec = explore(policy, project, allow_demo)
    out.mkdir(parents=True, exist_ok=True)
    write(out / "policy.snapshot.json", policy)
    write(out / "project.input.json", project)
    write(out / "decisions.json", results)
    write(out / "selection.json", selected)
    write(out / "iteration-state.json", initial())
    write(out / "project.json", manifest(policy, project, results, spec))
    if spec:
        (out / "prototype.html").write_text(render(spec), encoding="utf-8")
    elif (out / "prototype.html").exists():
        (out / "prototype.html").unlink()
    import workbench
    workbench.build(out / "project.json", out / "review.html", out / "decisions.json", out / "project.input.json")
    write(out / "run-status.json", {"status": "provisional_prototype" if spec else "needs_review", "selected": selected,
                                  "prototype_generated": bool(spec), "fixture_only": bool(project.get("fixture_only"))})
    return results, selected, spec


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--policy", required=True)
    p.add_argument("--project", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--demo", action="store_true", help="Allow synthetic fixtures only; never approves a real org")
    a = p.parse_args()
    run(read(a.policy), read(a.project), a.out, a.demo)
    print("Review artifacts written to " + a.out)


if __name__ == "__main__":
    main()
