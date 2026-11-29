import copy
import csv
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from policy import read, validate, approve, statement, digest, import_document, activate
from decision_engine import evaluate
from run_project import explore, run
from prototype import render, validate_spec
from iteration import apply, initial, affected
from djf import feedback, install
from ingest_reviews import ingest


class V13(unittest.TestCase):
    def setUp(self):
        self.p = read(ROOT / "examples/v13/policy.demo.json")
        self.project = read(ROOT / "examples/v13/travel.project.json")
        self.case = copy.deepcopy(self.project["concepts"])
        self.case.update(id="concepts", context="concept")
        self.now = "2026-11-29T10:00:00+00:00"
        self.state = initial(self.now)
        self.event = read(ROOT / "examples/v13/reopen-journey.event.json")

    def seal(self):
        self.p = approve(self.p, "SYNTHETIC TEST FIXTURE", statement(self.p), True)

    def evaluate(self):
        return evaluate(self.p, self.case, True)

    def test_policy_tamper_invalidates_approval(self):
        self.p["parameters"][0]["weight"] = 30
        with self.assertRaises(ValueError): self.evaluate()

    def test_proposal_cannot_execute(self):
        self.p["approval"] = {"status": "draft"}
        with self.assertRaises(ValueError): self.evaluate()

    def test_demo_cannot_activate_real_project(self):
        with self.assertRaises(ValueError): evaluate(self.p, self.case)

    def test_forged_agent_receipt_rejected(self):
        self.p["approval"]["actor_type"] = "agent"
        with self.assertRaises(ValueError): self.evaluate()

    def test_exact_statement_required(self):
        with self.assertRaises(ValueError): approve(self.p, "Human", "Looks good")

    def test_conflicts_block_approval(self):
        self.p["unresolved_conflicts"] = ["Critical information visibility conflicts with density rule"]
        with self.assertRaises(ValueError): self.seal()

    def test_unsupported_numeric_inputs_rejected(self):
        for v in (True, float("nan"), float("inf"), -1, 101):
            p = copy.deepcopy(self.p); p["parameters"][0]["weight"] = v
            with self.assertRaises(ValueError): validate(p)

    def test_zero_weights_refused(self):
        for p in self.p["parameters"]: p["weight"] = 0
        with self.assertRaises(ValueError): self.seal()

    def test_import_preserves_original_without_claiming_extraction(self):
        r = import_document(ROOT / "examples/v13/organization.md")
        self.assertIn("No numerical weights", r["source"]["original_text"])
        self.assertEqual(r["extractions"], [])
        self.assertEqual(r["status"], "unreviewed_import")

    def test_unsupported_doc_import_is_explicit(self):
        with self.assertRaises(ValueError): import_document("policy.pdf")

    def test_many_to_many_trace_resolves(self):
        r = self.evaluate(); trace = r["ranked_options"][0]["principle_trace"]
        self.assertGreater(len(trace[0]["parameters"]), 1)
        eids = {x["id"] for x in r["evidence"]}
        self.assertTrue(all(set(t["fit"]["evidence_ids"]) <= eids for t in trace))
        self.assertEqual(r["policy"]["digest"], digest(self.p))
        self.assertEqual(r["selection_status"], "agent_selected")

    def test_hypotheses_cannot_inflate_confidence(self):
        for o in self.case["options"]: o["assessment"]["evidence_confidence"] = .99
        r = self.evaluate()
        self.assertLessEqual(r["ranked_options"][0]["assessment"]["evidence_confidence"], .3)
        self.assertEqual(r["gate"], "prototype_and_validate")

    def test_empty_evidence_caps_confidence_zero(self):
        self.case["evidence"] = []
        for o in self.case["options"]:
            for f in o["principle_fits"].values(): f["evidence_ids"] = []
        self.assertEqual(self.evaluate()["ranked_options"][0]["assessment"]["evidence_confidence"], 0)

    def test_constraints_cannot_be_outweighed(self):
        self.case["options"][0]["constraint_checks"]["keyboard"]["status"] = "fail"
        r = self.evaluate()
        self.assertNotEqual(r["preferred_option"], "c1")
        self.assertEqual(r["disqualified_options"][0]["id"], "c1")

    def test_unknown_constraints_are_ineligible(self):
        for o in self.case["options"]: o["constraint_checks"]["keyboard"]["status"] = "unknown"
        r = self.evaluate(); self.assertEqual(r["gate"], "blocked"); self.assertFalse(r["may_continue"])

    def test_missing_constraint_check_refused(self):
        del self.case["options"][0]["constraint_checks"]["keyboard"]
        with self.assertRaises(ValueError): self.evaluate()

    def test_high_risk_and_external_actions_escalate(self):
        for condition in ("risk", "action_requires_approval"):
            c = copy.deepcopy(self.case)
            for o in c["options"]: o["assessment"][condition] = .9 if condition == "risk" else True
            r = evaluate(self.p, c, True)
            self.assertEqual(r["gate"], "human_approval_required"); self.assertFalse(r["may_continue"])

    def test_unapproved_override_rejected(self):
        self.case["weight_overrides"] = {"control": 0}
        with self.assertRaises(ValueError): self.evaluate()

    def test_allowed_override_does_not_mutate_baseline(self):
        before = digest(self.p); self.case["weight_overrides"] = {"focus": 20}
        r = self.evaluate(); self.assertEqual(digest(self.p), before)
        self.assertEqual(r["weights_used"]["focus"], 20)

    def test_preferences_can_change_winner_and_flag_sensitivity(self):
        self.case["options"] = self.case["options"][:2]
        for o, scores in zip(self.case["options"], ([5, 0, 0], [0, 5, 5])):
            for f, score in zip(o["principle_fits"].values(), scores): f["score"] = score
        self.case["weight_overrides"] = {"focus": 100, "delight": 0}
        a = self.evaluate()["preferred_option"]
        self.case["weight_overrides"] = {"focus": 0, "delight": 100}
        b = self.evaluate()["preferred_option"]
        self.assertNotEqual(a, b)

    def test_dangling_evidence_rejected(self):
        self.case["options"][0]["principle_fits"]["inspect"]["evidence_ids"] = ["invented"]
        with self.assertRaises(ValueError): self.evaluate()

    def test_approval_driven_mode_stops_before_prototype(self):
        self.p["collaboration"] = "approval_driven"; self.seal()
        self.project["policy_ref"]["digest"] = digest(self.p)
        r, selected, spec = explore(self.p, self.project, True)
        self.assertEqual(set(r), {"journeys"}); self.assertIsNone(spec)

    def test_travel_acceptance_with_fixture_trip_data(self):
        with (ROOT / "examples/v13/past-trips.csv").open() as f: rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 3)
        with tempfile.TemporaryDirectory() as d:
            r, selected, spec = run(self.p, self.project, d, True)
            self.assertEqual(selected, {"journeys": "j1", "ia": "ia1", "concepts": "c1"})
            self.assertTrue((Path(d) / "prototype.html").is_file())
            manifest = read(Path(d) / "project.json")
            self.assertEqual(len(manifest["sections"]), 9)

    def test_locked_journey_acceptance(self):
        p = read(ROOT / "examples/v13/locked-policy.demo.json")
        project = read(ROOT / "examples/v13/locked.project.json")
        self.assertIsNotNone(explore(p, project, True)[2])
        project["journeys"]["options"][0]["steps"] = list(reversed(project["locked_steps"]))
        self.assertIsNone(explore(p, project, True)[2])

    def test_locked_org_flow_cannot_be_removed(self):
        p = read(ROOT / "examples/v13/locked-policy.demo.json")
        self.project["policy_ref"] = {"id":p["id"],"version":p["version"],"digest":digest(p)}
        with self.assertRaises(ValueError): explore(p, self.project, True)

    def test_uncertain_redesign_acceptance(self):
        project = read(ROOT / "examples/v13/redesign.project.json")
        r, selected, spec = explore(self.p, project, True)
        self.assertEqual(r["journeys"]["gate"], "prototype_and_validate")
        self.assertIsNotNone(spec)
        del project["baseline_journey"]
        with self.assertRaises(ValueError): explore(self.p, project, True)

    def test_concepts_must_differ(self):
        self.project["concepts"]["options"][1]["interaction_model"] = self.project["concepts"]["options"][0]["interaction_model"]
        with self.assertRaises(ValueError): explore(self.p, self.project, True)

    def test_fewer_concepts_need_reason(self):
        self.project["concepts"]["options"] = self.project["concepts"]["options"][:2]
        with self.assertRaises(ValueError): explore(self.p, self.project, True)
        self.project["concepts"]["fewer_reason"] = "Locked flow rules out other meaningful models"
        self.assertIsNotNone(explore(self.p, self.project, True)[2])

    def test_upstream_mismatch_refused(self):
        self.project["ia"]["options"][0]["upstream_id"] = "j3"
        with self.assertRaises(ValueError): explore(self.p, self.project, True)

    def test_prototype_graph_and_critical_state_coverage(self):
        s = self.project["concepts"]["options"][0]["prototype"]
        validate_spec(s)
        s["screens"][0]["actions"][0]["target"] = "missing"
        with self.assertRaises(ValueError): validate_spec(s)

    def test_prototype_payload_injection_escaped(self):
        s = self.project["concepts"]["options"][0]["prototype"]
        s["title"] = '</script><script>alert(1)</script>'
        self.assertNotIn(s["title"], render(s))

    def test_prototype_flaw_reopens_dependents_with_full_rework_cost(self):
        r = apply(self.p, self.state, self.event, self.now, True)
        self.assertEqual(r["action"], "REVISIT")
        self.assertEqual(r["rework_units"], 5)
        self.assertEqual(r["state"]["total_rework"], 5)
        self.assertEqual(affected("concepts"), ["concepts", "prototype", "validation"])

    def test_rework_budget_exhaustion_is_provisional(self):
        self.p["budgets"]["total_rework"] = 4; self.seal()
        r = apply(self.p, self.state, self.event, self.now, True)
        self.assertEqual(r["action"], "STOP"); self.assertTrue(r["state"]["terminal"])
        again = apply(self.p, r["state"], {**self.event,"id":"again"}, self.now, True)
        self.assertEqual(again["action"], "STOP")

    def test_high_risk_budget_exhaustion_escalates(self):
        self.p["budgets"]["total_rework"] = 4; self.seal(); self.event["risk"] = "high"
        self.assertEqual(apply(self.p,self.state,self.event,self.now,True)["action"],"ESCALATE")

    def test_stale_and_duplicate_feedback_do_not_rework(self):
        stale = {**self.event,"artifact_version":2}
        self.assertEqual(apply(self.p,self.state,stale,self.now,True)["action"],"IGNORE")
        r = apply(self.p,self.state,self.event,self.now,True)
        d = apply(self.p,r["state"],self.event,self.now,True)
        self.assertEqual(d["action"],"IGNORE"); self.assertEqual(d["state"]["total_rework"],5)

    def test_review_note_alone_does_not_count_as_research(self):
        del self.event["contradiction"]
        r=apply(self.p,self.state,self.event,self.now,True)
        self.assertEqual(r["action"],"VALIDATE"); self.assertEqual(r["rework_units"],0)

    def test_time_and_tool_limits(self):
        for field, value in (("time", "2026-11-29T12:00:00+00:00"), ("calls", 100)):
            event=copy.deepcopy(self.event)
            if field=="calls":event["tool_calls_since_last"]=value
            r=apply(self.p,self.state,event,value if field=="time" else self.now,True)
            self.assertEqual(r["action"],"STOP")

    def test_selective_staleness_updates_workspace(self):
        with tempfile.TemporaryDirectory() as d:
            run(self.p,self.project,d,True)
            event={**self.event,"stage":"concepts","decision_id":"concepts"}
            r,p=feedback(self.p,self.state,event,read(Path(d)/"project.json"),True,self.now)
            arts=[a for s in p["sections"] for a in s["artifacts"]]
            self.assertTrue(any(a.get("stale") for a in arts if a["origin_stage"]=="concepts"))
            self.assertFalse(any(a.get("stale") for a in arts if a["origin_stage"]=="journeys"))

    def test_controller_rejects_identity_and_type_evasion(self):
        for patch in ({'decision_id':'new-key'},{'artifact_version':True},{'human_override':'false'},{'contradiction':'false','human_override':True},{'risk':'made-up'},{'new_evidence':[None]}):
            with self.assertRaises(ValueError): apply(self.p,self.state,{**self.event,**patch},self.now,True)

    def test_stage_revision_budget_cannot_be_evaded(self):
        state=self.state
        for i in range(2):
            e={**self.event,'id':str(i),'artifact_version':i+1,'stage':'concepts','decision_id':'concepts'}
            result=apply(self.p,state,e,self.now,True);self.assertEqual(result['action'],'REVISIT');state=result['state']
        e={**self.event,'id':'third','artifact_version':3,'stage':'concepts','decision_id':'concepts'}
        self.assertEqual(apply(self.p,state,e,self.now,True)['action'],'STOP')

    def test_terminal_escalation_cannot_be_downgraded(self):
        self.p['budgets']['total_rework']=4;self.seal()
        high={**self.event,'risk':'high'}
        r=apply(self.p,self.state,high,self.now,True)
        self.assertEqual(r['action'],'ESCALATE')
        later=apply(self.p,r['state'],{**self.event,'id':'later'},self.now,True)
        self.assertEqual(later['action'],'ESCALATE')

    def test_history_event_ids_cannot_collide_with_artifacts(self):
        with tempfile.TemporaryDirectory() as d:
            run(self.p,self.project,d,True)
            r,p=feedback(self.p,self.state,{**self.event,'id':'initial-run'},read(Path(d)/'project.json'),True,self.now)
            history=next(s for s in p['sections'] if s['id']=='history')
            self.assertEqual(len({a['id'] for a in history['artifacts']}),len(history['artifacts']))

    def test_malformed_review_imports_fail_clearly(self):
        project={'project_id':'p','sections':[{'id':'s','artifacts':[{'id':'a','title':'Artifact','version':1}]}]}
        for reviews in ([],{'s::a':None},{'s::a':{'artifact_version':True}},{'s::a':{'artifact_version':1,'note':12}},{'s::a':{'artifact_version':1,'status':'execute'}}):
            with self.assertRaises(ValueError):ingest(project,{'project_id':'p','reviews':reviews})

    def test_initial_generation_refuses_history_reset(self):
        with tempfile.TemporaryDirectory() as d:
            run(self.p,self.project,d,True)
            with self.assertRaises(ValueError): run(self.p,self.project,d,True)

    def test_policy_activation_versions_are_immutable(self):
        with tempfile.TemporaryDirectory() as d:
            activate(self.p,d,True)
            self.p['parameters'][0]['weight']=30;self.seal()
            with self.assertRaises(ValueError): activate(self.p,d,True)
            self.p['version']='1.0.1';self.seal()
            self.assertTrue(activate(self.p,d,True).exists())

    def test_portable_install_is_complete_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            dest=Path(d)/"design-judgment";install(dest)
            self.assertTrue((dest/"SKILL.md").exists())
            self.assertTrue((dest/"scripts/policy.py").exists())
            with self.assertRaises(ValueError):install(dest)


if __name__ == "__main__": unittest.main()
