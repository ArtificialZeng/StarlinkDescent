"""Recompute the public tables, using Python 3.10+ standard library only."""
from pathlib import Path
from collections import Counter,defaultdict
from datetime import date,timedelta
from bisect import bisect_right
import csv,io,sys,json
if not __debug__:raise SystemExit('Enable assertions')
def read(p):
    with open(p+'.csv',newline='')as f:return list(csv.DictReader(f))
def verify(f,s):
    if '--write'in sys.argv:Path(f).write_text(s)
    assert Path(f).read_text()==s,f
def save(p,rows):
    b=io.StringIO()
    w=csv.DictWriter(b,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader();w.writerows(rows)
    verify(p+'.csv',b.getvalue())
def rate(a,b):return round(100*b/(a+b),5) if a+b else 0
D=read('daily');G=read('gcat');X=read('crosswalk');A=read('age')
assert sum(int(x['count'])for x in D)==35958
assert sum(int(x['count'])for x in G)==10166
assert sum(int(x['count'])for x in X)==sum(int(x['count'])for x in A)==7397
B='2023-01-01';END='2026-12-20'
assert max(x['decay']for x in D)==END
for v in D:
    v['count']=int(v['count'])
    assert v['count']>0
for v in G:
    for k in ('year','count','dry_g','zero_mass','uncertain_date','px','numbered','star','estimated'):v[k]=int(v[k])
    assert 1957<=v['year']<=2026
selected=[x for x in D if x['center']=='EA']
payload=[x for x in selected if x['kind']=='PAY']
imp=[x for x in payload if x['orbit']=='IMP']
main=[x for x in G if x['series']=='S' and x['status'] in ('R','D')]
def split(key,rows,val='count'):
    a=b=0
    for x in rows:
        if int(str(x[key])[:4])<2023:a+=x[val]
        else:b+=x[val]
    return a,b
def count(rows):return split('decay',rows)
def gc(rows,val='count'):return split('year',rows,val)
def pert(key,pair):
    a,b=pair
    return dict(rule=key,prior=a,recent=b,total=a+b,difference=b-a,recent_percent=rate(a,b))
assert count(imp)==(3669,3728)
assert gc(main)==(3038,3765)
assert gc(main,'dry_g')==(3032033928,846189357)
assert sum(int(x['count'])for x in X if x['gcat_status']=='L' and x['sat_period']=='before')==948
frames={
 'CelesTrak IMP':count(imp),
 'CelesTrak IMP and LAN':count(payload),
 'CelesTrak IMP plus rocket bodies':count([x for x in selected if x['kind'] in ('PAY','R/B')and x['orbit']=='IMP']),
 'CelesTrak all IMP':count([x for x in selected if x['orbit']=='IMP']),
 'CelesTrak IMP excluding STARLINK':count([x for x in imp if x['label']=='other']),
 'CelesTrak IMP through 15 Dec':count([x for x in imp if x['decay']<='2026-12-15']),
 'CelesTrak IMP dated 30 or more days after launch':tuple(sum(int(r['count']) for r in A if r['period']==q and r['days']!='0-29')for q in ['prior','recent']),
 'GCAT S R+D':gc(main),
 'GCAT S R+D, first phase only':gc([x for x in main if x['file']!='ecat.tsv']),
 'GCAT S R+D, numeric Satcat':gc([x for x in main if x['numbered']]),
 'GCAT S R+D excluding PX':gc([x for x in main if not x['px']]),
 'GCAT S R+D excluding Starlink':gc([x for x in main if not x['star']]),
 'GCAT S R+D without question-mark dates':tuple(v-w for v,w in zip(gc(main),gc(main,'uncertain_date'))),
 'GCAT S R+D+AR':gc([x for x in G if x['series']=='S' and x['status'] in ('R','D','AR')]),
 'GCAT S R+D+AR+L':gc([x for x in G if x['series']=='S' and x['status'] in ('R','D','AR','L')]),
 'GCAT S+A R+D':gc([x for x in G if x['status'] in ('R','D')]),
 'Same-period S matches IMP and R+D':tuple(sum(int(x['count'])for x in X if x['sat_period']==x['gcat_period']==q and x['gcat_status'] in ('R','D'))for q in ['before','since'])}
definition=[pert(*p)for p in frames.items()]
save('definitions',definition)
days=Counter()
for x in imp:days[x['decay']]+=x['count']
seq=sorted(d for d,n in days.items()for _ in range(n))
assert seq[len(seq)//2]=='2023-01-16'
def asof(d):return bisect_right(seq,d)
def series(d):
    dt=date.fromisoformat(d)
    since=asof(d)-asof('2022-12-31')
    old=asof(dt.replace(year=dt.year-4).isoformat())
    new=asof(d)-old
    return dict(date=d,added=days[d],prior=3669,recent=since,delta=since-3669,rolling_prior=old,rolling_recent=new,rolling_delta=new-old)
first=date(2026,6,15);last=date.fromisoformat(END)
timeline=[series((first+timedelta(days=n)).isoformat())for n in range((last-first).days+1)]
save('timeline',timeline)
d=date(1966,1,1);lo=None;turns=[]
while d<=last:
    x=series(d.isoformat());s=x['rolling_delta']>0
    if s!=lo:turns.append({k:v for k,v in x.items()if k=='date'or k.startswith('rolling_')});lo=s
    d+=timedelta(days=1)
save('turns',turns)
assert [x['date']for x in turns]==['1966-01-01','1970-12-23','2026-07-03']
assert [x['date'] for x in timeline if x['delta']==0]==['2026-12-01']
assert next(x['date']for x in timeline if x['delta']>0)=='2026-12-02'
annual=[]
for y in range(1957,2027):
    ct=[r for r in imp if int(r['decay'][:4])==y]
    gg=[r for r in main if r['year']==y]
    annual.append(dict(year=y,impact=sum(x['count']for x in ct),impact_star=sum(x['count'] for x in ct if x['label']!='other'),
      landing=sum(x['count'] for x in payload if x['orbit']=='LAN' and int(x['decay'][:4])==y),gc_count=sum(x['count'] for x in gg),
      gc_star=sum(x['count']for x in gg if x['star']),gc_dry_g=sum(x['dry_g']for x in gg),gc_estimated_g=sum(x['dry_g']for x in gg if x['estimated']),
      gc_star_g=sum(x['dry_g']for x in gg if x['star'])))
save('annual',annual)
dry=gc(main,'dry_g');est=gc([x for x in main if x['estimated']],'dry_g')
estN=gc([x for x in main if x['estimated']])
scenarios=[]
for key,k in [('reported',0),('stress_low',-1),('stress_high',1)]:
    prior=(dry[0]*5-k*est[0])/5000000;recent=(dry[1]*5+k*est[1])/5000000
    scenarios.append(dict(scenario=key,prior_tonnes=prior,recent_tonnes=recent,recent_percent=rate(prior,recent)))
save('dry_sensitivity',scenarios)
assert all(x['recent_percent']<50 for x in scenarios)
ctstar=count([x for x in imp if x['label']!='other'])
package=dict(annual=annual,definitions=definition,dates=timeline,turns=turns,dry=scenarios,flagged=estN,zeros=gc(main,'zero_mass'),median=seq[len(seq)//2],named=ctstar,star_g=gc([x for x in main if x['star']],'dry_g'))
verify('report.json',json.dumps(package,ensure_ascii=False,separators=(',',':'))+'\n')
print('Verified',len(definition),'definitions,',len(annual),'years. Median',package['median'],'Rolling',turns[-1],timeline[-1])
print('Dry mass sensitivity',scenarios,'flags',estN,'zero entries',package['zeros'],'Starlink',ctstar,package['star_g'])
