"""Check design exploration coverage and delivery evidence. Never predicts design quality."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import struct

AXES = ('navigation', 'manipulation', 'disclosure', 'state_retention', 'collaboration')
KINDS = {'observed', 'reported', 'documented', 'inference', 'hypothesis'}
SEMANTIC_CHECKS = ('problem_framing', 'behavioral_diversity', 'persona_tradeoffs', 'mode_composition',
                   'mechanism_transfer', 'counterfactual_sensitivity', 'information_hierarchy', 'representation_fit',
                   'visual_economy', 'context_continuity', 'accessible_interaction')


def meaningful(value):
    return isinstance(value, str) and bool(value.strip())


class Surface(HTMLParser):
    """Conservative markup inventory; not a layout, contrast or meaning evaluator."""
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.unlabeled_images = []
        self.buttons = []
        self.current_button = None
        self.source_refs = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'script' and a.get('src'):
            self.source_refs.append(a['src'])
        if tag == 'link' and a.get('rel') == 'stylesheet' and a.get('href'):
            self.source_refs.append(a['href'])
        if a.get('id'):
            self.ids.add(a['id'])
        if tag == 'img' and 'alt' not in a:
            self.unlabeled_images.append(a.get('id', a.get('src', 'image')))
        if tag == 'button':
            self.current_button = {'attrs': a, 'text': ''}
        if tag == 'img' and self.current_button:
            self.current_button['text'] += a.get('alt', '')

    def handle_data(self, text):
        if self.current_button:
            self.current_button['text'] += text

    def handle_endtag(self, tag):
        if tag == 'button' and self.current_button:
            self.buttons.append(self.current_button)
            self.current_button = None


def image_size(data):
    if data.startswith(b'\x89PNG\r\n\x1a\n') and len(data) >= 24:
        return struct.unpack('>II', data[16:24])
    if data.startswith(b'\xff\xd8'):
        i = 2
        while i + 4 < len(data):
            if data[i] != 255:
                i += 1
                continue
            marker = data[i + 1]
            i += 2
            if marker in (0xD8, 0xD9):
                continue
            length = int.from_bytes(data[i:i + 2], 'big')
            if marker in (0xC0, 0xC1, 0xC2, 0xC3) and i + 7 < len(data):
                h, w = struct.unpack('>HH', data[i + 3:i + 7])
                return w, h
            if length < 2:
                break
            i += length
    return None


def bundle_digest(surface, base_dir, dependencies=None):
    base = Path(base_dir).resolve()
    files = {Path(surface).resolve()}
    for name in dependencies or []:
        p = (base / name).resolve()
        if base not in p.parents or not p.is_file():
            raise ValueError('Invalid local dependency')
        files.add(p)
    h = hashlib.sha256()
    for p in sorted(files, key=lambda p: str(p.relative_to(base))):
        h.update(str(p.relative_to(base)).encode())
        h.update(b'\0')
        h.update(p.read_bytes())
        h.update(b'\0')
    return h.hexdigest()


def evaluate_design(design, phase='exploration', base_dir=None, allow_fixture=False):
    if phase not in ('exploration', 'decision', 'delivery'):
        raise ValueError('phase must be exploration, decision or delivery')
    base = Path(base_dir or '.').resolve()
    findings = []
    def finding(code, message, path='', severity='error'):
        findings.append({'code': code, 'severity': severity, 'path': path, 'message': message})
    def records(key):
        value = design.get(key, [])
        if not isinstance(value, list) or any(not isinstance(x, dict) for x in value):
            finding('invalid_records', 'Expected a list of objects', key)
            return []
        return value
    def index(key):
        result = {}
        for item in records(key):
            i = item.get('id')
            if not meaningful(i) or i in result:
                finding('invalid_id', 'IDs must be nonempty and unique', key)
            else:
                result[i] = item
        return result
    def refs(value, known, where, nonempty=True):
        if not isinstance(value, list) or any(not isinstance(x, str) for x in value):
            finding('invalid_refs', 'Expected an ID list', where)
            return set()
        ids = set(value)
        if (nonempty and not ids) or not ids.issubset(known):
            finding('unresolved_refs', 'Required references are empty or unresolved', where)
        return ids
    def need(obj, fields, where):
        for key in fields:
            if not meaningful(obj.get(key)):
                finding('missing_reasoning', 'Missing meaningful ' + key, where + '.' + key)
    def file_for(relative, where):
        if not meaningful(relative):
            finding('missing_file', 'A local evidence file is required', where)
            return None
        p = (base / relative).resolve()
        if base != p and base not in p.parents:
            finding('unsafe_path', 'Evidence must remain within the project folder', where)
            return None
        if not p.is_file():
            finding('missing_file', 'Evidence file does not exist', where)
            return None
        return p

    if not isinstance(design, dict):
        return {'status': 'blocked', 'phase': phase, 'findings': [{'code': 'invalid_design', 'severity': 'error', 'message': 'Expected an object'}]}
    if design.get('schema_version') != 'design-exploration-1':
        finding('schema', 'Use the documented design-exploration-1 contract', 'schema_version')
    if not meaningful(design.get('id')) or type(design.get('fixture_only')) is not bool:
        finding('record_identity', 'Declare a record ID and explicit boolean fixture boundary', 'id/fixture_only')
    if not meaningful(design.get('author_id')):
        finding('missing_author', 'Identify the author separately from a reviewer', 'author_id')
    fixture = design.get('fixture_only') is True
    if fixture and not allow_fixture:
        finding('fixture_boundary', 'Synthetic eval fixtures cannot qualify a real delivery', 'fixture_only')
    scope = design.get('scope', {})
    if not isinstance(scope, dict):
        scope = {}
    broad = scope.get('kind') == 'new_experience'
    if scope.get('kind') not in ('new_experience', 'refinement', 'fixed'):
        finding('scope', 'Declare new experience, refinement or fixed scope', 'scope.kind')
    need(scope, ['basis', 'decision_subject'], 'scope')
    for flag in ('innovation_requested', 'persona_tradeoffs_relevant'):
        if type(scope.get(flag)) is not bool:
            finding('scope', 'Explicitly establish applicability', 'scope.' + flag)
    if not broad and not meaningful(scope.get('constraint_ref')):
        finding('scope_boundary', 'Narrow scope needs the user or existing-system constraint locator', 'scope.constraint_ref')
    lock = design.get('renderer_lock')
    if lock and (not isinstance(lock, dict) or lock.get('source') != 'user' or not meaningful(lock.get('locator'))):
        finding('premature_renderer', 'A renderer default is not a user constraint', 'renderer_lock')

    evidence = index('evidence')
    for eid, e in evidence.items():
        need(e, ['claim', 'locator', 'limitations', 'recorded_at'], 'evidence.' + eid)
        if e.get('kind') not in KINDS | {'prototype_observation', 'user_observation'}:
            finding('evidence_kind', 'Evidence needs an explicit supported kind', 'evidence.' + eid)
    jobs, personas, scenarios = index('jobs'), index('personas'), index('scenarios')
    candidates, lenses, artifacts = index('candidates'), index('lenses'), index('artifacts')
    if not jobs or not personas or not scenarios or not candidates:
        finding('missing_design_space', 'Jobs, personas, scenarios and candidates are required')
    for k, obj in jobs.items():
        need(obj, ['question', 'success_signal'], 'jobs.' + k)
    for k, obj in personas.items():
        need(obj, ['label', 'basis'], 'personas.' + k)
    if scope.get('persona_tradeoffs_relevant') and len(personas) < 2:
        finding('persona_coverage', 'Contested persona trade-offs need separately represented people or explicit unknowns', 'personas')
    for k, obj in scenarios.items():
        need(obj, ['start', 'goal'], 'scenarios.' + k)
        if obj.get('job_id') not in jobs or obj.get('persona_id') not in personas:
            finding('scenario_refs', 'Scenario must resolve to a job and persona', 'scenarios.' + k)
    for k, obj in lenses.items():
        refs(obj.get('job_ids'), jobs, 'lenses.' + k + '.job_ids')
        refs(obj.get('artifact_ids'), artifacts, 'lenses.' + k + '.artifact_ids')
        need(obj, ['purpose'], 'lenses.' + k)
    for k, obj in artifacts.items():
        if type(obj.get('version')) is not int or obj['version'] < 1:
            finding('artifact_version', 'Artifacts need a positive version', 'artifacts.' + k)
        relations = obj.get('related_ids', [])
        if not isinstance(relations, list):
            finding('artifact_refs', 'Artifact relations must be an ID list', 'artifacts.' + k)
            relations = []
        for relation in relations:
            if relation not in artifacts:
                finding('artifact_refs', 'Artifact relation must resolve', 'artifacts.' + k)

    signatures, candidate_jobs = {}, {}
    for k, obj in candidates.items():
        need(obj, ['name', 'environment', 'rationale'], 'candidates.' + k)
        served = refs(obj.get('job_ids'), jobs, 'candidates.' + k + '.job_ids')
        candidate_jobs[k] = served
        refs(obj.get('lens_ids', []), lenses, 'candidates.' + k + '.lens_ids', False)
        behaviors = obj.get('behaviors', {})
        if not isinstance(behaviors, dict):
            behaviors = {}
        signature = []
        for axis in AXES:
            values = behaviors.get(axis)
            if not isinstance(values, list) or not values or any(not meaningful(x) for x in values):
                finding('behavior_description', 'Describe observable behavior, not only a model name', 'candidates.' + k + '.' + axis)
                values = []
            signature.append(tuple(sorted(x.strip().lower() for x in values)))
        signatures[k] = tuple(signature)
        trials = obj.get('trials', [])
        if not isinstance(trials, list):
            trials = []
        covered = set()
        for trial in trials:
            if not isinstance(trial, dict):
                finding('invalid_trial', 'A trial must be structured', 'candidates.' + k)
                continue
            sid = trial.get('scenario_id')
            if sid not in scenarios:
                finding('trial_refs', 'Trial must identify a known scenario', 'candidates.' + k)
            covered.add(sid)
            need(trial, ['retained_context', 'failure_or_limit'], 'candidates.' + k + '.trial')
            if trial.get('basis') not in ('authored_walkthrough', 'prototype_observation', 'user_observation'):
                finding('trial_truth', 'Identify whether a trial is authored or observed', 'candidates.' + k)
            if trial.get('basis') in ('prototype_observation', 'user_observation'):
                ids = refs(trial.get('evidence_ids'), evidence, 'candidates.' + k + '.trial.evidence_ids')
                if any(evidence[i].get('kind') != trial['basis'] for i in ids if i in evidence):
                    finding('trial_truth', 'Observation type must match its supporting record', 'candidates.' + k)
            actions = trial.get('actions', [])
            if not isinstance(actions, list) or not actions:
                finding('missing_trial', 'A behavior needs an action/state trace', 'candidates.' + k)
            else:
                for action in actions:
                    if not isinstance(action, dict):
                        finding('invalid_trial', 'An action needs before/action/after states', 'candidates.' + k)
                        continue
                    need(action, ['before', 'action', 'after'], 'candidates.' + k + '.actions')
            refs(trial.get('artifact_ids'), artifacts, 'candidates.' + k + '.trial.artifact_ids')
        required = {sid for sid, sc in scenarios.items() if sc.get('job_id') in served}
        if required - covered:
            finding('missing_trial', 'Trace the same applicable scenarios through each candidate', 'candidates.' + k)
    if broad and (len(candidates) < 2 or len(set(signatures.values())) < 2):
        finding('behavioral_aliases', 'Names, colors and content rearrangements do not establish behavioral diversity', 'candidates')

    impacts = records('persona_impacts')
    if scope.get('persona_tradeoffs_relevant'):
        for cid, served in candidate_jobs.items():
            relevant = {sc.get('persona_id') for sc in scenarios.values() if sc.get('job_id') in served}
            for pid in relevant:
                matches = [x for x in impacts if x.get('candidate_id') == cid and x.get('persona_id') == pid]
                if not matches:
                    finding('persona_coverage', 'Do not average away or omit a persona outcome', 'persona_impacts.' + cid + '.' + str(pid))
        for obj in impacts:
            if obj.get('candidate_id') not in candidates or obj.get('persona_id') not in personas:
                finding('persona_refs', 'Persona effects must resolve', 'persona_impacts')
            need(obj, ['benefit', 'burden', 'uncertainty'], 'persona_impacts')
            if obj.get('basis') not in KINDS:
                finding('persona_truth', 'Persona effects require an evidence class', 'persona_impacts')
    audience = design.get('audience_decision', {})
    if isinstance(audience, dict):
        locked = refs(scope.get('locked_persona_ids', []), personas, 'scope.locked_persona_ids', False)
        primary = refs(audience.get('primary_persona_ids', []), personas, 'audience_decision.primary_persona_ids', False)
        if locked and primary and primary != locked:
            finding('audience_policy', 'A design preference cannot silently replace a locked audience', 'audience_decision')
        if audience.get('status') == 'approved' and audience.get('actor_type') != 'human':
            finding('audience_approval', 'Agent recommendation is not human strategic approval', 'audience_decision')

    analogies = records('mechanism_transfers')
    if scope.get('innovation_requested') and not analogies:
        finding('missing_transfer', 'Abstract a relevant mechanism from another workflow; do not merely reskin it', 'mechanism_transfers')
    for obj in analogies:
        need(obj, ['source_workflow', 'mechanism', 'preserved_invariant', 'adaptation', 'breaks_when'], 'mechanism_transfers')
        refs(obj.get('target_job_ids'), jobs, 'mechanism_transfers.target_job_ids')
        if obj.get('candidate_id') not in candidates:
            finding('transfer_refs', 'Transfer must reach a concrete candidate', 'mechanism_transfers')
        mappings = obj.get('action_mapping', [])
        if not isinstance(mappings, list) or not mappings:
            finding('style_only_transfer', 'Map source action/feedback into target action/feedback', 'mechanism_transfers')
        else:
            for mapping in mappings:
                if not isinstance(mapping, dict):
                    finding('style_only_transfer', 'Action mapping must be structured', 'mechanism_transfers')
                    continue
                need(mapping, ['source_action', 'target_action', 'target_feedback'], 'mechanism_transfers.action_mapping')

    counterfactuals = records('counterfactuals')
    if phase in ('decision', 'delivery') and broad and not counterfactuals:
        finding('missing_counterfactual', 'Test a changed goal/persona/context and explain what changes or stays invariant', 'counterfactuals')
    for obj in counterfactuals:
        need(obj, ['what_changes', 'decision_effect', 'why'], 'counterfactuals')

    selection = design.get('selection', {})
    if not isinstance(selection, dict):
        finding('invalid_selection', 'Selection must be a structured record', 'selection')
        selection = {}
    deferred = isinstance(selection, dict) and selection.get('decision_state') == 'deferred_for_probe'
    chosen = refs(selection.get('candidate_ids', []), candidates, 'selection.candidate_ids', phase in ('decision', 'delivery') and not deferred) if isinstance(selection, dict) else set()
    if deferred:
        need(selection, ['rationale'], 'selection')
        probe_ids = refs(selection.get('probe_candidate_ids'), candidates, 'selection.probe_candidate_ids')
        probe = selection.get('next_probe', {})
        if not isinstance(probe, dict):
            probe = {}
        need(probe, ['question', 'decision_rule'], 'selection.next_probe')
        refs(probe.get('scenario_ids'), scenarios, 'selection.next_probe.scenario_ids')
        if chosen:
            finding('ambiguous_selection', 'Distinguish a deferred product choice from a chosen environment', 'selection')
        chosen_for_coverage = probe_ids
    else:
        chosen_for_coverage = chosen
    if chosen_for_coverage:
        need(selection, ['rationale'], 'selection')
        covered = set().union(*(candidate_jobs.get(k, set()) for k in chosen_for_coverage))
        critical = {k for k, j in jobs.items() if j.get('required', True)}
        if critical - covered:
            finding('mode_composition', 'The selected combination drops a required review job', 'selection')
    rejections = selection.get('rejections', []) if isinstance(selection, dict) else []
    if not isinstance(rejections, list):
        finding('invalid_rejection', 'Rejections must be records', 'selection.rejections')
        rejections = []
    for rejection in rejections:
        if not isinstance(rejection, dict):
            finding('invalid_rejection', 'Rejection must be a record', 'selection.rejections')
            continue
        need(rejection, ['reason'], 'selection.rejections')
        if rejection.get('basis') == 'tested':
            support = refs(rejection.get('evidence_refs'), evidence, 'selection.rejections.evidence_refs')
            if not support or any(i not in evidence or evidence[i].get('kind') in ('hypothesis', 'inference') for i in support):
                finding('unsupported_rejection', 'A tested rejection needs resolving non-hypothetical evidence references', 'selection.rejections')
        if rejection.get('decisive') is True and rejection.get('basis') in ('inference', 'hypothesis'):
            finding('premature_convergence', 'An untested concern calls for a discriminating probe, not a decisive rejection', 'selection.rejections', 'review')

    if phase == 'delivery':
        surfaces = {}
        for aid, obj in artifacts.items():
            if obj.get('kind') == 'interface':
                p = file_for(obj.get('path'), 'artifacts.' + aid + '.path')
                if p:
                    parser = Surface()
                    try:
                        parser.feed(p.read_text(encoding='utf-8'))
                        surfaces[aid] = parser
                    except (ValueError, UnicodeError):
                        finding('surface_read', 'Could not inspect the HTML surface', 'artifacts.' + aid)
                        continue
                    declared = obj.get('source_files', [])
                    if not isinstance(declared, list) or any(not meaningful(x) for x in declared):
                        finding('source_bundle', 'Declare local CSS/JS dependencies for freshness checking', 'artifacts.' + aid)
                        declared = []
                    declared_paths = set()
                    for name in declared:
                        dep = file_for(name, 'artifacts.' + aid + '.source_files')
                        if dep: declared_paths.add(dep)
                    for ref in parser.source_refs:
                        clean = ref.split('?')[0].split('#')[0]
                        if '://' in clean or clean.startswith('//'):
                            finding('external_source', 'Snapshot external implementation dependencies before declaring delivery checked', 'artifacts.' + aid, 'review')
                        elif (p.parent / clean).resolve() not in declared_paths:
                            finding('source_bundle', 'A stylesheet/script dependency is missing from source_files', 'artifacts.' + aid)
                    if parser.unlabeled_images:
                        finding('image_alternative', 'Image alternatives must be explicit, including decorative empty alt', 'artifacts.' + aid)
                    for b in parser.buttons:
                        a = b['attrs']
                        named_by_ref = bool(a.get('aria-labelledby')) and all(x in parser.ids for x in a['aria-labelledby'].split())
                        if not meaningful(b['text']) and not meaningful(a.get('aria-label')) and not named_by_ref:
                            finding('unnamed_control', 'An icon or visual control needs an accessible action name', 'artifacts.' + aid)
        if not surfaces:
            finding('missing_surface', 'Delivery needs an inspectable interface artifact', 'artifacts')
        visual = records('visual_decisions')
        if not visual:
            finding('missing_visual_judgment', 'Record the jobs of meaningful visual elements and families, including text/grouping/spacing', 'visual_decisions')
        for obj in visual:
            need(obj, ['form', 'job', 'intended_effect', 'rationale', 'tradeoff'], 'visual_decisions')
            refs(obj.get('job_ids'), jobs, 'visual_decisions.job_ids')
            alt = obj.get('alternatives')
            if not isinstance(alt, list) or not alt or any(not meaningful(x) for x in alt):
                finding('visual_alternatives', 'Compare plausible means for the same visual job', 'visual_decisions')
            aid, locator = obj.get('artifact_id'), obj.get('locator', '')
            if aid not in surfaces or not isinstance(locator, str) or not locator.startswith('#') or locator[1:] not in surfaces[aid].ids:
                finding('visual_locator', 'Visual judgment must point to a real interface element or family container ID', 'visual_decisions')
    if phase in ('decision', 'delivery'):
        review = design.get('review', {})
        if not isinstance(review, dict):
            review = {}
        reviewer = review.get('reviewer', {})
        if not isinstance(reviewer, dict) or not meaningful(reviewer.get('id')):
            finding('missing_reviewer', 'Rendered meaning and fit require a named judgment record', 'review', 'review')
        elif broad and (reviewer.get('independent_from_author') is not True or reviewer.get('id') == design.get('author_id')):
            finding('independent_review', 'For a materially new experience obtain independent review or retain an unresolved limitation', 'review', 'review')
        if phase == 'delivery':
            captures = review.get('captures', [])
            captured = set()
            if not isinstance(captures, list):
                captures = []
            for cap in captures:
                if not isinstance(cap, dict):
                    finding('capture', 'Capture must be structured', 'review')
                    continue
                if cap.get('synthetic_capture') and not (fixture and allow_fixture):
                    finding('fixture_capture', 'A synthetic capture cannot support a real delivery', 'review.captures')
                aid = cap.get('artifact_id')
                if aid not in surfaces:
                    finding('capture_refs', 'Capture must identify the surface reviewed', 'review')
                p = file_for(cap.get('path'), 'review.captures')
                if not p:
                    continue
                data = p.read_bytes()
                size = image_size(data)
                if hashlib.sha256(data).hexdigest() != cap.get('sha256'):
                    finding('capture_digest', 'Capture bytes no longer match reviewed evidence', 'review')
                viewport = cap.get('viewport', {})
                width = viewport.get('width') if isinstance(viewport, dict) else None
                dpr = cap.get('device_scale_factor', 1)
                if not size or type(width) is not int or type(dpr) not in (int, float) or not 1 <= dpr <= 3 or abs(size[0] / dpr - width) > 32:
                    finding('capture_dimensions', 'Evidence must be a real PNG/JPEG with dimensions consistent with its declared viewport', 'review')
                else:
                    captured.add(aid)
                surface = artifacts.get(aid, {})
                source = file_for(surface.get('path'), 'review.source')
                if source:
                    try:
                        fresh = bundle_digest(source, base, surface.get('source_files', [])) == cap.get('surface_sha256')
                    except (ValueError, TypeError, OSError):
                        fresh = False
                    if not fresh:
                        finding('stale_surface', 'Surface/dependencies changed after capture/review; recapture affected states', 'review')
            if set(surfaces) - captured:
                finding('missing_capture', 'Each delivered interface needs actual rendered evidence', 'review', 'review')
        checks = review.get('checks', {})
        if not isinstance(checks, dict):
            checks = {}
        applicable = set(SEMANTIC_CHECKS)
        if phase == 'decision':
            applicable -= {'information_hierarchy', 'representation_fit', 'visual_economy', 'context_continuity', 'accessible_interaction'}
        if not scope.get('persona_tradeoffs_relevant'):
            applicable.discard('persona_tradeoffs')
        if not scope.get('innovation_requested'):
            applicable.discard('mechanism_transfer')
        if not broad:
            applicable.discard('behavioral_diversity')
        for name in sorted(applicable):
            check = checks.get(name, {})
            if not isinstance(check, dict) or check.get('status') not in ('pass', 'revise', 'unknown') or not meaningful(check.get('observation')) or not check.get('artifact_ids'):
                finding('missing_judgment', 'Inspect and record ' + name + ' against actual artifacts', 'review.checks.' + name, 'review')
                continue
            refs(check['artifact_ids'], artifacts, 'review.checks.' + name)
            if check['status'] != 'pass':
                finding('semantic_' + name, check['observation'], 'review.checks.' + name,
                        'error' if check['status'] == 'revise' else 'review')
    errors = any(f['severity'] == 'error' for f in findings)
    pending = any(f['severity'] == 'review' for f in findings)
    status = 'blocked' if errors else 'needs_judgment' if pending else 'reviewed_provisional' if phase == 'delivery' else 'reasoned_provisional' if phase == 'decision' else 'ready_for_probe'
    revisit = set()
    for f in findings:
        code = f['code']
        if code in ('scope', 'scope_boundary', 'missing_design_space', 'semantic_problem_framing', 'persona_coverage', 'persona_refs', 'audience_policy'):
            revisit.update(('journeys', 'ia'))
        elif code in ('behavioral_aliases', 'premature_renderer', 'mode_composition', 'semantic_mode_composition', 'semantic_behavioral_diversity'):
            revisit.update(('ia', 'concepts'))
        elif 'transfer' in code or 'counterfactual' in code or code in ('missing_trial', 'unsupported_rejection', 'premature_convergence'):
            revisit.add('concepts')
        elif phase == 'delivery':
            revisit.add('prototype')
    return {'status': status, 'phase': phase, 'suggested_revisit': sorted(revisit), 'fixture_only': fixture, 'selection_state': 'deferred_for_probe' if deferred else 'selected' if chosen else 'unselected', 'findings': findings,
            'coverage': {'jobs': len(jobs), 'personas': len(personas), 'candidates': len(candidates), 'behavior_signatures': len(set(signatures.values())), 'lenses': len(lenses)},
            'limitations': ['Structured coverage and declared judgments are not proof of design quality or user comprehension.',
                            'No keyword, icon quota, text ratio or canvas preference determines visual fitness.',
                            'Reviewer identity/independence are declarations, not authenticated security claims.',
                            'Authored walkthroughs are not user tests; reviewed_provisional is not policy or release approval.']}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input', required=True)
    p.add_argument('--phase', choices=['exploration', 'decision', 'delivery'], default='exploration')
    p.add_argument('--out', required=True)
    p.add_argument('--allow-fixture', action='store_true')
    a = p.parse_args()
    path = Path(a.input)
    design = json.loads(path.read_text(), parse_constant=lambda x: (_ for _ in ()).throw(ValueError('Nonfinite JSON')))
    result = evaluate_design(design, a.phase, path.parent, a.allow_fixture)
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(result['status'])
    return 0 if result['status'] in ('ready_for_probe', 'reasoned_provisional', 'reviewed_provisional') else 2


if __name__ == '__main__':
    raise SystemExit(main())
