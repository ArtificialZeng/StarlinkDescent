from pathlib import Path
import json,csv
data=json.load(open('report.json'))
with open('archive_tests.csv',newline='') as f:data['snapshots']=list(csv.DictReader(f))
assert [int(r['delta']) for r in data['snapshots']]==[-7,-5,1,2,53]
assert data['definitions'][0]['recent']==3728 and data['definitions'][7]['recent']==3765
s=Path('story.html').read_text().replace('__DATA__',json.dumps(data,separators=(',',':'))).replace('__APP__',Path('app.js').read_text())
Path('ReturnLedger.html').write_text(s)
print(len(s))
