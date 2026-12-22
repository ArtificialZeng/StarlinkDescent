from pathlib import Path
from datetime import date,timedelta,datetime
from collections import Counter,defaultdict
import csv,gzip,hashlib
import sys
def run(root):
 releases=list(csv.DictReader(open('snap_metadata.csv')))
 days=[date.fromisoformat(t['label'])for t in releases]
 assert len(days)==len(set(days))==75
 catalog={};loaded={}
 for r,day in zip(releases,days):
  local=Path(root,r['filename'])
  assert hashlib.sha256(local.read_bytes()).hexdigest()==r['hash'] and r['digest']=='sha256:'+r['hash']
  assert r['created'][:10]==str(day)
  loaded[day]=datetime.fromisoformat(r['created'].replace('Z','+00:00'))
  v=defaultdict(set)
  with gzip.open(local,'rt',encoding='utf-8-sig',newline='')as f:
   raw=csv.reader(f);header=next(raw)
   for t in raw:
    if t[3]=='PAY'and t[15]=='EA'and t[16]=='IMP'and t[8]:
     v[date.fromisoformat(t[8])].add(t[2])
  catalog[day]=v
 idx={obj:j+1 for j,obj in enumerate(sorted({obj for v in catalog.values()for d in v if d>=min(days) for obj in v[d]}))}
 with open('event_sets.csv','w')as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['snapshot','day','entry'])
  for t,v in sorted(catalog.items()):
   for day,s in sorted(v.items()):
    if day<min(days):continue
    for obj in sorted(s):w.writerow([t,day,idx[obj]])
 lags=[0,1,2,3,7,14]
 start=min(days);final=max(days)
 periods=[start+timedelta(k)for k in range(56)]
 assert str(periods[-1])=='2026-11-30' and str(final)=='2026-12-20'
 rows=[];result=[]
 for d in periods:
  common=all(d+timedelta(k) in catalog for k in lags)
  truth=catalog[final][d]
  for k in lags:
   t=d+timedelta(k)
   if t not in catalog:continue
   x=catalog[t][d]
   rows.append([str(d),k,int(common),len(x),len(truth),len(x&truth),len(x-truth),len(truth-x),loaded[t].isoformat()])
 for name in ('available','common','common_excluding_first'):
  for k in lags:
   a=[r for r in rows if r[1]==k and (name=='available'or r[2]) and (name!='common_excluding_first'or r[0]!=str(start))]
   totals=[sum(t[j]for t in a)for j in range(3,8)]
   result.append([name,k,len(a),*totals,totals[2]/totals[1],sum(x[3]==0 and x[4]>0 for x in a),sum(x[3]>0 for x in a),sum(x[4]>0 for x in a)])
 for fn,fields,data in [('paired_calendar','day lag common entries reference common_ids absent_later only_later asset_creation',rows),('paired_lags','basis lag days entries reference common_ids absent_later only_later coverage empty_to_filled active_then active_final',result)]:
  with open(fn+'.csv','w')as f:
   w=csv.writer(f,lineterminator='\n');w.writerow(fields.split());w.writerows(data)
 print('asset timestamps',max((datetime.fromisoformat(t['updated'].replace('Z','+00:00'))-loaded[d]).total_seconds()for t,d in zip(releases,days)))
 for t in result[6:12]:print(*t)
if __name__=='__main__':run(sys.argv[1])
