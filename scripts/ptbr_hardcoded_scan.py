import csv,pathlib,re
R=pathlib.Path(__file__).resolve().parents[1];rows=[]
rx=re.compile(r'\b(Text|contentDescription|text|title|label|message)\s*(?:\(\s*|=\s*)"((?:\\.|[^"\\])*)"')
for base in ['commonMain','desktopMain']:
 for path in (R/'composeApp/src'/base/'kotlin').rglob('*.kt'):
  for no,line in enumerate(path.read_text(encoding='utf-8-sig').splitlines(),1):
   if line.lstrip().startswith('//'):continue
   for m in rx.finditer(line):
    if not re.search(r'[A-Za-z]{3}',m.group(2)):continue
    rows.append((path.relative_to(R).as_posix(),no,m.group(1),m.group(2),line.strip()[:300]))
p=R/'docs-ptbr/hardcoded-ui-candidates.csv'
with p.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['path','line','kind','literal','context']);w.writerows(rows)
print('heuristic candidates (not confirmed UI):',len(rows))
for row in rows[:35]:print(row)
