import csv,copy,json,pathlib,re,xml.etree.ElementTree as E
from ptbr_validate import read,valid,validate
R=pathlib.Path(__file__).resolve().parents[1];RES=R/'composeApp/src/commonMain/composeResources';DOC=R/'docs-ptbr'
en=read('values');br=read('values-pt-rBR')
keys=['p2p_consent_body','party_invite_message','profile_custom_avatar_url_placeholder','settings_qualicache_server_address_description']
updates={}
for name in keys:
 k=('string',name);file,n=br[k];nn=copy.deepcopy(n);src=en[k][1].text or ''
 if name in keys[:2]:
  nn.text=nn.text.replace(r'\n','\n')
  assert nn.text.count('\n')==src.count('\n'),(name,repr(src),repr(nn.text))
 elif name==keys[2]:nn.text=src
 elif name==keys[3]:
  # Keep the exact URL in the translated sentence; a trailing punctuation mark is separate.
  nn.text=nn.text.replace('https://quality.myaio.xyz.','https://quality.myaio.xyz')
 assert valid(en[k][1],nn)
 updates[k]=(file,nn)
groups={}
for k,(file,n) in updates.items():groups.setdefault(file,{})[k]=n
for f,patch in groups.items():
 p=RES/'values-pt-rBR'/f;root=E.parse(p).getroot()
 for i,n in enumerate(root):
  k=(n.tag,n.get('name'))
  if k in patch:root[i]=patch[k]
 E.indent(root,space='    ');p.write_bytes(E.tostring(root,encoding='utf-8')+b'\n')
q=list(csv.DictReader((DOC/'review-queue-ml03.csv').open(encoding='utf-8-sig')))
for row in q:
 k=(row['type'],row['key'])
 if k in updates:
  row['pt_br_candidate']=E.tostring(updates[k][1],encoding='unicode').strip()
  row['review_status']='targeted_context_correction'
with (DOC/'review-queue-ml03.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(q[0]));w.writeheader();w.writerows(q)
assert validate()
print('4 targeted resource syntax fixes PASS')
