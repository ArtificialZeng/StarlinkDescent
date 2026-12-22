"""Replay publicly archived CelesTrak SATCAT releases and compare catalog membership."""
from pathlib import Path
import csv,io,sys,gzip,hashlib,subprocess,json
from collections import Counter
if not __debug__:raise SystemExit('Enable assertions')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def output(f,rows):
    b=io.StringIO()
    w=csv.DictWriter(b,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader();w.writerows(rows)
    if '--write'in sys.argv:Path(f).write_text(b.getvalue())
    assert Path(f).read_text()==b.getvalue(),f
def run():
    tags=['2026-11-30','2026-12-01','2026-12-02','2026-12-04','2026-12-20']
    rows=[];during=[];roll=[];previous=None;folder=Path('archives')
    folder.mkdir(exist_ok=True)
    old={r['day']:r for r in csv.DictReader(open('releases.csv'))}if Path('releases.csv').exists()else {}
    for day in tags:
        release='https://github.com/GautamTalksDev/dodge/releases/'
        file=f'satcat-{day}.csv.gz'
        url=release+'download/day-'+day+'/'+file
        p=folder/file
        if '--write'in sys.argv:
            meta=json.loads((folder/(day+'.json')).read_text())
            a,=[v for v in meta['assets']if v['name']==file]
            assert a['browser_download_url']==url and a['created_at'][:10]==a['updated_at'][:10]==day
            h=a['digest'].split(':')[1];ts=a['created_at'];up=a['updated_at']
        else:
            h=old[day]['sha256'];ts=old[day]['created_utc'];up=old[day]['updated_utc']
        if not p.exists()and '--download'in sys.argv:
            subprocess.run(['curl','-fsSL','--max-time','90',url,'-o',str(p)+'.part'],check=True)
            assert sha(Path(str(p)+'.part'))==h
            Path(str(p)+'.part').replace(p)
        assert sha(p)==h
        with gzip.open(p,'rt',encoding='utf-8-sig',newline='')as f:
            records={}
            for r in csv.DictReader(f):
                if (r['OBJECT_TYPE'],r['ORBIT_CENTER'],r['ORBIT_TYPE'])!=('PAY','EA','IMP')or not r['DECAY_DATE']:continue
                k=int(r['NORAD_CAT_ID'])
                assert k not in records
                records[k]=r['DECAY_DATE']
        m=Counter(records.values())
        earlier=sum(v for d,v in m.items()if d<'2023')
        recent=len(records)-earlier
        adds=records.keys()-previous.keys()if previous else set()
        drops=previous.keys()-records.keys()if previous else set()
        revised=sum(records[k]!=previous[k]for k in records.keys()&previous.keys())if previous else 0
        rows.append(dict(day=day,created_utc=ts,updated_utc=up,filename=file,sha256=h,url=url))
        for k,v in sorted(m.items()):during.append(dict(snapshot=day,decay=k,count=v))
        roll.append(dict(snapshot=day,latest_date=max(m),earlier=earlier,recent=recent,delta=recent-earlier,added=len(adds)if previous else '',removed=len(drops)if previous else '',date_revisions=revised if previous else '',added_before_snapshot=sum(records[i]<day for i in adds)if previous else ''))
        previous=records
    assert [r['delta']for r in roll]==[-7,-5,1,2,53] and roll[2]['added_before_snapshot']==5
    output('releases.csv',rows);output('archive_counts.csv',during);output('archive_tests.csv',roll)
    print('Five releases verified',roll[2])
if __name__=='__main__':run()
