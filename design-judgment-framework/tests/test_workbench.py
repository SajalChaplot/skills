import copy,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'scripts'))
from policy import read
from workbench import model,build

class WorkbenchTests(unittest.TestCase):
 def setUp(self):
  self.project=read(ROOT/'demo/project.json');self.decisions=read(ROOT/'demo/decisions.json');self.inputs=read(ROOT/'demo/project.input.json')
 def test_lossless_projection_preserves_full_original_records(self):
  before=copy.deepcopy(self.project);m=model(self.project,self.decisions,self.inputs)
  self.assertEqual(m['source'],before);self.assertEqual(self.project,before)
  self.assertEqual(len(m['source']['sections']),9)
 def test_selected_concept_keeps_all_four_visual_alternatives(self):
  i=next(i for i in model(self.project,self.decisions,self.inputs)['items'] if i['id']=='concepts')
  self.assertEqual(i['selected'],'c1');self.assertEqual(len(i['options']),4)
  self.assertTrue(all(o['visual']['type']=='wireframe' for o in i['options']))
 def test_authored_summaries_do_not_replace_source_rationale(self):
  self.inputs['concepts']['options'][0]['review_summary']={'why':'Concise interpretation','tradeoff':'Proposed cost','uncertainty':'Hypothesis'}
  i=next(i for i in model(self.project,self.decisions,self.inputs)['items'] if i['id']=='concepts')
  c=next(o for o in i['options'] if o['id']=='c1')
  self.assertEqual(c['review_summary']['why'],'Concise interpretation')
  self.assertEqual(c['rationale'],self.decisions['concepts']['all_option_traces'][0]['rationale'])
 def test_stale_state_and_feedback_identity_are_preserved(self):
  self.project['sections'][4]['artifacts'][0]['stale']=True
  i=next(i for i in model(self.project,self.decisions,self.inputs)['items'] if i['id']=='concepts')
  self.assertTrue(i['stale']);self.assertEqual((i['section_id'],i['artifact_id'],i['version']),('concepts','concepts',1))
 def test_arbitrary_project_sections_work_without_decision_inputs(self):
  p={'project_id':'p','title':'Custom review','sections':[{'id':'custom','title':'A custom artifact group','artifacts':[{'id':'a','title':'Real artifact','blocks':[{'type':'quote','text':'Retain this quote'}]}]}]}
  m=model(p);self.assertEqual(m['items'][0]['id'],'custom--a');self.assertEqual(m['source'],p)
 def test_build_generates_connected_and_lossless_record_views(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'review.html';build(ROOT/'demo/project.json',p,ROOT/'demo/decisions.json',ROOT/'demo/project.input.json')
   self.assertTrue(p.exists());self.assertTrue((p.parent/'full-record.html').exists())
   self.assertIn('Complete original artifact',p.read_text())
 def test_payload_cannot_break_script_context(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);project=copy.deepcopy(self.project);project['title']='</script><script>alert(1)</script>'
   (p/'input.json').write_text(json.dumps(project));build(p/'input.json',p/'review.html')
   self.assertNotIn(project['title'],(p/'review.html').read_text());self.assertIn('\\u003c/script',(p/'review.html').read_text())
 def test_decision_provenance_confidence_and_constraints_retained(self):
  i=next(i for i in model(self.project,self.decisions,self.inputs)['items'] if i['id']=='concepts')
  self.assertEqual(i['evidence'],self.decisions['concepts']['evidence']);self.assertEqual(i['gate'],'prototype_and_validate')
  self.assertTrue(i['options'][0]['principle_trace']);self.assertEqual(i['disqualified'],self.decisions['concepts']['disqualified_options'])
if __name__=='__main__':unittest.main()
