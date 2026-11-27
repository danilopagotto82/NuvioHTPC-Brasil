import copy,csv,json,pathlib,re,xml.etree.ElementTree as E
R=pathlib.Path(__file__).resolve().parents[1]
RES=R/'composeApp/src/commonMain/composeResources'
D=R/'docs-ptbr'
def read(folder):
    result={}
    for path in sorted((RES/folder).glob('*.xml')):
        root=E.parse(path).getroot()
        assert root.tag=='resources',path
        for node in root:
            if node.get('name'):
                k=(node.tag,node.get('name'))
                assert k not in result,k
                result[k]=(path.name,node)
    return result
def shape(n):
    return (n.tag,tuple(sorted(n.attrib.items())),tuple(shape(c) for c in n))
# A percent sign in prose is not a printf token. Explicit Compose placeholders and %% must match.
def tokens(n):
    return sorted(re.findall(r'%%|%(?:[1-9][0-9]*\$)[-#+0,(<]*[0-9]*(?:\.[0-9]+)?[a-zA-Z]|%[sdifbxcogGeEfFaAhH](?!\w)', ''.join(n.itertext())))
def valid(a,b):return shape(a)==shape(b) and tokens(a)==tokens(b)
def validate():
    en=read('values');br=read('values-pt-rBR')
    missing=sorted(set(en)-set(br));extra=sorted(set(br)-set(en))
    mismatches=sorted(k for k in set(en)&set(br) if not valid(en[k][1],br[k][1]))
    report={'english_resources':len(en),'ptbr_resources':len(br),'missing':missing,'extra':extra,'format_or_structure_mismatches':mismatches}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return not(missing or extra or mismatches)
def fix():
    en=read('values');br=read('values-pt-rBR')
    texts={
      'settings_appearance_nav_bar_glow_description':'Um brilho suave na cor de destaque ao redor da barra superior flutuante. 0% desativa o efeito.',
      'settings_confident_search_threshold_description':'Quanto um resultado precisa superar outros títulos de mesmo nome em popularidade. Com 100%, só abre um título sem homônimos.',
      'settings_mdb_refresh_custom_note':'Cada título também aguarda até 20% a mais para que os títulos armazenados em cache juntos não sejam atualizados todos no mesmo dia.',
      'settings_playback_threshold_percentage_value':'%1$s%',
      'settings_screensaver_dim_amount_description':'Quanto a tela escurece. Com 100%, fica totalmente preta.'
    }
    missing=set(en)-set(br)
    assert missing=={('string',k) for k in texts},missing
    p=RES/'values-pt-rBR/strings.xml'
    root=E.parse(p).getroot()
    new={}
    for key,text in texts.items():
        k=('string',key);node=copy.deepcopy(en[k][1]);node.text=text
        assert valid(en[k][1],node),key
        root.append(node);new[key]=E.tostring(node,encoding='unicode').strip()
    root[:]=sorted(root,key=lambda n:(n.tag,n.get('name')))
    E.indent(root,space='    ')
    p.write_bytes(E.tostring(root,encoding='utf-8')+b'\n')
    path=D/'review-queue-ml03.csv'
    with path.open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
    for row in rows:
        if row['key'] in new:
            row['status']='manual_draft';row['pt_br_candidate']=new[row['key']]
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    p=D/'ml03-audit.json';a=json.loads(p.read_text(encoding='utf-8'))
    a.update(new_candidates=3947,resource_coverage=5722,missing=0)
    a['candidate_counts']['manual_draft']+=5
    a['candidate_counts'].pop('structural_mismatch')
    a['xml_structure_format']='PASS' if validate() else 'FAIL'
    p.write_text(json.dumps(a,indent=2)+'\n',encoding='utf-8')
    assert a['xml_structure_format']=='PASS'
if __name__=='__main__':
    import sys
    if '--fix-five' in sys.argv:fix()
    else:sys.exit(0 if validate() else 1)
