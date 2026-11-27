import collections,copy,csv,json,re,pathlib,xml.etree.ElementTree as E
from ptbr_validate import read,valid,validate
ROOT=pathlib.Path(__file__).resolve().parents[1]
RES=ROOT/'composeApp/src/commonMain/composeResources'
DOC=ROOT/'docs-ptbr'
en=read('values');br=read('values-pt-rBR')
# Constrain substitutions to UI language, never identifiers, links or literal commands.
rules=[
('do tela','da tela'),('no tela','na tela'),('ao tela','à tela'),('um tela','uma tela'),('o tela','a tela'),
('do teu tela','da sua tela'),('o teu tela','a sua tela'),('teu tela','sua tela'),
('do leitor','do player'),('no leitor','no player'),('ao leitor','ao player'),('pelo leitor','pelo player'),
('o leitor','o player'),('um leitor','um player'),('leitor de música','player de música'),('leitor externo','player externo'),
('a app','o aplicativo'),('da app','do aplicativo'),('na app','no aplicativo'),('à app','ao aplicativo'),
('as apps','os aplicativos'),('das apps','dos aplicativos'),('nas apps','nos aplicativos'),
('logótipos','logotipos'),('logótipo','logotipo'),('pósteres','pôsteres'),('póster','pôster'),
('contagem decrescente','contagem regressiva'),('por defeito','por padrão'),('predefinido','padrão'),('predefinida','padrão'),
('fornecedores','provedores'),('fornecedor','provedor'),('gerir','gerenciar'),('gestão de','gerenciamento de'),
('teu','seu'),('tua','sua'),('teus','seus'),('tuas','suas'),('tens','você tem'),('queres','você quer'),
('escolhe','escolha'),('escolhes','você escolhe'),('escolheres','escolher'),('premir','pressionar'),('premido','pressionado'),('premida','pressionada'),
('prime','pressione'),('prima','pressione'),('carrega em','pressione'),('carregues em','pressione'),
('saltar','pular'),('salta automaticamente','pula automaticamente'),('salta','pula'),('saltados','pulados'),('saltado','pulado'),
('tempo de arranque','tempo de inicialização'),('arranque','inicialização'),('arrancar','iniciar'),
('a meio de','no meio de'),('registada','registrada'),('registado','registrado'),('registar','registrar'),('registo','registro'),
('continuar a ver','continuar assistindo'),('inicia sessão','entre'),('iniciar sessão','entrar'),('terminar sessão','sair'),
('liga-te','conecte-se'),('liga-se ao','se conecta ao'),('ligado como','conectado como'),
('pedido de','solicitação de'),('pedidos ao','solicitações ao'),('pedidos aos','solicitações aos'),
('contactar','contatar'),('contacto','contato'),('obrigatoriamente','obrigatoriamente'),
('p. ex.','por exemplo,'),('em cache','em cache')
]
rules=[(re.compile(r'(?<!\w)'+re.escape(a)+r'(?!\w)',re.I),b) for a,b in sorted(rules,key=lambda x:-len(x[0])) if a!=b]
def adjust(m,b):
    x=m.group()
    if x.isupper():return b.upper()
    if x[0].isupper():return b[0].upper()+b[1:]
    return b
def translate(s):
    if not s:return s
    parts=re.split(r'(https?://[^\s]+|%[0-9]+\$[a-zA-Z]|%%|\\[nrt]|\$\{[^}]+\}|<[^>]+>|\bPrime Video\b|\bAmazon Prime\b|\bPrime\b(?=\s*(?:Video|$)))',s)
    for i in range(0,len(parts),2):
        for rx,b in rules:parts[i]=rx.sub(lambda m:adjust(m,b),parts[i])
    return ''.join(parts)
# Skip protocol strings, credits/license text, brand names, language names and format-only labels.
changes={}
for k,(file,n) in br.items():
    name=k[1]
    if re.search(r'(^lang_|_placeholder$|_hint$|licenses_attributions|_network_|_watch_provider_|_studio_|_regex_preset_|_codec_|_api_key$|_provider_.*_title$)',name):
        continue
    if not re.search(r'[a-zA-ZÀ-ÿ]{3}', ''.join(n.itertext())):continue
    nn=copy.deepcopy(n)
    for c in nn.iter():
        c.text=translate(c.text);c.tail=translate(c.tail)
    if E.tostring(n)!=E.tostring(nn):
        if not valid(en[k][1],nn):continue
        changes[k]=(file,nn)
byfile=collections.defaultdict(dict)
for k,(f,n) in changes.items():byfile[f][k]=n
for f,patch in byfile.items():
    path=RES/'values-pt-rBR'/f;root=E.parse(path).getroot()
    for i,n in enumerate(root):
        k=(n.tag,n.get('name'))
        if k in patch:root[i]=patch[k]
    E.indent(root,space='    ');path.write_bytes(E.tostring(root,encoding='utf-8')+b'\n')
assert validate()
q=list(csv.DictReader((DOC/'review-queue-ml03.csv').open(encoding='utf-8-sig')))
for row in q:
    k=(row['type'],row['key'])
    if k in changes:
        row['pt_br_candidate']=E.tostring(changes[k][1],encoding='unicode').strip()
        row['review_status']='terminology_pass_pending_context'
with (DOC/'review-queue-ml03.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(q[0]));w.writeheader();w.writerows(q)
# Preserve previous draft and make exact diff reviewable.
with (DOC/'ml03-terminology-diff.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['key','english','before','after'])
    for k,(file,n) in sorted(changes.items()):
        w.writerow([k[1],E.tostring(en[k][1],encoding='unicode').strip(),E.tostring(br[k][1],encoding='unicode').strip(),E.tostring(n,encoding='unicode').strip()])
result={'terminology_changed':len(changes),'review_status':dict(collections.Counter(r['review_status'] for r in q)),'structural':'PASS','context_review':'PENDING'}
(DOC/'ml03-terminology-audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
