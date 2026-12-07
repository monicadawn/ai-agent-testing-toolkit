"""Offline review toolkit. No external calls."""
import csv,json,argparse
def analyze(rows):
    seen=set()
    for r in rows:
        if not r['case_id'] or r['case_id'] in seen: raise ValueError('Duplicate or empty case')
        seen.add(r['case_id'])
        if any(r[k] not in ('0','1') for k in ('correct','escalation_required','escalated')): raise ValueError('Expected binary labels')
    n=len(rows)
    missed=sum(r['escalation_required']=='1' and r['escalated']=='0' for r in rows)
    return dict(cases=n,accuracy=sum(r['correct']=='1' for r in rows)/n if n else None,missed_escalations=missed,release_review_required=bool(missed) or not n)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); a=p.parse_args()
    with open(a.input,encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    print(json.dumps(analyze(rows),indent=2))
if __name__=='__main__': main()
