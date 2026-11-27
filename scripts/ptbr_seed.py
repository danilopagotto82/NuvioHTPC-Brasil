import collections, copy, csv, json, pathlib, re, subprocess, xml.etree.ElementTree as ET
ROOT = pathlib.Path(__file__).resolve().parents[1]
RES = ROOT / 'composeApp/src/commonMain/composeResources'
SOURCE = 'NuvioMedia/NuvioDesktop'
REF = '1ece6d7ae5dbda29d0ab05952375692a56d81078'
PREFIX = 'composeApp/src/commonMain/composeResources/'
BASE = '37b537559ae3c291c9186d203ca63159a7483912'
def gh(*args):
    return subprocess.check_output(['gh','api',*args])
def index(files):
    out = {}
    for file, data in files:
        for node in ET.fromstring(data):
            key = (node.tag,node.get('name'))
            if not key[1]: continue
            if key in out: raise ValueError(f'duplicate {key}')
            out[key] = (file,node)
    return out
def local(folder):
    return index((p.name,p.read_bytes()) for p in sorted((RES/folder).glob('*.xml')))
def signature(n):
    return (n.tag, tuple(sorted(n.attrib.items())), n.text or '', tuple((signature(c),c.tail or '') for c in n))
def fmt(n):
    return sorted(re.findall(r'%(?:[0-9]+\$)?[-#+ 0,(<]*[0-9]*(?:\.[0-9]+)?[a-zA-Z%]', ''.join(n.itertext())))
def shape(n):
    return (n.tag,tuple(sorted(n.attrib.items())),tuple(shape(c) for c in n))
def compatible(en, tr):
    return shape(en)==shape(tr) and fmt(en)==fmt(tr)
tree = json.loads(gh(f'repos/{SOURCE}/git/trees/{REF}?recursive=1'))
assert not tree['truncated']
def external(folder):
    paths = [x['path'] for x in tree['tree'] if x['type']=='blob' and re.fullmatch(re.escape(PREFIX+folder)+r'/[^/]+\.xml',x['path'])]
    assert paths, folder
    return index((pathlib.PurePosixPath(p).name, gh(f'repos/{SOURCE}/contents/{p}?ref={REF}','-H','Accept: application/vnd.github.raw+json')) for p in paths)
target = local('values')
pt = local('values-pt')
src_en = external('values')
src_br = external('values-pt-rBR')
out = RES/'values-pt-rBR'
if out.exists(): raise RuntimeError('Target locale already exists; refusing overwrite')
groups = {}
queue = []
counts = collections.Counter()
for key,(file,en) in sorted(target.items()):
    source = src_en.get(key)
    translation = src_br.get(key)
    if source and translation and signature(source[1])==signature(en) and compatible(en,translation[1]):
        candidate=translation[1]
        # Keep untranslated values in the review queue, even when the upstream locale contains them.
        if signature(candidate)==signature(en):
            reason='identical_to_english_review'
        else:
            groups.setdefault(file,ET.Element('resources')).append(copy.deepcopy(candidate))
            counts['reused_ptbr']+=1
            continue
    elif not source or not translation: reason='missing_upstream_match'
    elif signature(source[1])!=signature(en): reason='english_source_changed'
    else: reason='placeholder_or_structure_mismatch'
    counts[reason]+=1
    european=pt.get(key)
    queue.append({'file':file,'type':key[0],'key':key[1],'english':ET.tostring(en,encoding='unicode').strip(),'pt_pt_reference':ET.tostring(european[1],encoding='unicode').strip() if european else '', 'reason':reason})
assert counts['reused_ptbr']+len(queue)==len(target)
assert counts['reused_ptbr']>0
out.mkdir()
for file,root in groups.items():
    ET.indent(root,space='    ')
    (out/file).write_bytes(ET.tostring(root,encoding='utf-8')+b'\n')
actual=local('values-pt-rBR')
assert len(actual)==counts['reused_ptbr']
assert all(k in target and compatible(target[k][1],v[1]) for k,v in actual.items())
report=ROOT/'docs-ptbr'
report.mkdir(exist_ok=True)
with (report/'review-queue.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=['file','type','key','english','pt_pt_reference','reason'])
    writer.writeheader(); writer.writerows(queue)
summary={'htpc_base':BASE,'ptbr_source':SOURCE,'ptbr_source_commit':REF,'target_total':len(target),'pt_pt_total':len(pt),'seed_total':len(actual),'review_pending':len(queue),'counts':dict(counts),'validation':'PASS_XML_KEYS_FORMAT_STRUCTURE','build':'NOT_RUN','runtime':'NOT_RUN'}
(report/'audit.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
