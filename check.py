"""SQL re-count and packaged-file verification. No imports from either main analysis."""

import csv, gzip, hashlib, json, os, sqlite3, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
os.chdir(base)
if not __debug__:
    raise SystemExit("Run with assertions enabled")
files = {
    path.as_posix()
    for root in ("input", "results")
    for path in Path(root).rglob("*")
    if path.is_file() and not path.name.startswith(".")
} | {"report.pdf", "report.html", "crossings.svg"}
for line in Path("SHA256SUMS").read_text(encoding="utf-8").splitlines():
    h, path = line.split("  ", 1)
    files.remove(path)
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == h, path
assert not files, files
print("Package checksums OK")

provenance = json.loads(Path("input/provenance.json").read_bytes())
for name, info in provenance.items():
    if name.startswith("manifest-"):
        source = Path("input/manifests") / name
        assert hashlib.sha256(source.read_bytes()).hexdigest() == info["sha256"], name
    elif name.startswith(("gp-", "satcat-")):
        date = name.split("-", 1)[1][:10]
        manifest = Path("input/manifests") / f"manifest-{date}.json"
        release = json.loads(manifest.read_bytes())
        assert release["day"] == date
        assert release["files"][name]["sha256"] == info["sha256"], name
print("Source digests agree with the archived manifests.")
db = sqlite3.connect(":memory:")
for label, date in zip("abc", ["11-10", "11-30", "12-20"]):
    db.execute(
        f"CREATE TABLE {label}(id INTEGER PRIMARY KEY, name, launch, h2 INTEGER)"
    )

    def rows():
        with gzip.open(f"input/satcat-2026-{date}.csv.gz", "rt", encoding="utf8") as f:
            for z in csv.reader(f):
                if (
                    z[0].startswith("STARLINK")
                    and z[3] == "PAY"
                    and not z[8]
                    and z[11]
                    and z[12]
                ):
                    yield int(z[2]), z[0], z[6], int(z[11]) + int(z[12])

    db.executemany(f"INSERT INTO {label} VALUES (?,?,?,?)", rows())
q = db.execute
with gzip.open("input/currentcat.tsv.gz", "rt", encoding="utf8") as st:
    next(st)
    next(st)
    q("CREATE TABLE g(id INTEGER PRIMARY KEY, code, name, state)")
    for ln in st:
        z = ln.rstrip("\n").split("\t")
        if (
            z[2].strip().isdigit()
            and z[5].startswith("P")
            and z[6].startswith("Starlink ")
        ):
            q("INSERT INTO g VALUES (?,?,?,?)", (int(z[2]), z[5], z[6], z[12]))
q(
    """create view selected as select * from g where substr(code,8,1)='R' and state='In Earth orbit'"""
)
assert q("select count(*) from selected").fetchone() == (907,)
assert q(
    "select count(*),sum(a.h2-b.h2>=20),sum(b.h2>800 AND c.h2<=800),sum(a.h2>c.h2) from selected join a using(id) join b using(id) join c using(id)"
).fetchone() == (904, 777, 413, 904)
lists = {}
cohorts = [
    {2020: 16, 2021: 109, 2022: 59, 2023: 5, 2024: 2, 2025: 1},
    {2020: 4, 2021: 133, 2022: 213, 2023: 35, 2024: 25, 2025: 4},
]
for k, (x, y) in enumerate([("a", "b"), ("b", "c")], 1):
    sets = list(
        q(
            f"""select id,{x}.launch from {x} join {y} using(id,name,launch)
    where {x}.h2>800 and {y}.h2<=800"""
        )
    )
    assert (len(sets), sum(t[1] > "2021-12-31" for t in sets)) == [
        (192, 67),
        (414, 277),
    ][k - 1]
    assert Counter(int(day[:4]) for _, day in sets) == cohorts[k - 1]
    lists[k] = {t[0] for t in sets}
assert not lists[1] & lists[2]
assert q(
    "select a.name,a.launch,a.h2,b.h2,c.h2 from a join b using(id) join c using(id) where id=50814"
).fetchone() == ("STARLINK-3324", "2022-01-06", 942, 886, 767)
with open("results/crossings.csv", encoding="utf-8-sig") as f:
    table = list(csv.DictReader(f))
assert len(table) == 606
assert all(
    row[src + "_cospar_consistent"] == "1" and float(row[src + "_period_shorter_s"]) > 0
    for row in table
    for src in ("active", "starlink-supgp")
)
assert all(
    lists[k] == {int(r["norad"]) for r in table if int(r["window"]) == k}
    for k in [1, 2]
)
assert q(
    "select count(*) from a join b using(id) join c using(id) where b.h2>800 and c.h2<=800 and a.h2-b.h2>=20"
).fetchone() == (396,)
assert q(
    "select count(*) from a join b using(id) join c using(id) where b.h2>800 and c.h2<=800 and a.h2-b.h2>=20 and c.launch>'2021-12-31'"
).fetchone() == (261,)
assert q(
    "select count(*) from c join selected using(id) where c.launch>'2021-12-20'"
).fetchone() == (411,)
print("Independent SQL tally and ID sets OK")
with tempfile.TemporaryDirectory() as temp:
    for script in ["audit.py", "flows.py"]:
        subprocess.run([sys.executable, script, "--out", temp], check=True)
    files = sorted(Path("results").glob("*"))
    assert {x.name for x in files} == set(os.listdir(temp))
    for p in files:
        assert p.read_bytes() == (Path(temp) / p.name).read_bytes(), p.name
print("All", len(files), "result files regenerated byte-for-byte.")
subprocess.run([sys.executable, "verify_grid.py"], check=True)

with tempfile.TemporaryDirectory() as temp:
    subprocess.run([sys.executable, "assemble.py", "--out", temp], check=True)
    for name in ["report.html", "crossings.svg"]:
        assert Path(name).read_bytes() == (Path(temp) / name).read_bytes(), name
print("Interactive report and README graphic regenerated byte-for-byte.")
