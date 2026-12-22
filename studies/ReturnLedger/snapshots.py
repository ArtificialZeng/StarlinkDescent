"""Verify the near-daily series. Optionally replay files in a local archive."""
from pathlib import Path
from datetime import date,timedelta
from collections import Counter
import sys,csv,hashlib,gzip
if not __debug__:raise SystemExit('Enable assertions')
def read(p):
    with open(p+'.csv',newline='')as f:return list(csv.DictReader(f))
data=read('snapshot_totals')
dates=[str(date(2026,10,6)+timedelta(days=i))for i in range(76)]
dates.remove('2026-12-03')
assert [x['day']for x in data]==dates
assert all(int(x['earlier'])==3669 and int(x['recent'])-3669==int(x['difference'])for x in data)
assert all((x['day']>='2026-12-02')==(int(x['difference'])>0)for x in data)
anchors={x['snapshot']:x for x in read('archive_tests')}
rows=read('archive_counts')
released={x['day']:x for x in read('releases')}
for x in data:
    tag=x['day']
    if tag in anchors:
        v=anchors[tag]
        assert (x['earlier'],x['recent'],x['difference'])==(v['earlier'],v['recent'],v['delta'])
        assert released[tag]['sha256']==x['sha256']
        for pre,key in [(True,'earlier'),(False,'recent')]:
            assert sum(int(r['count']) for r in rows if r['snapshot']==tag and (r['decay']<'2023')==pre)==int(x[key])
    if '--all'in sys.argv:
        roots=[Path(p) for p in sys.argv[sys.argv.index('--all')+1:]]
        p=next(path for root in roots if (path:=root/('satcat-'+tag+'.csv.gz')).is_file())
        assert hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256']
        with gzip.open(p,'rt',newline='')as f:
            cc=Counter(v['DECAY_DATE']<'2023'for v in csv.DictReader(f)if v['OBJECT_TYPE']=='PAY'and v['ORBIT_CENTER']=='EA'and v['ORBIT_TYPE']=='IMP' and v['DECAY_DATE'])
            assert (cc[True],cc[False])==(int(x['earlier']),int(x['recent']))
records=read('daily')
for start,stop,expect in [('2019-01-01','2022-12-20',(683,426)),('2023-01-01','2026-12-20',(3728,2075))]:
    assert (date.fromisoformat(stop)-date.fromisoformat(start)).days==1449
    sel=[x for x in records if x['center']=='EA' and x['kind']=='PAY'and x['orbit']=='IMP' and start<=x['decay']<=stop]
    assert (sum(int(x['count'])for x in sel),sum(int(x['count'])for x in sel if x['label']=='other'))==expect
print('Verified the 75-day series, five anchor releases and matched periods.')
