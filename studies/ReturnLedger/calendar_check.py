from datetime import date,timedelta
from collections import Counter,defaultdict
from itertools import groupby
import csv
def read(n):return list(csv.DictReader(open(n+'.csv')))
def runs(obs,k):
 ds=sorted(date.fromisoformat(d)for d in obs);a=z=ds[0];best=(0,None,None)
 for d in ds:
  if (d-z).days>k:a=d
  if (d-a).days+1>best[0]:best=((d-a).days+1,str(a),str(d))
  z=d
 return best
def main():
 d=defaultdict(Counter)
 for t in read('snapshot_days'):
  d[t['snapshot'],1][t['day']]+=int(t['count'])
  if t['star']=='0':d[t['snapshot'],0][t['day']]+=int(t['count'])
 summaries=read('snapshot_runs');assert len(summaries)==len(d)==150
 for t in summaries:
  c=d[t['snapshot'],int(t['include_star'])]
  assert runs(c,1)==(int(t['days']),t['first'],t['last'])
  assert runs(c,7)==(int(t['week_span']),t['begin'],t['end'])
  assert int(t['active_2025'])==sum(v.startswith('2025')for v in c)
 a=defaultdict(set)
 for r in read('event_sets'):a[r['snapshot'],r['day']].add(r['entry'])
 sources=read('snap_metadata');assert all(t['digest']=='sha256:'+t['hash']and t['created'][:10]==t['label']for t in sources)
 dayset={r['label']for r in sources};assert len(dayset)==75;last=max(dayset)
 for k in dayset:
  for v,n in d[k,1].items():
   if v>=min(dayset):assert len(a[k,v])==n
 sample=read('paired_calendar');lags=[0,1,2,3,7,14];start=date.fromisoformat(min(dayset))
 def add(x,n):return str(date.fromisoformat(x)+timedelta(days=n))
 expected={(add(str(start),q),k)for q in range(56)for k in lags if add(str(start),q+k)in dayset}
 assert {(r['day'],int(r['lag']))for r in sample}==expected and len(sample)==len(expected)
 for r in sample:
  v=r['day'];k=add(v,int(r['lag']));x=a[k,v];y=a[last,v]
  assert int(r['common'])==all(add(v,u)in dayset for u in lags)
  assert [len(x),len(y),len(x&y),len(x-y),len(y-x)]==[int(r[key])for key in ('entries','reference','common_ids','absent_later','only_later')]
 for t in read('paired_lags'):
  rows=[r for r in sample if t['lag']==r['lag']and(t['basis']=='available'or r['common']=='1')and(t['basis']!='common_excluding_first'or r['day']!=min(dayset))]
  for key in ('entries','reference','common_ids','absent_later','only_later'):assert int(t[key])==sum(int(r[key])for r in rows)
  assert abs(int(t['common_ids'])/int(t['reference'])-float(t['coverage']))<1e-10
  assert int(t['days'])==len(rows)and int(t['empty_to_filled'])==sum(int(r['entries'])==0<int(r['reference'])for r in rows)
 daily={r['decay'] for r in read('daily')if r['center']=='EA'and r['kind']=='PAY'and r['orbit']=='IMP'}
 assert runs(daily,1)==(95,'2025-03-05','2025-06-07')
 assert runs(daily,7)==(1546,'2022-09-27','2026-12-20')
 print('75 releases, 150 streak comparisons,',len(sample),'snapshot-day checks and 18 lag comparisons verified')
if __name__=='__main__':main()
