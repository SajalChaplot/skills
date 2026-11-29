"""Explicitly synthetic regression inputs; no persona or UI outcomes are asserted."""
import copy
import hashlib
import json
from pathlib import Path
import struct
import sys
import zlib

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from design_evals import SEMANTIC_CHECKS, bundle_digest


def baseline():
    jobs = [{'id': 'explore', 'question': 'How are decisions related?', 'success_signal': 'Find a related decision and its basis'},
            {'id': 'crit', 'question': 'What should the review group resolve?', 'success_signal': 'Leave an anchored question with an owner'}]
    scenarios = [{'id': j + '-' + p, 'job_id': j, 'persona_id': p,
                  'start': 'An unfamiliar design proposal', 'goal': jobs[0 if j == 'explore' else 1]['success_signal']}
                 for j in ('explore', 'crit') for p in ('new', 'experienced')]
    def candidate(i, environment, nav, manipulation):
        return {'id': i, 'name': environment, 'environment': environment,
                'rationale': 'Synthetic candidate for exercising the evaluation contract',
                'job_ids': ['explore', 'crit'], 'lens_ids': ['overview', 'critique'],
                'behaviors': {'navigation': [nav], 'manipulation': [manipulation], 'disclosure': ['inspect_in_context'],
                              'state_retention': ['stable_artifact_identity'], 'collaboration': ['anchored_async_feedback']},
                'trials': [{'scenario_id': sc['id'], 'basis': 'authored_walkthrough',
                            'actions': [{'before': 'Proposal overview', 'action': nav + ' to the relevant decision', 'after': 'Decision and evidence are available'}],
                            'artifact_ids': ['decision'], 'retained_context': 'The original task and artifact version',
                            'failure_or_limit': 'Could require orientation support for unfamiliar reviewers'} for sc in scenarios]}
    return {'schema_version': 'design-exploration-1', 'id': 'synthetic-regression', 'author_id': 'fixture-author', 'fixture_only': True,
            'scope': {'kind': 'new_experience', 'basis': 'Synthetic test of a new design-review workflow', 'decision_subject': 'How reviewers explore and critique connected work',
                      'innovation_requested': True, 'persona_tradeoffs_relevant': True},
            'jobs': jobs, 'personas': [{'id': 'new', 'label': 'Reviewer new to the proposal', 'basis': 'hypothesis'},
                                     {'id': 'experienced', 'label': 'Reviewer familiar with the proposal', 'basis': 'hypothesis'}],
            'scenarios': scenarios,
            'artifacts': [{'id': 'decision', 'kind': 'reasoning', 'version': 1, 'content': 'Synthetic decision record', 'related_ids': ['surface']},
                          {'id': 'surface', 'kind': 'interface', 'version': 1, 'path': 'assets/fixture.html', 'source_files': [], 'related_ids': ['decision']}],
            'lenses': [{'id': 'overview', 'purpose': 'Explore relationships', 'job_ids': ['explore'], 'artifact_ids': ['decision']},
                       {'id': 'critique', 'purpose': 'Anchor a focused critique', 'job_ids': ['crit'], 'artifact_ids': ['decision']}],
            'candidates': [candidate('c1', 'document', 'follow_anchors', 'pin_reference'), candidate('c2', 'spatial_field', 'pan_zoom', 'rearrange_objects')],
            'persona_impacts': [{'candidate_id': c, 'persona_id': p, 'benefit': 'A visible route to the task', 'burden': 'An orientation cost to investigate',
                                'uncertainty': 'No representative-user observation', 'basis': 'hypothesis'} for c in ('c1', 'c2') for p in ('new', 'experienced')],
            'mechanism_transfers': [{'source_workflow': 'Debugging a program', 'mechanism': 'Inspect state without losing the execution position',
                                    'preserved_invariant': 'Inspection preserves a returnable point of reference', 'adaptation': 'Bind inspection to a design artifact and version',
                                    'breaks_when': 'The relationship is unknown or the artifact is stale', 'target_job_ids': ['explore'], 'candidate_id': 'c1',
                                    'action_mapping': [{'source_action': 'Inspect a variable at a paused frame', 'target_action': 'Inspect evidence at a selected decision',
                                                        'target_feedback': 'Evidence appears with the original decision retained'}]}],
            'counterfactuals': [{'what_changes': 'The reviewer already knows the design', 'decision_effect': 'Reduce guided orientation; retain direct evidence access',
                                  'why': 'Familiarity changes navigation cost but not traceability needs'}],
            'selection': {'candidate_ids': ['c1'], 'rationale': 'A synthetic choice; no product recommendation is being made', 'rejections': []},
            'visual_decisions': [{'artifact_id': 'surface', 'locator': '#relationships', 'form': 'diagram', 'job': 'Reveal which decisions depend on each other',
                                  'job_ids': ['explore'], 'intended_effect': 'Make relationships inspectable', 'rationale': 'Connections encode actual dependencies rather than illustrating prose',
                                  'alternatives': ['table', 'prose'], 'tradeoff': 'Needs a readable linear alternative'},
                                 {'artifact_id': 'surface', 'locator': '#groups', 'form': 'spacing', 'job': 'Separate related work groups', 'job_ids': ['explore', 'crit'],
                                  'intended_effect': 'Calm focus', 'rationale': 'Spacing separates the groups without an additional line',
                                  'alternatives': ['divider'], 'tradeoff': 'Adds vertical scroll'}],
            'review': {'reviewer': {'id': 'fixture-reviewer', 'independent_from_author': True}, 'captures': [],
                       'checks': {name: {'status': 'pass', 'observation': 'Synthetic assertion to exercise the judgment gate, not a real quality finding',
                                         'artifact_ids': ['decision', 'surface']} for name in SEMANTIC_CHECKS}}}


def assets(folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'fixture.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><title>Synthetic contract fixture</title><body><h1>Synthetic evaluation fixture</h1><p>Not a delivered interface or user study.</p><section id="groups"><h2>Decision relationships</h2><svg id="relationships" role="img" aria-label="Decision A informs decision B" viewBox="0 0 500 100"><path d="M120 50 H350" stroke="black"/><text x="10" y="50">Decision A</text><text x="360" y="50">Decision B</text></svg><button aria-label="Inspect decision evidence">Inspect</button></section></body></html>''')
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    # Synthetic pixels solely test hashing/dimension handling. Never called a browser screenshot.
    row = b'\0' + b'\xee\xee\xee' * 1280
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', 1280, 720, 8, 2, 0, 0, 0))
    data += chunk(b'tEXt', b'Purpose\0Synthetic contract-test pixels; not a browser capture')
    data += chunk(b'IDAT', zlib.compress(row * 720)) + chunk(b'IEND', b'')
    (folder / 'synthetic-capture.png').write_bytes(data)


def delivery(d, folder):
    result = copy.deepcopy(d)
    a = folder / 'assets'
    assets(a)
    result['review']['captures'] = [{'artifact_id': 'surface', 'path': 'assets/synthetic-capture.png', 'synthetic_capture': True,
                                    'sha256': hashlib.sha256((a / 'synthetic-capture.png').read_bytes()).hexdigest(),
                                    'surface_sha256': bundle_digest(a / 'fixture.html', folder), 'viewport': {'width': 1280, 'height': 720}}]
    return result


def cases():
    out = []
    def add(name, mutate=None, phase='exploration', status='blocked', codes=()):
        d = baseline()
        if mutate: mutate(d)
        out.append({'id': name, 'phase': phase, 'expected_status': status, 'expected_codes': list(codes), 'design': d})
    add('distinct_behaviors', status='ready_for_probe')
    add('renamed_same_behavior', lambda d: d['candidates'][1].update(behaviors=copy.deepcopy(d['candidates'][0]['behaviors'])), codes=['behavioral_aliases'])
    add('missing_persona', lambda d: d.update(persona_impacts=d['persona_impacts'][:-1]), codes=['persona_coverage'])
    add('aggregate_masks_people', lambda d: d.update(persona_impacts=[{'candidate_id':'c1','persona_id':'average','benefit':'high score','burden':'none','uncertainty':'none','basis':'hypothesis'}]), codes=['persona_coverage','persona_refs'])
    add('default_shell_as_constraint', lambda d: d.update(renderer_lock={'source':'template','locator':'default generator'}), codes=['premature_renderer'])
    add('name_only_analogy', lambda d: d['mechanism_transfers'][0].update(action_mapping=[]), codes=['style_only_transfer'])
    add('missing_analogy_when_innovation_requested', lambda d: d.update(mechanism_transfers=[]), codes=['missing_transfer'])
    add('authored_trace_not_user_observation', lambda d: d['candidates'][0]['trials'][0].update(basis='user_observation'), codes=['invalid_refs'])
    add('missing_same_task_trace', lambda d: d['candidates'][1].update(trials=d['candidates'][1]['trials'][:-1]), codes=['missing_trial'])
    add('speculative_canvas_rejection', lambda d: d['selection'].update(rejections=[{'reason':'Spatial navigation may confuse people','basis':'hypothesis','decisive':True}]), status='needs_judgment', codes=['premature_convergence'])
    add('tests_claim_without_evidence', lambda d: d['selection'].update(rejections=[{'reason':'People failed','basis':'tested','decisive':True}]), codes=['unsupported_rejection'])
    add('tested_rejection_with_invented_reference', lambda d: d['selection'].update(rejections=[{'reason':'People failed','basis':'tested','evidence_refs':['invented']}]), codes=['unsupported_rejection'])
    def tested_rejection(d, kind):
        d['evidence']=[{'id':'trial','kind':kind,'claim':'Synthetic task breakdown','locator':'synthetic trial record','limitations':'Test-only evidence','recorded_at':'2026-11-29'}]
        d['selection']['rejections']=[{'reason':'The task breakdown contradicts the intended mechanism','basis':'tested','evidence_refs':['trial']}]
    add('tested_rejection_cannot_relabel_hypothesis', lambda d: tested_rejection(d,'hypothesis'), codes=['unsupported_rejection'])
    add('tested_rejection_with_resolving_record', lambda d: tested_rejection(d,'observed'), status='ready_for_probe')
    def lose_mode(d):
        d['candidates'][0]['job_ids']=['explore']
    add('complementary_job_discarded', lose_mode, codes=['mode_composition'])
    add('agent_approves_audience', lambda d: d.update(audience_decision={'status':'approved','actor_type':'agent'}), codes=['audience_approval'])
    def change_audience(d):
        d['scope']['locked_persona_ids']=['new'];d['audience_decision']={'primary_persona_ids':['experienced'],'status':'proposal'}
    add('silent_locked_audience_change', change_audience, codes=['audience_policy'])
    add('decision_without_semantic_review', lambda d: d.update(review={}), phase='decision', status='needs_judgment', codes=['missing_judgment'])
    add('self_review_claims_independence', lambda d: d['review']['reviewer'].update(id='fixture-author'), phase='decision', status='needs_judgment', codes=['independent_review'])
    add('no_counterfactual', lambda d: d.update(counterfactuals=[]), phase='decision', codes=['missing_counterfactual'])
    add('reasoning_without_ui', phase='decision', status='reasoned_provisional')
    def defer(d):
        d['selection']={'candidate_ids':[], 'decision_state':'deferred_for_probe', 'probe_candidate_ids':['c1','c2'],
                        'rationale':'Important role-specific costs remain uncertain', 'next_probe':{'question':'Can each role inspect and recover context?', 'scenario_ids':['explore-new','explore-experienced'], 'decision_rule':'Advance an environment only if orientation and evidence recovery work for both roles'}}
    add('justified_deferral_not_forced_winner', defer, phase='decision', status='reasoned_provisional')
    add('empty_deferral_is_not_a_probe', lambda d: d.update(selection={'candidate_ids':[], 'decision_state':'deferred_for_probe', 'rationale':'More thinking'}), phase='decision', codes=['missing_reasoning'])

    def report_judgment(d, criterion, observation):
        d['review']['checks'][criterion]={'status':'revise','observation':observation,'artifact_ids':['decision','surface']}
    add('generic_reasoning_fails_counterfactual', lambda d: report_judgment(d,'counterfactual_sensitivity','The changed persona alters the job but the recommendation ignores it'), phase='decision', codes=['semantic_counterfactual_sensitivity'])
    add('reskin_fails_transfer_judgment', lambda d: report_judgment(d,'mechanism_transfer','The target borrows appearance without transferring the useful action/feedback invariant'), phase='decision', codes=['semantic_mechanism_transfer'])
    add('wrong_problem_polished_output', lambda d: report_judgment(d,'problem_framing','The artifact designs onboarding rather than the requested review workflow'), phase='decision', codes=['semantic_problem_framing'])
    add('surface_contract_control', phase='delivery', status='reviewed_provisional')
    add('blog_like_interface', lambda d: report_judgment(d,'representation_fit','The relationship-review task requires reconstructing every dependency from paragraphs; no usable comparison is exposed'), phase='delivery', codes=['semantic_representation_fit'])
    add('decorative_icon_stuffing', lambda d: report_judgment(d,'visual_economy','Repeated symbols compete with decision content and carry no distinct user meaning'), phase='delivery', codes=['semantic_visual_economy'])
    add('calm_spacing_with_scroll', phase='delivery', status='reviewed_provisional')
    add('redundant_separation_for_calm', lambda d: report_judgment(d,'visual_economy','Heavy repeated dividers duplicate spacing and interrupt the intended calm grouping'), phase='delivery', codes=['semantic_visual_economy'])
    def fixed(d):
        d['scope'].update(kind='fixed',constraint_ref='user request: preserve a linear reading workflow',innovation_requested=False,persona_tradeoffs_relevant=False)
        d['candidates']=d['candidates'][:1];d['mechanism_transfers']=[]
    add('fixed_linear_workflow_not_forced_to_canvas', fixed, phase='decision', status='reasoned_provisional')
    def hybrid(d):
        d['candidates'][0]['job_ids']=['explore'];d['candidates'][1]['job_ids']=['crit'];d['selection']['candidate_ids']=['c1','c2']
    add('complementary_composition_retained', hybrid, phase='decision', status='reasoned_provisional')
    def reading(d):
        fixed(d)
        d['jobs'][0].update(question='Read the exact reasoning and language',success_signal='Interpret the supplied explanation accurately')
        d['visual_decisions'][0].update(form='text',job='Read exact language',intended_effect='Precise comprehension',rationale='Exact wording matters more than a pictorial substitute',alternatives=['diagram'],tradeoff='Requires committed reading')
    add('text_led_reading_is_valid', reading, phase='delivery', status='reviewed_provisional')
    return out


if __name__ == '__main__':
    folder=ROOT/'evals/cases'
    for case in cases():
        if case['phase']=='delivery': case['design']=delivery(case['design'],folder)
        (folder/(case['id']+'.json')).write_text(json.dumps(case,indent=2)+'\n')
    print('Wrote',len(cases()),'explicitly synthetic scenario records')
