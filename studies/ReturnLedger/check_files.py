from pathlib import Path
from hashlib import sha256
if not __debug__:raise SystemExit('Enable assertions')
records=Path('SHA256SUMS').read_text().splitlines()
for line in records:
    target,name=line.split('  ',1)
    assert Path(name).name==name and sha256(Path(name).read_bytes()).hexdigest()==target,name
print('Verified',len(records),'files')
