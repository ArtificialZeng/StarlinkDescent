"""Test how launch cohorts influence the age distribution at window endpoints. Run from this folder with Python 3.10+."""
from pathlib import Path
from datetime import date,timedelta
from collections import defaultdict,Counter
import csv,statistics as st,calendar,bisect
if not __debug__:raise SystemExit("Run with assertions enabled.")
def rows(f):
 with open(f,newline='',encoding='utf-8-sig')as fp:return list(csv.DictReader(fp))
data=rows('results/crossings.csv')
batches={r['cospar'][:8]for r in data}
assert len(batches)==109 and len(data)==606
def shares(omit=None,at_start=False):
    rates=[]
    for period,start,end in [('1','2021-11-10','2021-11-30'),('2','2021-11-30','2021-12-20')]:
        launches=[r['launch'] for r in data if r['window']==period and r['cospar'][:8]!=omit]
        young=sum(day>(start if at_start else end)for day in launches)
        rates.append(young/len(launches))
        if omit is None:print('Period, under five, total',period,young,len(launches))
    return 100*(rates[1]-rates[0])
assert round(shares(),2)==32.01 and round(shares(at_start=True),2)==42.64
gaps=[shares(k)for k in sorted(batches)]
print('Leave-one-launch-out percentage point range',min(gaps),max(gaps))
assert (round(min(gaps),2),round(max(gaps),2))==(28.34,36.68)
