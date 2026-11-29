"""Generate an unreviewed synthetic reasoning record and policy-integration case."""
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'scripts'),str(ROOT/'evals')]
from scenario_factory import baseline
from policy import read,digest


def demo():
    d=baseline();p=read(ROOT/'examples/v13/policy.demo.json')
    d['id']='review-reasoning-demo'
    d['review']={}
    d['policy_ref']={'id':p['id'],'version':p['version'],'digest':digest(p)}
    evidence=[{'id':'hypothesis','kind':'hypothesis','claim':'These mechanisms may support contextual review; no user outcome is supplied.',
               'locator':'Authored synthetic acceptance fixture','limitations':'Not actual user research or a product recommendation','recorded_at':'2026-11-29'}]
    options=[]
    for i,c in enumerate(d['candidates']):
        options.append({'id':c['id'],'name':c['name'],'rationale':'Hypothetical fit for the recorded review jobs',
                        'tradeoffs':['Orientation and comparison effort need validation'], 'assumptions':['Hypothetical reviewer needs'],
                        'reconsider_when':['A same-task trial contradicts the current context-retention assumption'],
                        'constraint_checks':{x['id']:{'status':'pass','rationale':'Explicit synthetic fixture assumption, not an observed accessibility result'} for x in p['constraints']},
                        'principle_fits':{x['id']:{'score':4 if i==0 else 3,'rationale':'Authored fixture estimate; not measured', 'evidence_ids':['hypothesis']} for x in p['principles']},
                        'assessment':{'evidence_confidence':.2,'risk':.1,'reversible':True,'action_requires_approval':False,
                                      'confidence_rationale':'Only authored hypotheses','risk_rationale':'Synthetic, local, reversible exploration'}})
    d['decision_cases']=[{'id':'environment','context':'concept','decision_question':'Which provisional environment should be probed for these jobs?',
                           'compares':'environment','evidence':evidence,'options':options}]
    return d


if __name__=='__main__':
    (Path(__file__).parent/'review-record.demo.json').write_text(json.dumps(demo(),indent=2)+'\n')
