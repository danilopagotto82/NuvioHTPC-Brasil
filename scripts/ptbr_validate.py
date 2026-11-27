import copy,csv,json,pathlib,re,xml.etree.ElementTree as E
R=pathlib.Path(__file__).resolve().parents[1]
RES=R/'composeApp/src/commonMain/composeResources'
def read(folder):
    result={}
    for path in sorted((RES/folder).glob('*.xml')):
        root=E.parse(path).getroot()
        if root.tag!='resources':raise ValueError(path)
        for node in root:
            if node.get('name'):
                k=(node.tag,node.get('name'))
                if k in result:raise ValueError(f'duplicate: {k}')
                result[k]=(path.name,node)
    if not result:raise ValueError(f'empty resources: {folder}')
    return result
def shape(n):
    return (n.tag,tuple(sorted(n.attrib.items())),tuple(shape(c) for c in n))
FORMAT=r'%%|%(?:[1-9][0-9]*\$)[-#+0,(<]*[0-9]*(?:\.[0-9]+)?[a-zA-Z]|%[sdifbxcogGeEfFaAhH](?!\w)'
NAMED=r'\{[A-Za-z_][A-Za-z0-9_.-]*\}'
URL=r'https?://[^\s<>"\']+'
def tokens(n):
    text=''.join(n.itertext())
    return (sorted(re.findall(FORMAT,text)),sorted(re.findall(NAMED,text)),sorted(re.findall(r'\\[nrt]',text)),sorted(s.rstrip('.,;!?') for s in re.findall(URL,text)))
def valid(a,b):
    return shape(a)==shape(b) and tokens(a)==tokens(b)
def validate():
    en=read('values');br=read('values-pt-rBR')
    missing=sorted(set(en)-set(br));extra=sorted(set(br)-set(en))
    mismatches=sorted(k for k in set(en)&set(br) if not valid(en[k][1],br[k][1]))
    report={'english_resources':len(en),'ptbr_resources':len(br),'missing':missing,'extra':extra,'format_or_structure_mismatches':mismatches}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return not(missing or extra or mismatches)
if __name__=='__main__':
    import sys
    sys.exit(0 if validate() else 1)
