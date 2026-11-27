import collections,csv,copy,json,pathlib,re,subprocess,xml.etree.ElementTree as E
from ptbr_validate import read,valid
ROOT=pathlib.Path(__file__).resolve().parents[1]
SOURCES=[
 ('NuvioMedia/NuvioMobile','6d2fdab63d5eeb4e2daaed3f0adedc0c61f100cf','composeApp/src/commonMain/composeResources'),
 ('NuvioMedia/NuvioTV','764449f4cbf38195d42b33f744f08235d4959c85','app/src/main/res')
]
def gh(*args):return subprocess.check_output(['gh','api',*args])
def sig(n,include_name=True):
    return (n.tag,tuple(sorted((k,v) for k,v in n.attrib.items() if include_name or k!='name')),n.text or '',tuple((sig(c,include_name),c.tail or '') for c in n))
def load(repo,sha,paths):
    out=collections.defaultdict(list)
    for p in paths:
        try:r=E.fromstring(gh(f'repos/{repo}/contents/{p}?ref={sha}','-H','Accept: application/vnd.github.raw+json'))
        except E.ParseError:continue
        for n in r:
            if n.get('name'):out[(n.tag,n.get('name'))].append(n)
    return {k:v[0] for k,v in out.items() if len(v)==1}
en=read('values');br=read('values-pt-rBR')
q=list(csv.DictReader((ROOT/'docs-ptbr/review-queue-ml03.csv').open(encoding='utf-8-sig')))
pending={(r['type'],r['key']) for r in q if r['review_status'] in ('pending_context_review','terminology_pass_pending_context')}
candidates=collections.defaultdict(list)
for repo,sha,prefix in SOURCES:
    tree=json.loads(gh(f'repos/{repo}/git/trees/{sha}?recursive=1'))
    assert not tree['truncated']
    paths=[x['path'] for x in tree['tree'] if x['type']=='blob']
    def files(folder):return [p for p in paths if re.fullmatch(re.escape(prefix+'/'+folder)+r'/[^/]+\.xml',p)]
    source_en=load(repo,sha,files('values'))
    source_br=load(repo,sha,files('values-pt-rBR'))
    matches=0
    for k in pending:
        if k not in source_en or k not in source_br:continue
        a,b=en[k][1],source_br[k]
        if sig(a)!=sig(source_en[k]) or not valid(a,b) or sig(a)==sig(b) or sig(br[k][1])==sig(b):continue
        candidates[k].append((repo,sha,b));matches+=1
    print(repo,'candidate matches',matches)
rows=[]
for k,items in sorted(candidates.items()):
    unique={sig(n):n for _,_,n in items}
    status='unique_candidate' if len(unique)==1 else 'conflicting_references'
    for repo,sha,n in items:
        rows.append(dict(type=k[0],key=k[1],status=status,source=repo,commit=sha,english=E.tostring(en[k][1],encoding='unicode').strip(),current=E.tostring(br[k][1],encoding='unicode').strip(),candidate=E.tostring(n,encoding='unicode').strip()))
p=ROOT/'docs-ptbr/extra-reference-candidates.csv'
with p.open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['type','key','status','source','commit','english','current','candidate']);w.writeheader();w.writerows(rows)
print('Distinct keys',len(candidates),'unique',sum(1 for v in candidates.values() if len({sig(n) for _,_,n in v})==1),'rows',len(rows))
for row in rows[:12]:print(row['key'],row['candidate'][:180])
