"""SQL recount of the date ledgers. Optional direct check of the original source files."""
from pathlib import Path
import sqlite3,csv,sys
from decimal import Decimal
if not __debug__:raise SystemExit('Enable assertions')
db=sqlite3.connect(':memory:')
for name in ('daily','archive_counts','gcat','crosswalk'):
    with open(name+'.csv',newline='')as f:
        rows=csv.reader(f);header=next(rows)
        db.execute('CREATE TABLE '+name+'('+','.join('"'+x+'"' for x in header)+')')
        db.executemany('INSERT INTO '+name+' VALUES ('+','.join('?'for x in header)+')',rows)
def query(sql):return db.execute(sql).fetchall()
q="""select sum(case when decay<'2023-01-01' then count else 0 end),
sum(case when decay>='2023-01-01' then count else 0 end)
from daily where center='EA' and kind='PAY' and orbit='IMP'"""
assert query(q)==[(3669,3728)]
q2="""select snapshot,sum(iif(decay<'2023-01-01',-count,+count))
from archive_counts group by snapshot order by snapshot"""
v=query(q2)
assert [d for _,d in v]==[-7,-5,1,2,53]
q3="""select year>='2023',sum(count),sum(dry_g)
from gcat where series='S' and status in ('R','D') group by 1 order by 1"""
assert query(q3)==[(0,3038,3032033928),(1,3765,846189357)]
q4="""with c as (select decay, sum(count) n from daily
where kind='PAY' and orbit='IMP' and center='EA' group by decay)
select min(day) from (select a.decay day, sum(b.n) as total,
sum(iif(b.decay>date(a.decay,'-4 years'), b.n,0)) as trailing
from c a join c b on b.decay<=a.decay where a.decay>='1971-01-01'
group by a.decay having 2*trailing > total)"""
assert query(q4)==[('2026-07-03',)]
print('SQL checks passed',v)
if '--raw'in sys.argv:
    db.execute('create table sat(id integer primary key, decay, launch, batch, star integer)')
    with open('cel.csv',newline='')as f:
        rows=csv.reader(f);next(rows)
        db.executemany('insert into sat values (?,?,?,?,?)',((int(r[2]),r[8],r[6],r[1][:8],int(r[0].startswith('STARLINK-')))for r in rows if r[8] and (r[3],r[15],r[16])==('PAY','EA','IMP')))
    db.execute('create table phases(ref text primary key,year,grams integer,sat integer,code)')
    for p in ['sat.tsv','satcat100k.tsv','ecat.tsv']:
        with open(p,newline='')as f:
            rows=csv.reader(f,delimiter='\t');next(rows);next(rows)
            for r in rows:
                if r[0].startswith('S')and r[10].strip()=='Earth'and r[4].startswith('P') and r[12].strip() in ('R','D','L','AR','R?','L?'):
                    no=r[1].strip()
                    db.execute('insert into phases values (?,?,?,?,?)',(r[0].strip(),r[11].strip()[:4],int(Decimal(r[21])*1000),int(no)if no.isdigit()else None,r[12].strip()))
    assert query("select decay>='2023',count(*) from sat group by 1 order by 1")==[(0,3669),(1,3728)]
    assert query("select year>='2023',count(*),sum(grams) from phases where code in ('R','D') group by 1 order by 1")==query(q3)
    assert query("select count(*) from sat join phases on sat.id=phases.sat where sat.decay<'2023'and phases.code='L'")==[(948,)]
    assert query("select count(*) from sat where star=1 and decay between '2023' and '2026-12-15'")==[(1643,)]
    assert query("select max(n) from (select batch,count(*) n from sat where decay between '2023' and '2026-12-15' group by batch)")==[(122,)]
    print('Original-file SQL checks passed')
