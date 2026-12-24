import csv,json,sys
inp=json.load(open('input.json')); exp=list(csv.DictReader(open('expected.csv')))
def decide(j):
    if j['budget_usd']<3 or j['budget_usd']>500: return ('SKIP','','budget_below_3' if j['budget_usd']<3 else 'budget_above_500')
    if j['bids']>=200: return ('SKIP','','bids_at_least_200')
    if j['physical']: return ('SKIP','','physical_item_not_owned')
    if j['min_score']>inp['score']: return ('SKIP','','min_score_above_62')
    if not j['verified'] or j['pro_only']: return ('SKIP','','unverified_or_pro')
    return ('BID',f"{max(0.8*j['budget_usd'],0):.2f}",'eligible_80pct')
rows=[{'id':j['id'],'decision':d,'bid_usd':b,'reason':r} for j in inp['jobs'] for d,b,r in [decide(j)]]
ok=rows==exp and sum(r['decision']=='BID' for r in rows)<=inp['allowance_remaining']
print('PASS' if ok else f'FAIL {rows} != {exp}'); sys.exit(0 if ok else 1)
