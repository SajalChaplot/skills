"""Run synthetic regression expectations; this is not an automatic design-quality judge."""
import argparse
import json
from pathlib import Path
from design_evals import evaluate_design

ROOT = Path(__file__).resolve().parent.parent


def run(folder):
    results=[]
    for p in sorted(Path(folder).glob('*.json')):
        case=json.loads(p.read_text())
        actual=evaluate_design(case['design'],case['phase'],p.parent,allow_fixture=True)
        codes={f['code'] for f in actual['findings']}
        ok=actual['status']==case['expected_status'] and set(case['expected_codes']).issubset(codes)
        results.append({'id':case['id'],'expectation_met':ok,'expected_status':case['expected_status'],
                        'actual_status':actual['status'],'actual_codes':sorted(codes)})
    return {'kind':'synthetic_regression_expectations','case_count':len(results),
            'expectations_met':sum(x['expectation_met'] for x in results),'cases':results,
            'limitations':'Semantic fixture judgments are supplied test inputs, not independently executed quality judgments or observed user outcomes.'}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cases',default=str(ROOT/'evals/cases'))
    p.add_argument('--out',required=True)
    a=p.parse_args();report=run(a.cases)
    out=Path(a.out);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,indent=2)+'\n')
    print(str(report['expectations_met'])+'/'+str(report['case_count'])+' regression expectations met')
    for c in report['cases']:
        if not c['expectation_met']:print(c)
    return 0 if report['case_count'] and report['expectations_met']==report['case_count'] else 1


if __name__=='__main__':raise SystemExit(main())
