"""Optional. Restore the archived releases needed for full --raw checks."""

import pathlib, hashlib, json, time, urllib.request

d = pathlib.Path(__file__).resolve().parent
output = d / "full"
output.mkdir(exist_ok=True)
for name, r in json.loads((d / "input/provenance.json").read_text()).items():
    if name.startswith("manifest") or name == "currentcat.tsv":
        continue
    f = output / name
    if f.exists() and hashlib.sha256(f.read_bytes()).hexdigest() == r["sha256"]:
        continue
    src = d / "input" / name
    if src.exists():
        b = src.read_bytes()
    else:
        time.sleep(1)
        url = r["url"]
        if not url.startswith(
            "https://github.com/GautamTalksDev/dodge/releases/download/day-"
        ):
            raise ValueError(url)
        with urllib.request.urlopen(url, timeout=90) as res:
            b = res.read()
    if hashlib.sha256(b).hexdigest() != r["sha256"]:
        raise ValueError("Changed source: " + name)
    f.write_bytes(b)
    print(name)
