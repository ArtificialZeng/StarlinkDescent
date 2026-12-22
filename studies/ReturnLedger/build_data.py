"""Extract a dated set of count tables. Each original file must match its manifest."""
from pathlib import Path
from collections import Counter,defaultdict
from datetime import date
from decimal import Decimal
from hashlib import sha256
import csv,sys,io,collections,re
if not __debug__:raise SystemExit('Assertions required')
def decimal_g(r):
    g=Decimal(r['DryMass'])*1000
    assert g==int(g) and g>=0
    return int(g)
def write(path,h,values):
    b=io.StringIO();w=csv.writer(b,lineterminator='\n')
    w.writerow(h);w.writerows(values)
    if '--write'in sys.argv:Path(path).write_text(b.getvalue())
    assert Path(path).read_text()==b.getvalue(),path
def read(p):
    with open(p,encoding='utf-8-sig',newline='')as f:
        for r in csv.DictReader(f,delimiter=',' if p.endswith('.csv')else '\t'):
            if p.endswith('.tsv')and not r.get('Type'):continue
            yield {k:v.strip()for k,v in r.items()if k and v is not None}
def counts(path,header,data):
    write(path,header.split()+['count'],[(*k,v)for k,v in sorted(data.items())])
S='https://planet4589.org/space/gcat/tsv/cat/'
urls={'cel.csv':'https://celestrak.org/pub/satcat.csv','sat.tsv':S+'satcat.tsv','satcat100k.tsv':S+'satcat100k.tsv','auxcat.tsv':S+'auxcat.tsv','ecat.tsv':S+'ecat.tsv'}
write('sources.csv',['filename','source','bytes','sha256'],[(k,v,Path(k).stat().st_size,sha256(Path(k).read_bytes()).hexdigest())for k,v in urls.items()])
dates=Counter();cohort=Counter();match={};ia=set();n=0
for r in read('cel.csv'):
    n+=1
    d=r['DECAY_DATE']
    if not d:continue
    k=int(r['NORAD_CAT_ID'])
    assert k not in ia and r['OPS_STATUS_CODE']=='D'
    ia.add(k)
    c=r['ORBIT_CENTER'];t=r['OBJECT_TYPE'];o=r['ORBIT_TYPE']
    assert '1957'<=d<='2026-12-20'
    dt=date.fromisoformat(d)
    nm=r['OBJECT_NAME']
    star='hyphen' if nm.startswith('STARLINK-') else 'space' if nm.startswith('STARLINK ') else 'other'
    dates[d,c,t,o,star]+=1
    if (c,t,o)==('EA','PAY','IMP'):
        match[k]=d
        age=(dt-date.fromisoformat(r['LAUNCH_DATE'])).days
        assert age>=0
        cohort[d[:4],star,('prior'if d<'2023'else 'recent'),('0-29' if age<30 else '30-364'if age<365 else '365-1094'if age<1095 else '1095-1824'if age<1825 else '1825+'),int(d<='2026-12-15')]+=1
print('SATCAT records, dates, selected',n,len(ia),len(match))
assert (n,len(ia),len(match))==(71702,35958,7397)
counts('daily.csv','decay center kind orbit label',dates)
counts('age.csv','year label period days by_dec15',cohort)
entries=Counter();mass=Counter();flags=Counter();zeros=Counter();unique=set();status={};classes={}
for f in ('sat.tsv','satcat100k.tsv','auxcat.tsv','ecat.tsv'):
    for r in read(f):
        if r['Primary']!='Earth' or not r['Type'].startswith('P'):continue
        ref=r['#JCAT']
        if not ref.startswith(('S','A')):continue
        if f!='ecat.tsv'and ref.startswith('S') and r['Satcat'].isdigit():classes[int(r['Satcat'])]=r['Status']
        if r['Status']not in {'R','D','AR','AR IN','L','L?','R?','LF'}:continue
        assert ref not in unique,ref
        unique.add(ref)
        y=int(r['DDate'][:4])
        assert 1957<=y<=2026
        if ref[0]=='S'and r['Satcat'].isdigit():
            assert int(ref[1:])==int(r['Satcat'])
            status[int(r['Satcat'])]=(r['Status'],y)
        m=decimal_g(r)
        key=(y,ref[0],f,r['Status'],int(r['Type'].startswith('PX')),int(r['Satcat'].isdigit()),int(r['Name'].startswith('Starlink ')),int(r['DryFlag']=='?'))
        entries[key]+=1;mass[key]+=m;zeros[key]+=int(m==0)
        flags[key]+=int('?'in r['DDate'])
assert len(unique)==10166
write('gcat.csv','year series file status px numbered star estimated count dry_g zero_mass uncertain_date'.split(),
      [(*k,v,mass[k],zeros[k],flags[k])for k,v in sorted(entries.items())])
cross=Counter()
for i,d in match.items():
    state,gy=status.get(i,('unmatched',0))
    cross['before' if d<'2023'else 'since',state,('no match' if not gy else 'before'if gy<2023 else 'since')]+=1
counts('crosswalk.csv','sat_period gcat_status gcat_period',cross)
print('By status',cross)
print('GCAT selected',sum(entries.values()))
