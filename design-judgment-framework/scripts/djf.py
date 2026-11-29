#!/usr/bin/env python3
"""Portable framework entry point. No network, model API or hidden installation."""
import argparse
import copy
import shutil
from pathlib import Path
from policy import read, write, validate
from run_project import run
from iteration import apply
import workspace

ROOT = Path(__file__).resolve().parent.parent


def install(destination):
    dest = Path(destination).resolve()
    if dest.exists():
        raise ValueError("Destination exists; inspect/backup the old version before upgrading")
    if ROOT == dest or ROOT in dest.parents:
        raise ValueError("Installation cannot be inside the source skill")
    shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "test-results", ".DS_Store"))
    return dest


def feedback(policy, state, event, manifest, allow_demo=False, now=None):
    result = apply(policy, state, event, now=now, allow_demo=allow_demo)
    p = copy.deepcopy(manifest)
    if p.get("organization_policy_digest"):
        from policy import digest
        if p["organization_policy_digest"] != digest(policy):
            raise ValueError("Workspace belongs to a different policy version")
    for section in p["sections"]:
        for a in section.get("artifacts", []):
            if a.get("origin_stage") in result["stale_stages"]:
                a["stale"], a["review_status"] = True, "pending"
    history = next((s for s in p["sections"] if s["id"] == "history"), None)
    if history and result["action"] != "IGNORE":
        ids = {a["id"] for a in history["artifacts"]}
        artifact_id = "controller-" + event["id"]
        while artifact_id in ids:
            artifact_id += "-next"
        history["artifacts"].append({"id": artifact_id, "source_event_id": event["id"], "title": result["action"] + " · " + event["reason"],
            "version": 1, "origin_stage": "feedback_controller", "review_status": "pending",
            "blocks": [{"type": "text", "text": result["reason"] + "\nAffected: " + ", ".join(result["stale_stages"]) + "\nRework units: " + str(result["rework_units"])}]})
    if result["action"] != "IGNORE":
        p["version"] = p.get("version", 1) + 1
        p["project_status"] = "blocked" if result["action"] == "ESCALATE" else "provisional"
    workspace.validate_project(p)
    return result, p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    demo = sub.add_parser("demo")
    demo.add_argument("--out", required=True)
    install_p = sub.add_parser("install")
    install_p.add_argument("--destination", required=True, help="Full skill folder path; must not exist")
    check = sub.add_parser("check")
    check.add_argument("--policy", required=True)
    check.add_argument("--demo", action="store_true")
    f = sub.add_parser("feedback")
    for k in ("policy", "state", "event", "project", "out"):
        f.add_argument("--" + k, required=True)
    f.add_argument("--demo", action="store_true")
    assess_p = sub.add_parser("assess", help="v1.4 reasoning/presentation evals plus approved-policy gates")
    for key in ("policy", "design", "out"):
        assess_p.add_argument("--" + key, required=True)
    assess_p.add_argument("--phase", choices=["exploration", "decision", "delivery"], default="exploration")
    assess_p.add_argument("--demo", action="store_true")
    a = parser.parse_args()
    if a.command == "assess":
        from assess_design import assess
        result = assess(read(a.policy), read(a.design), a.phase, Path(a.design).parent, a.demo)
        write(a.out, result)
        print(result["status"])
        return 0 if result["may_continue"] else 2
    elif a.command == "demo":
        run(read(ROOT / "examples/v13/policy.demo.json"), read(ROOT / "examples/v13/travel.project.json"), a.out, True)
        print("Synthetic review and prototype generated at " + a.out)
    elif a.command == "install":
        print("Installed " + str(install(a.destination)))
    elif a.command == "check":
        validate(read(a.policy), approved=True, allow_demo=a.demo)
        print("Approved policy content verified")
    else:
        result, project = feedback(read(a.policy), read(a.state), read(a.event), read(a.project), a.demo)
        out = Path(a.out)
        # Read all inputs first. Write separate outputs; never mutate the approved policy.
        write(out / "iteration-state.json", result["state"])
        write(out / "controller-result.json", result)
        write(out / "project.json", project)
        import workbench
        source_dir=Path(a.project).parent
        for name in ("decisions.json", "project.input.json", "selection.json", "policy.snapshot.json", "run-status.json"):
            if (source_dir/name).exists() and (source_dir/name).resolve() != (out/name).resolve():
                shutil.copyfile(source_dir/name,out/name)
        workbench.build(out/"project.json",out/"review.html",out/"decisions.json" if (out/"decisions.json").exists() else None,out/"project.input.json" if (out/"project.input.json").exists() else None)
        print(result["action"] + ": " + result["reason"])


if __name__ == "__main__":
    raise SystemExit(main())
