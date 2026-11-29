import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(ROOT/'scripts'),str(ROOT/'evals')]
from design_evals import evaluate_design,bundle_digest
from scenario_factory import baseline,delivery,cases
from run_evals import run as run_evals
from assess_design import assess
from policy import read

spec=importlib.util.spec_from_file_location('demo14',ROOT/'examples/v14/regenerate_demo.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)


class ThinkingEvals(unittest.TestCase):
    def setUp(self):
        self.d=baseline()
    def codes(self,r):return {x['code'] for x in r['findings']}
    def ev(self,d=None,phase='exploration',base=None,fixture=True):
        return evaluate_design(d or self.d,phase,base,fixture)
    def test_all_shipped_scenario_expectations(self):
        report=run_evals(ROOT/'evals/cases')
        self.assertGreaterEqual(report['case_count'],29)
        self.assertEqual(report['expectations_met'],report['case_count'])
    def test_real_execution_cannot_use_fixture_record(self):
        self.assertIn('fixture_boundary',self.codes(self.ev(fixture=False)))
    def test_names_and_colors_do_not_establish_diversity(self):
        self.d['candidates'][1]['behaviors']=copy.deepcopy(self.d['candidates'][0]['behaviors'])
        self.d['candidates'][1]['name']='Wildly new bright spatial future'
        self.assertIn('behavioral_aliases',self.codes(self.ev()))
    def test_choice_of_canvas_is_neither_required_nor_penalized(self):
        self.d['selection']['candidate_ids']=['c2']
        self.assertEqual(self.ev()['status'],'ready_for_probe')
        self.d['selection']['candidate_ids']=['c1']
        self.assertEqual(self.ev()['status'],'ready_for_probe')
    def test_thinking_can_be_reviewed_without_building_a_surface(self):
        for a in self.d['artifacts']:a['kind']='reasoning'
        self.assertEqual(self.ev(phase='decision')['status'],'reasoned_provisional')
    def test_framing_failure_reopens_upstream_decisions(self):
        self.d['review']['checks']['problem_framing'].update(status='revise',observation='The candidate solves a different actor job')
        r=self.ev(phase='decision')
        self.assertEqual(r['status'],'blocked')
        self.assertIn('journeys',r['suggested_revisit']);self.assertIn('ia',r['suggested_revisit'])
        self.assertNotEqual(r['suggested_revisit'],['prototype'])
    def test_unknown_judgment_stays_pending(self):
        self.d['review']['checks']['mechanism_transfer']['status']='unknown'
        self.assertEqual(self.ev(phase='decision')['status'],'needs_judgment')
    def test_unobserved_trial_cannot_be_promoted_by_renaming_basis(self):
        self.d['candidates'][0]['trials'][0]['basis']='user_observation'
        self.assertEqual(self.ev()['status'],'blocked')
    def test_unknown_artifact_and_scenario_fail(self):
        self.d['candidates'][0]['trials'][0].update(scenario_id='missing',artifact_ids=['other'])
        c=self.codes(self.ev());self.assertIn('trial_refs',c);self.assertIn('unresolved_refs',c)
    def test_justified_deferral_is_a_valid_thinking_outcome(self):
        self.d['selection']={'candidate_ids':[], 'decision_state':'deferred_for_probe', 'probe_candidate_ids':['c1','c2'],
                             'rationale':'Critical orientation trade-off is unresolved', 'next_probe':{'question':'Can each role retain context?', 'scenario_ids':['explore-new','explore-experienced'], 'decision_rule':'Prefer the simpler approach only if both roles can recover the evidence context'}}
        result=self.ev(phase='decision')
        self.assertEqual(result['status'],'reasoned_provisional');self.assertEqual(result['selection_state'],'deferred_for_probe')
    def test_deferral_does_not_excuse_an_empty_probe_plan(self):
        self.d['selection']={'candidate_ids':[],'decision_state':'deferred_for_probe','rationale':'We need more thinking'}
        self.assertEqual(self.ev(phase='decision')['status'],'blocked')
    def test_input_is_not_mutated(self):
        before=copy.deepcopy(self.d);self.ev(phase='decision');self.assertEqual(self.d,before)
    def test_tested_rejection_cannot_reference_invented_evidence(self):
        self.d['selection']['rejections']=[{'reason':'Reported failure','basis':'tested','evidence_refs':['invented']}]
        self.assertIn('unsupported_rejection',self.codes(self.ev()))
    def test_tested_rejection_cannot_promote_a_hypothesis(self):
        self.d['evidence']=[{'id':'idea','kind':'hypothesis','claim':'A possible problem','locator':'author note','limitations':'Untested','recorded_at':'2026-11-29'}]
        self.d['selection']['rejections']=[{'reason':'Reported failure','basis':'tested','evidence_refs':['idea']}]
        self.assertIn('unsupported_rejection',self.codes(self.ev()))
    def test_tested_rejection_can_resolve_to_a_scoped_observation(self):
        self.d['evidence']=[{'id':'trial','kind':'observed','claim':'Synthetic task breakdown','locator':'synthetic trial record','limitations':'Test-only evidence','recorded_at':'2026-11-29'}]
        self.d['selection']['rejections']=[{'reason':'The breakdown contradicts the intended mechanism','basis':'tested','evidence_refs':['trial']}]
        self.assertEqual(self.ev()['status'],'ready_for_probe')
    def test_malformed_selection_does_not_skip_the_decision_gate(self):
        self.d['selection']='skip'
        self.assertEqual(self.ev(phase='decision')['status'],'blocked')
    def test_fixture_boundary_must_be_explicit(self):
        del self.d['fixture_only']
        self.assertIn('record_identity',self.codes(self.ev()))
    def test_fixed_scope_preserves_user_format(self):
        self.d['scope'].update(kind='fixed',constraint_ref='user: keep a linear page',innovation_requested=False,persona_tradeoffs_relevant=False)
        self.d['candidates']=self.d['candidates'][:1];self.d['mechanism_transfers']=[]
        self.assertEqual(self.ev(phase='decision')['status'],'reasoned_provisional')
    def test_refinement_without_a_real_scope_basis_does_not_skip_exploration(self):
        self.d['scope'].update(kind='refinement');self.d['candidates']=self.d['candidates'][:1]
        self.assertIn('scope_boundary',self.codes(self.ev()))


class PresentationAsProbe(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.base=Path(self.tmp.name);self.d=delivery(baseline(),self.base)
    def ev(self):return evaluate_design(self.d,'delivery',self.base,True)
    def codes(self):return {x['code'] for x in self.ev()['findings']}
    def refresh_source(self):
        a=self.d['artifacts'][1]
        self.d['review']['captures'][0]['surface_sha256']=bundle_digest(self.base/a['path'],self.base,a['source_files'])
    def test_synthetic_capture_only_tests_contract(self):
        self.assertEqual(self.ev()['status'],'reviewed_provisional')
        self.assertTrue(self.ev()['fixture_only'])
    def test_visual_record_without_a_real_element_fails(self):
        self.d['visual_decisions'][0]['locator']='#imagined-graph'
        self.assertIn('visual_locator',self.codes())
    def test_meaningless_icons_do_not_rescue_poor_thinking(self):
        self.d['review']['checks']['representation_fit'].update(status='revise',observation='The symbols carry no meaning for the required task')
        self.assertEqual(self.ev()['status'],'blocked')
    def test_both_missing_capture_and_missing_semantic_assessment_remain_visible(self):
        self.d['review']['captures']=[];self.d['review']['checks']={}
        c=self.codes();self.assertIn('missing_capture',c);self.assertIn('missing_judgment',c)
    def test_unlabeled_icon_control_is_detected_from_actual_markup(self):
        p=self.base/'assets/fixture.html';s=p.read_text().replace('<button aria-label="Inspect decision evidence">Inspect</button>','<button><svg aria-hidden="true"></svg></button>')
        p.write_text(s);self.refresh_source()
        self.assertIn('unnamed_control',self.codes())
    def test_labeled_icon_control_can_pass_markup_check(self):
        p=self.base/'assets/fixture.html';s=p.read_text().replace('>Inspect</button>','><svg aria-hidden="true"></svg></button>')
        p.write_text(s);self.refresh_source()
        self.assertNotIn('unnamed_control',self.codes())
    def test_capture_bytes_are_checked(self):
        p=self.base/'assets/synthetic-capture.png';p.write_bytes(p.read_bytes()+b'changed')
        self.assertIn('capture_digest',self.codes())
    def test_changed_html_invalidates_capture(self):
        p=self.base/'assets/fixture.html';p.write_text(p.read_text().replace('Decision A','Other decision'))
        self.assertIn('stale_surface',self.codes())
    def test_stylesheet_must_be_in_freshness_bundle(self):
        p=self.base/'assets/fixture.html';p.write_text(p.read_text().replace('<body>','<link rel="stylesheet" href="fixture.css"><body>'))
        css=self.base/'assets/fixture.css';css.write_text('body{color:#111}')
        self.assertIn('source_bundle',self.codes())
        self.d['artifacts'][1]['source_files']=['assets/fixture.css'];self.refresh_source()
        self.assertEqual(self.ev()['status'],'reviewed_provisional')
        css.write_text('body{color:#eee}')
        self.assertIn('stale_surface',self.codes())
    def test_capture_dimensions_cannot_be_declared_arbitrarily(self):
        self.d['review']['captures'][0]['viewport']['width']=390
        self.assertIn('capture_dimensions',self.codes())
    def test_paths_cannot_escape_project_evidence_folder(self):
        self.d['artifacts'][1]['path']='../../outside.html'
        self.assertIn('unsafe_path',self.codes())
    def test_long_text_is_not_an_automatic_failure(self):
        p=self.base/'assets/fixture.html';p.write_text(p.read_text().replace('</body>','<p>'+('Exact explanation. '*3000)+'</p></body>'))
        self.refresh_source()
        self.assertEqual(self.ev()['status'],'reviewed_provisional')
        # This proves absence of a word-count penalty, not readability of these fixture pixels.
    def test_spacing_can_be_preferred_despite_more_scroll(self):
        self.assertEqual(self.d['visual_decisions'][1]['form'],'spacing')
        self.assertEqual(self.ev()['status'],'reviewed_provisional')
    def test_missing_visual_job_is_not_excused_by_a_diagram(self):
        self.d['visual_decisions'][0]['job']=''
        self.assertIn('missing_reasoning',self.codes())


class ApprovedPolicyIntegration(unittest.TestCase):
    def setUp(self):
        self.p=read(ROOT/'examples/v13/policy.demo.json');self.d=module.demo()
    def test_default_assessment_combines_policy_with_coverage(self):
        r=assess(self.p,self.d,allow_demo=True)
        self.assertTrue(r['may_continue']);self.assertIn('environment',r['decisions'])
        self.assertEqual(r['quality']['status'],'ready_for_probe')
    def test_quality_failure_prevents_policy_ranking(self):
        self.d['candidates'][1]['behaviors']=copy.deepcopy(self.d['candidates'][0]['behaviors'])
        r=assess(self.p,self.d,allow_demo=True)
        self.assertEqual(r['status'],'blocked');self.assertFalse(r['decisions'])
    def test_unapproved_policy_and_fixture_mixing_still_rejected(self):
        with self.assertRaises(ValueError):assess(self.p,self.d)
        self.p['approval']['status']='draft'
        with self.assertRaises(ValueError):assess(self.p,self.d,allow_demo=True)
    def test_wrong_policy_digest_still_rejected(self):
        self.d['policy_ref']['digest']='tampered'
        with self.assertRaises(ValueError):assess(self.p,self.d,allow_demo=True)
    def test_reasoning_review_is_separate_from_policy_fit(self):
        r=assess(self.p,self.d,phase='decision',allow_demo=True)
        self.assertEqual(r['status'],'needs_judgment');self.assertFalse(r['may_continue'])

    def prepare_review(self):
        self.d['review']=baseline()['review']
    def test_reasoned_lower_rank_choice_rechecks_its_own_policy_gate(self):
        self.prepare_review();self.d['selection']['candidate_ids']=['c2']
        self.d['selection']['ranking_overrides']=[{'decision_id':'environment','chosen_id':'c2','rationale':'The separate persona cost makes the current fit assumptions too optimistic','reconsider_when':'A same-task comparison contradicts this concern'}]
        self.d['decision_cases'][0]['options'][0]['assessment']['risk']=.9
        r=assess(self.p,self.d,phase='decision',allow_demo=True)
        self.assertTrue(r['may_continue']);self.assertEqual(r['status'],'reasoned_provisional')
        self.assertTrue(r['selected_policy_checks'][0]['assessment']['may_continue'])
    def test_a_composition_cannot_hide_an_unsafe_member(self):
        self.prepare_review();self.d['selection']['candidate_ids']=['c1','c2']
        self.d['decision_cases'][0]['options'][1]['assessment']['risk']=.9
        r=assess(self.p,self.d,phase='decision',allow_demo=True)
        self.assertFalse(r['may_continue']);self.assertEqual(r['status'],'policy_gate_requires_review')
    def test_an_exploration_probe_cannot_hide_an_unsafe_member(self):
        self.d['selection']={'candidate_ids':[],'decision_state':'deferred_for_probe','probe_candidate_ids':['c1','c2'],
                             'rationale':'Compare both mechanisms','next_probe':{'question':'Can each retain context?', 'scenario_ids':['explore-new'], 'decision_rule':'Retain only mechanisms that satisfy both persona needs'}}
        self.d['decision_cases'][0]['options'][1]['assessment']['risk']=.9
        r=assess(self.p,self.d,phase='exploration',allow_demo=True)
        self.assertFalse(r['may_continue']);self.assertEqual(r['status'],'policy_gate_requires_review')
    def test_a_selected_member_needs_its_own_policy_assessment(self):
        self.prepare_review();self.d['selection']['candidate_ids']=['c1','c2']
        self.d['decision_cases'][0]['options']=self.d['decision_cases'][0]['options'][:1]
        r=assess(self.p,self.d,phase='decision',allow_demo=True)
        self.assertEqual(r['status'],'unassessed_selected_candidate')
    def test_environment_options_must_match_the_explored_candidates(self):
        self.d['decision_cases'][0]['options'][0]['id']='unexplored'
        with self.assertRaises(ValueError):assess(self.p,self.d,allow_demo=True)
    def test_locked_journey_cannot_be_lost_in_the_new_adapter(self):
        from policy import approve,statement,digest
        self.p['locked_journey']=['inspect','confirm']
        self.p=approve(self.p,'SYNTHETIC FIXTURE',statement(self.p),True)
        self.d['policy_ref']['digest']=digest(self.p)
        with self.assertRaises(ValueError):assess(self.p,self.d,allow_demo=True)
        self.d['scope']['locked_journey']=['inspect','confirm']
        for c in self.d['candidates']:c['journey_steps']=['inspect','confirm']
        self.assertTrue(assess(self.p,self.d,allow_demo=True)['may_continue'])
        self.d['candidates'][1]['journey_steps']=['confirm','inspect']
        with self.assertRaises(ValueError):assess(self.p,self.d,allow_demo=True)


if __name__=='__main__':unittest.main()
