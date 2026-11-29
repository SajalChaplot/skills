"""Host-managed regeneration test; initial run/history remain immutable."""
import copy,json,shutil,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
PACKAGE=HERE.parent.parent
import argparse
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',required=True);args=parser.parse_args()
RUN_ROOT=Path(args.out).resolve()
sys.path.insert(0,str(PACKAGE/'scripts'))
from policy import read,write
from decision_engine import evaluate
from prototype import render
from djf import feedback
from iteration import apply
import workspace

scenario=HERE
source=RUN_ROOT/'run-001'; dest=RUN_ROOT/'run-002'
p=read(scenario/'policy.synthetic-approved.json');project=read(scenario/'project.json')
from run_project import run
run(p,project,source,True)
state=read(source/'iteration-state.json');manifest=read(source/'project.json');event=read(scenario/'event.json')
result,new_manifest=feedback(p,state,event,manifest,True,state['started_at'])
shutil.copytree(source,dest)
write(dest/'iteration-state.json',result['state']);write(dest/'controller-result.json',result)
write(dest/'project.json',new_manifest)
write(dest/'lineage.json',{'prior_run':str(source),'prior_manifest_version':manifest['version'],'trigger':event['id'],'reason':'Host regenerates affected artifacts after controller REVISIT; does not reset state'})
write(dest/'manifest.before-regeneration.json',new_manifest)
case=copy.deepcopy(project['concepts']);case.update(id='concepts',context='concept')
for o,scores in zip(case['options'],([2,2],[4,5],[3,4])):
 for fit,score in zip(o['principle_fits'].values(),scores):
  fit['score']=score
  fit['rationale']+=' Revision: synthetic task walkthrough requires settings visibility; no user study claim.'
chosen=evaluate(p,case,True)
assert chosen['preferred_option']=='c2'
spec=copy.deepcopy(next(o['prototype'] for o in case['options'] if o['id']=='c2'))
spec['screens'][0]['fields'].append({'id':'runtime','label':'Runtime','type':'text','required':True})
spec['screens'][1]['body']='Review the project name and runtime in the persistent summary. Use Edit settings to make corrections.'
html=render(spec)
html=html.replace('</main></div><footer>','</main><aside id="settingsSummary" aria-label="Current project settings"><h2>Current settings</h2><dl><dt>Project</dt><dd id="summaryName">Not entered</dd><dt>Runtime</dt><dd id="summaryRuntime">Not entered</dd></dl></aside></div><footer>')
html=html.replace('</style>','\n.workspace .app{grid-template-columns:190px minmax(0,1fr) 240px}.workspace aside{padding:24px;border-left:1px solid var(--line);background:white}.workspace aside h2{font-size:18px}@media(max-width:850px){.workspace .app{display:block}.workspace aside{border-left:0;border-top:1px solid var(--line)}}\n</style>')
html=html.replace('</body>','<script>function updateSummary(){document.getElementById("summaryName").textContent=values.name||"Not entered";document.getElementById("summaryRuntime").textContent=values.runtime||"Not entered";}const previousShow=show;show=function(...args){previousShow(...args);updateSummary()};document.addEventListener("input",updateSummary);updateSummary();</script></body>')
(dest/'prototype.html').write_text(html)
write(dest/'prototype.spec.json',spec)

def publish(section,id,title,blocks,stage):
 e={'section_id':section,'artifact':{'id':id,'title':title,'origin_stage':stage,'decision_id':stage,'stale':False,'evidence_level':'synthetic hypothesis; no user research','blocks':blocks}}
 path=dest/('publish-'+id+'.json');write(path,e);workspace.record(dest/'project.json',path)

publish('concepts','concepts','Concept comparison · after contradiction',[{'type':'text','text':'Workbench selected after synthetic review exposed missing runtime visibility. Earlier comparison remains in run-001.'},{'type':'table','columns':['Concept','Estimated fit'], 'rows':[[o['name'],str(o['score'])] for o in chosen['ranked_options']]}],'concepts')
for trace in chosen['all_option_traces']:
 publish('trace','concepts-'+trace['id'],trace['name']+' · revised rationale',[{'type':'text','text':json.dumps(trace,indent=2)}],'concepts')
publish('prototype','prototype','Persistent settings workbench · synthetic revision',[{'type':'prototype','title':spec['title'],'html':html}],'prototype')
publish('validation','test-plan','Compare correction and settings visibility',[{'type':'text','text':'Validate whether new developers can detect and correct an unintended runtime before creation. Guardrails: keyboard completion and retained settings after simulated failure. Owner and recruitment pending.'}],'validation')
workspace.build(dest/'project.json',dest/'review.html',PACKAGE/'web/workspace-template.html')
write(dest/'decisions.revised-concepts.json',chosen)
old_decisions=read(dest/'decisions.json');write(dest/'decisions.previous.json',old_decisions)
old_decisions['concepts']=chosen;write(dest/'decisions.json',old_decisions)
old_selection=read(dest/'selection.json');write(dest/'selection.previous.json',old_selection)
old_selection['concepts']=chosen['preferred_option'];write(dest/'selection.json',old_selection)
run_status=read(dest/'run-status.json');run_status['selected']=old_selection
run_status['lineage']='run-001 → controller REVISIT → host-managed affected regeneration'
write(dest/'run-status.json',run_status)
after=read(dest/'project.json');unchanged=read(source/'iteration-state.json')
assert unchanged['total_rework']==0 and not unchanged['events']
assert read(dest/'iteration-state.json')['total_rework']==3
assert len(next(s for s in after['sections'] if s['id']=='history')['artifacts'])==2
assert read(dest/'selection.json')['concepts']=='c2' and read(dest/'decisions.json')['concepts']['preferred_option']=='c2'
assert all(a['version']==2 and not a.get('stale') for s in after['sections'] for a in s['artifacts'] if a.get('origin_stage') in ('concepts','prototype','validation') and a['id']!='initial-run')
import workbench
workbench.build(dest/'project.json',dest/'review.html',dest/'decisions.json',scenario/'project.json')
print(json.dumps({'selected_before':'c1','selected_after':chosen['preferred_option'],'prior_run_unchanged':True,'rework_units_preserved':3,'history_artifacts':2,'regeneration':'host-managed','prototype':str(dest/'prototype.html')},indent=2))
