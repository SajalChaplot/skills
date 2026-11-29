#!/usr/bin/env python3
"""Build a connected, visual-first review workbench without discarding source records."""
import argparse
import json
from pathlib import Path
import workspace
from policy import read, write
ROOT=Path(__file__).resolve().parent.parent


def visual_for(artifact,name):
    for b in artifact.get('blocks',[]):
        if b['type']=='wireframes':
            for s in b.get('screens',[]):
                if s.get('name')==name:return {'type':'wireframe','data':s}
        if b['type']=='ia':
            for v in b.get('variants',[]):
                if v.get('title')==name:return {'type':'ia','data':v}
        if b['type']=='steps' and b.get('title')==name:return {'type':'steps','data':b}
    return None


def model(project,decisions=None,inputs=None):
    workspace.validate_project(project)
    decisions=decisions or {};inputs=inputs or {}
    source=workspace.image_data(project,Path('.')) if any('local_path' in b for s in project['sections'] for a in s.get('artifacts',[]) for b in a.get('blocks',[])) else project
    items=[]
    for section in source['sections']:
        if section['id']=='trace':continue  # All trace records remain in source; linked at their decision.
        artifacts=section.get('artifacts',[])
        result=decisions.get(section['id'])
        if result and artifacts:
            a=artifacts[0];choices=[]
            raw={o['id']:o for o in inputs.get(section['id'],{}).get('options',[])}
            for o in result.get('all_option_traces',[]):
                authored=raw.get(o['id'],{});summary=authored.get('review_summary',{})
                choices.append({**o,'visual':visual_for(a,o['name']),'review_summary':summary})
            items.append({'id':section['id'],'section_id':section['id'],'artifact_id':a['id'],'title':section['title'],
                'version':a.get('version',1),'stale':a.get('stale',False),'decision_id':a.get('decision_id',section['id']),
                'selected':result.get('preferred_option'),'options':choices,'evidence':result.get('evidence',[]),
                'gate':result.get('gate'),'status':result.get('selection_status'),'kind':'decision','artifacts':artifacts,
                'disqualified':result.get('disqualified_options',[]),'sensitive':result.get('preference_sensitive',False)})
        else:
            for a in artifacts:
                items.append({'id':section['id']+'--'+a['id'],'section_id':section['id'],'artifact_id':a['id'],
                    'title':a['title'],'version':a.get('version',1),'stale':a.get('stale',False),'kind':'artifact',
                    'summary':a.get('summary',''),'artifacts':[a]})
    # Review outcome first. Navigation is an outline of one continuous document, never disconnected tabs.
    priority={'concepts':0,'journeys':1,'ia':2,'prototype':3,'validation':4,'brief':5,'history':6,'policy':7}
    items.sort(key=lambda i:priority.get(i['section_id'],5))
    return {'schema_version':'1.3.1-review','project_id':source['project_id'],'title':source['title'],
        'version':source.get('version',1),'items':items,'source':source,
        'policy':next((b['policy'] for s in source['sections'] for a in s.get('artifacts',[]) for b in a.get('blocks',[]) if b['type']=='org_policy'),None),
        'limitations':'Design summaries and fit ratings are inspectable judgments, not validated user outcomes. Review feedback does not approve organization policy or production release.'}


def build(project_path,out,decisions_path=None,inputs_path=None):
    pp=Path(project_path);project=read(pp)
    project=workspace.image_data(project,pp.parent)
    m=model(project,read(decisions_path) if decisions_path else {},read(inputs_path) if inputs_path else {})
    target=Path(out);target.parent.mkdir(parents=True,exist_ok=True)
    payload=json.dumps(m,ensure_ascii=False,allow_nan=False).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
    template=(ROOT/'web/review-workbench-template.html').read_text()
    if template.count('__REVIEW_DATA__')!=1:raise ValueError('Expected exactly one review data marker')
    target.write_text(template.replace('__REVIEW_DATA__',payload),encoding='utf-8')
    # Lossless old interface remains available as secondary depth, including policy configuration.
    workspace.build(pp,target.parent/'full-record.html',ROOT/'web/workspace-template.html')
    return m


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--project',required=True);p.add_argument('--out',required=True)
    p.add_argument('--decisions');p.add_argument('--inputs');a=p.parse_args();build(a.project,a.out,a.decisions,a.inputs)
    print('Connected review generated at '+a.out)
if __name__=='__main__':main()
