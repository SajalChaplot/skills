"""Default v1.4 assessment path: reasoning evals plus unchanged approved-policy gates."""
import argparse
from pathlib import Path
from design_evals import evaluate_design
from policy import read, write, validate, digest
from decision_engine import evaluate


def assess(policy, design, phase='exploration', base_dir=None, allow_demo=False):
    validate(policy, approved=True, allow_demo=allow_demo)
    if not isinstance(design, dict):
        raise ValueError('Design record must be an object')
    expected = {'id': policy['id'], 'version': policy['version'], 'digest': digest(policy)}
    if design.get('policy_ref') != expected:
        raise ValueError('Design policy_ref must match the exact approved policy content')
    if bool(design.get('fixture_only')) != bool(policy.get('approval', {}).get('fixture_only')):
        raise ValueError('Synthetic and real policy/design records cannot be mixed')
    locked = policy.get('locked_journey', [])
    if locked:
        if design.get('scope', {}).get('locked_journey') != locked:
            raise ValueError('Design must preserve the approved locked journey')
        for candidate in design.get('candidates', []):
            steps = candidate.get('journey_steps', [])
            positions = [steps.index(step) if step in steps else -1 for step in locked]
            if -1 in positions or positions != sorted(set(positions)):
                raise ValueError('A candidate omits or reorders the approved locked journey')
    quality = evaluate_design(design, phase, base_dir, allow_demo)
    result = {'quality': quality, 'policy': expected, 'decisions': {}, 'selected_policy_checks': [], 'may_continue': False,
              'authorization': 'No policy amendment, publication or release authority is granted.'}
    if quality['status'] in ('blocked', 'needs_judgment'):
        result['status'] = quality['status']
        return result
    cases = design.get('decision_cases', [])
    if not isinstance(cases, list) or not cases:
        raise ValueError('Supply actual decision cases for the approved policy; no default scores are invented')
    ids, effective, assessed_selected = set(), {}, set()
    selection = design.get('selection', {})
    deferred = selection.get('decision_state') == 'deferred_for_probe'
    chosen = set(selection.get('probe_candidate_ids', []) if deferred else selection.get('candidate_ids', []))
    candidate_ids = {c['id'] for c in design.get('candidates', [])}
    conflicts = []
    for case in cases:
        if not isinstance(case, dict) or not case.get('id') or case['id'] in ids:
            raise ValueError('Decision case IDs must be unique')
        ids.add(case['id'])
        if not case.get('decision_question'):
            raise ValueError('Each comparison needs an explicit decision question')
        if case.get('compares') == 'environment' and not {o['id'] for o in case.get('options', [])}.issubset(candidate_ids):
            raise ValueError('Environment decision options must resolve to explored candidates')
        case_for_eval = dict(case, required_steps=locked if case.get('context') == 'journey' else case.get('required_steps', []))
        assessment = evaluate(policy, case_for_eval, allow_demo)
        result['decisions'][case['id']] = assessment
        effective[case['id']] = assessment['may_continue']
        if case.get('compares') != 'environment':
            continue
        selected_options = [o for o in case['options'] if o['id'] in chosen]
        if selected_options:
            effective[case['id']] = True
        for option in selected_options:
            checked = evaluate(policy, dict(case_for_eval, options=[option]), allow_demo)
            result['selected_policy_checks'].append({'decision_id': case['id'], 'candidate_id': option['id'], 'assessment': checked})
            assessed_selected.add(option['id'])
            effective[case['id']] = effective[case['id']] and checked['may_continue']
        preferred = assessment['preferred_option']
        if phase in ('decision', 'delivery') and preferred and preferred not in chosen and not deferred:
            overrides = design.get('selection', {}).get('ranking_overrides', [])
            override = next((o for o in overrides if o.get('decision_id') == case['id'] and o.get('chosen_id') in chosen and o.get('chosen_id') in {x['id'] for x in selected_options} and o.get('rationale') and o.get('reconsider_when')), None)
            if not override:
                conflicts.append(case['id'])
            else:
                result.setdefault('ranking_overrides', []).append(override)
    missing_selected = chosen - assessed_selected
    result['may_continue'] = all(effective.values()) and not conflicts and not missing_selected
    result['status'] = quality['status'] if result['may_continue'] else 'selection_requires_explanation' if conflicts else 'unassessed_selected_candidate' if missing_selected else 'policy_gate_requires_review'
    result['selection_conflicts'], result['unassessed_selected'] = conflicts, sorted(missing_selected)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('policy', 'design', 'out'):
        p.add_argument('--' + key, required=True)
    p.add_argument('--phase', choices=['exploration', 'decision', 'delivery'], default='exploration')
    p.add_argument('--demo', action='store_true')
    a = p.parse_args()
    design_path = Path(a.design)
    result = assess(read(a.policy), read(design_path), a.phase, design_path.parent, a.demo)
    write(a.out, result)
    print(result['status'])
    return 0 if result['may_continue'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
