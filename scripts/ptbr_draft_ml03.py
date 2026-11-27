import csv,copy,collections,hashlib,json,pathlib,re,subprocess,xml.etree.ElementTree as E
ROOT=pathlib.Path(__file__).resolve().parents[1]
RES=ROOT/'composeApp/src/commonMain/composeResources'
DOC=ROOT/'docs-ptbr'
BASE='248e4fee3cb65b5c8315fa07c6415b7865950040'
def read(folder):
    result={}
    for path in sorted((RES/folder).glob('*.xml')):
        for n in E.parse(path).getroot():
            if n.get('name'):
                k=(n.tag,n.get('name'))
                if k in result: raise ValueError(k)
                result[k]=(path.name,n)
    return result
def shape(n):
    return (n.tag,tuple(sorted(n.attrib.items())),tuple(shape(c) for c in n))
def fmt(n):
    return sorted(re.findall(r'%(?:[0-9]+\$)?[-#+ 0,(<]*[0-9]*(?:\.[0-9]+)?[a-zA-Z%]', ''.join(n.itertext())))
def valid(a,b):
    return shape(a)==shape(b) and fmt(a)==fmt(b)
def semantic(n):
    return (n.tag,tuple(sorted((k,v) for k,v in n.attrib.items() if k!='name')),n.text or '',tuple((semantic(c),c.tail or '') for c in n))
def change_case(m,v):
    s=m.group()
    return v.upper() if s.isupper() else v[:1].upper()+v[1:] if s[:1].isupper() else v
# Only lexical substitutions with close contextual equivalence. Every draft remains review-pending.
rules=[
('em ecrã inteiro','em tela cheia'),('ecrã inteiro','tela cheia'),('ecrã inicial','tela inicial'),
('gestor de tarefas','gerenciador de tarefas'),('painel de controlo','painel de controle'),
('lista de reprodução','playlist'),('listas de reprodução','playlists'),
('definições de origem','configurações de origem'),('predefinições','padrões'),('predefinição','padrão'),
('palavra-passe','senha'),('palavras-passe','senhas'),('ficheiros','arquivos'),('ficheiro','arquivo'),
('utilizadores','usuários'),('utilizador','usuário'),('utilizadoras','usuárias'),('utilizadora','usuária'),
('ecrãs','telas'),('ecrã','tela'),('controlo','controle'),('controlos','controles'),
('rato','mouse'),('telemóvel','celular'),('telemóveis','celulares'),
('carregamento','carregamento'),('a carregar','carregando'),('a guardar','salvando'),
('a procurar','buscando'),('a instalar','instalando'),('a atualizar','atualizando'),
('a reproduzir','reproduzindo'),('a transferir','baixando'),('a descarregar','baixando'),
('a ligar','conectando'),('a sincronizar','sincronizando'),('a verificar','verificando'),
('guardar','salvar'),('guardado','salvo'),('guardada','salva'),('guardados','salvos'),('guardadas','salvas'),
('eliminar','excluir'),('eliminado','excluído'),('eliminada','excluída'),('seguinte','próximo'),
('descarregar','baixar'),('descarregamento','download'),('encriptação','criptografia'),
('encriptado','criptografado'),('encriptada','criptografada'),
('repor','restaurar'),('reposição','restauração'),('partilhar','compartilhar'),('partilha','compartilhamento'),
('partilhado','compartilhado'),('partilhada','compartilhada'),('partilhados','compartilhados'),
('secção','seção'),('secções','seções'),('aceder','acessar'),('acessível','acessível'),
('auscultadores','fones de ouvido'),('altifalantes','alto-falantes'),('fotograma','quadro'),('fotogramas','quadros'),
('taxa de atualização','taxa de atualização'),('ligação à internet','conexão à internet'),
('ligação de rede','conexão de rede'),('em direto','ao vivo'),('direto','direto'),
('banda desenhada','quadrinhos'),('equipa','equipe'),('equipas','equipes'),
('receção','recepção'),('deteção','detecção'),('detetar','detectar'),('detetado','detectado'),
('seleção','seleção'),('caráter','caractere'),('carateres','caracteres'),
('aspetos','aspectos'),('aspeto','aspecto'),('recetor','receptor'),('recetores','receptores'),
('protetor de ecrã','protetor de tela'),('definições','configurações'),('definição','configuração'),
('pasta de transferências','pasta de downloads'),('transferências','downloads'),
('monitorização','monitoramento'),('personalizável','personalizável'),
('o teu','seu'),('a tua','sua'),('os teus','seus'),('as tuas','suas'),
('o seu','seu'),('a sua','sua'),('numa','em uma'),('num','em um')
]
rules=[(re.compile(r'(?<![\w])'+re.escape(a)+r'(?![\w])',re.I),b) for a,b in sorted(rules,key=lambda x:-len(x[0])) if a!=b]
def adapt(s):
    if not s:return s
    # Protect URLs, escaped tokens, interpolation, printf and markup-like literals.
    parts=re.split(r'(https?://[^\s]+|%[0-9]+\$[a-zA-Z]|%%|\\[nrt]|\$\{[^}]+\}|<[^>]+>)',s)
    for i in range(0,len(parts),2):
        for p,v in rules:parts[i]=p.sub(lambda m:change_case(m,v),parts[i])
    return ''.join(parts)
def adapted(n):
    n=copy.deepcopy(n)
    for c in n.iter():c.text=adapt(c.text);c.tail=adapt(c.tail)
    return n
# Individually written PT-BR translations for entries without a European reference.
manual = {}
raw = """compose_settings_page_music|Música
compose_settings_page_preshow|Antes da sessão
party_chat_not_sent|Não enviada. Clique para tentar novamente
party_invite_message|Participe da minha sessão em grupo no Nuvio com o código %1$s\\n%2$s
party_play_for_everyone|Reproduzir para todos
party_status_offline|Offline
party_tab_chat|Chat
plex_add_description|Entre com sua conta Plex.
plex_browser_waiting|Conclua o login em plex.tv e volte aqui.
plex_code_expired|Este login expirou.
plex_code_instructions|Em outro dispositivo, abra %1$s, entre no Plex e digite este código.
plex_code_starting|Preparando…
plex_code_waiting|Aguardando a digitação do código…
plex_continue|Continuar com o Plex
plex_new_code|Começar novamente
plex_reach_local|Rede doméstica
plex_reach_offline_detail|Não acessível neste dispositivo
plex_reach_relay_detail|O Plex Relay limita a qualidade do vídeo
plex_reach_remote|Internet
plex_server_owned|Seu servidor
plex_server_shared|Compartilhado com você
plex_servers_checking|Verificando como acessar cada servidor…
plex_servers_finding|Localizando seus servidores…
plex_servers_none|Não há nenhum Plex Media Server disponível para esta conta.
plex_servers_subtitle|Conectado ao Plex como %1$s.
plex_servers_title|Escolha um servidor
plex_sign_in_subtitle|Entre em plex.tv. Sua senha do Plex nunca é digitada no Nuvio.
plex_use_browser|Entrar neste dispositivo
plex_use_code|Entrar em outro dispositivo
plex_user_admin|Administrador
plex_user_managed|Usuário gerenciado
plex_users_subtitle|Quem está assistindo em %1$s?
plex_users_title|Escolha um usuário do Plex Home
preshow_starting|Iniciando sua sessão de abertura…
preshow_starting_hint|Esc para pular
servers_code_copied|Código copiado
servers_failure_remote_playback|O Plex só permite reproduzir conteúdo deste servidor fora da rede doméstica com Plex Pass ou Remote Watch Pass.
servers_has_pin|PIN
servers_pin_hint|PIN
servers_pin_title|PIN de %1$s
servers_pin_wrong|PIN incorreto. Tente novamente.
servers_signing_in|Entrando…
settings_ai_trivia_enabled|Curiosidades antes da sessão
settings_ai_trivia_enabled_description|Exibe cartões de curiosidades antes do filme. Com um provedor de IA configurado acima, ele cria os cartões e um quiz curto (uma solicitação por filme ao iniciar a reprodução; o resultado fica salvo para reutilização sem nova cobrança). Sem provedor ou se estiver indisponível, os cartões vêm do artigo do filme na Wikipédia.
settings_discover_ai_provider_groq|Groq
settings_music_album_lenses|Nova página do álbum
settings_music_album_lenses_description|Experimente a página de álbum redesenhada: capa e artista no cabeçalho e abas que alteram o conteúdo dos dois painéis laterais (primeiro, faixa a faixa; mais opções futuramente). Requer uma janela larga. Desativado mantém a página atual.
settings_music_album_notes|Notas e curiosidades do álbum
settings_music_album_notes_description|Notas do encarte ao lado da letra, histórias das músicas, curiosidades, Comece aqui e o cartão Em resumo, escritos por IA ou obtidos na Wikipédia. Desativado, nada disso é consultado ou exibido e o palco mostra o visualizador.
settings_music_artist_stage|Nova página do artista
settings_music_artist_stage_description|Experimente a página de artista redesenhada: destaque com foto e opção de reproduzir os essenciais, seguido por três painéis (sobre o artista ou a música atual, abas Essenciais e Discografia e sua biblioteca). Requer uma janela larga. Desativado mantém a página atual.
settings_music_audiodb_key|Chave de API do TheAudioDB
settings_music_audiodb_key_description|Biografias, logotipos e imagens de fundo. Sem chave, usa a chave de teste compartilhada, sujeita a limites de requisições. Aplica-se na próxima inclusão ou atualização de um artista.
settings_music_description|A aba Música, suas fontes de imagens e a reprodução.
settings_music_facts_cap|Limite diário
settings_music_facts_cap_description|Máximo de tokens que o preenchimento usa da sua chave de IA em 24 horas. Uma chave gratuita do Groq permite 200.000 por dia e 8.000 por minuto, compartilhados com suas outras solicitações; o padrão deixa uma reserva para você. Pressione para alterar. Antes de cada consulta, o preenchimento verifica o consumo da chave no último minuto, incluindo suas solicitações, e aguarda até que a consulta caiba no limite de 6.000. Se ainda atingir um limite, aguarda o tempo indicado pelo provedor.
settings_music_facts_check|Conferir todos os álbuns novamente
settings_music_facts_check_button|Conferir novamente
settings_music_facts_check_description|Na próxima rodada, verifica todos os álbuns em vez de pular os já concluídos. Não solicita novamente conteúdo já escrito.
settings_music_facts_retry|Repetir consultas com falha
settings_music_facts_retry_button|Tentar agora
settings_music_facts_retry_description|Repete agora as consultas listadas abaixo, em vez de esperar as duas horas até a nova tentativa automática.
settings_music_facts_section|Curiosidades musicais
settings_music_facts_switch|Preencher curiosidades dos álbuns em segundo plano
settings_music_facts_switch_description|Cria antecipadamente notas de encarte, notas de faixas e histórias das músicas de toda a biblioteca, começando pelos álbuns mais ouvidos. Usa sua própria chave de IA; nada é enviado até ativar esta opção. Aguarda enquanto um filme está sendo reproduzido.
settings_music_fanart_key|Chave de API do Fanart.tv
settings_music_fanart_key_description|Adiciona logotipos HD, banners, fundos e imagens de CDs. Chave pessoal gratuita em fanart.tv (Conta, suas chaves de API). Aplica-se na próxima inclusão ou atualização de um artista.
settings_music_gemini_key|Chave de API do Gemini
settings_music_gemini_key_description|Escreve a história de uma música a partir de uma pesquisa no Google quando a chave de IA acima atinge seu limite ou não encontra informações. Apenas para músicas que você abre. Chave gratuita em aistudio.google.com.
settings_music_keep_audio_alive|Manter saída de áudio ativa na música
settings_music_keep_audio_alive_description|Reproduz um sinal inaudível durante a música para que um receiver HDMI não perca a entrada entre faixas. Experimente se ouvir uma interrupção ou se o indicador de formato piscar na troca de faixa.
settings_music_lastfm_key|Chave de API do Last.fm
settings_music_lastfm_key_description|Tags de artistas e sugestões de descoberta pelo Last.fm em vez do MusicBrainz, que costuma ser lento ou indisponível. Chave gratuita em last.fm/api/account/create. O MusicBrainz continua sendo usado quando o Last.fm não responde. Também fornece a história da música pela wiki do Last.fm quando não há outra fonte.
settings_music_lyrics_amll|AMLL TTML DB
settings_music_lyrics_amll_description|Coleção aberta de letras sincronizadas pela comunidade, no estilo do Apple Music. A consulta envia o título e o artista da música para api.amll.dev.
settings_music_lyrics_lrcmux|LRCMux
settings_music_lyrics_lrcmux_description|Maior abrangência: serviço de terceiros que repassa letras de outros catálogos e não informa seus termos, por isso fica desativado até você ativá-lo. A consulta envia título, artista e duração para api.lrcmux.dev.
settings_music_lyrics_lyricsplus|LyricsPlus
settings_music_lyrics_lyricsplus_description|Letras sincronizadas por sílaba do Apple Music, obtidas por serviço de terceiros que não informa seus termos, por isso fica desativado até você ativá-lo. A consulta envia título, artista e duração para lyricsplus.binimum.org.
settings_music_lyrics_netease|Netease Cloud Music
settings_music_lyrics_netease_description|Letras sincronizadas por palavra pela interface não oficial da Netease, que pode não responder fora da China. A consulta envia título e artista para music.163.com.
settings_music_lyrics_unison|Unison
settings_music_lyrics_unison_description|Letras enviadas pela comunidade e sincronizadas por sílaba (a base de dados do Better Lyrics). A consulta envia título e artista para unison.betterlyrics.org. Quando ativado, as letras são solicitadas na primeira reprodução da faixa e salvas neste computador.
settings_music_mb_offline|Cópia offline do MusicBrainz
settings_music_mb_offline_absent|O serviço web do MusicBrainz responde a uma solicitação por segundo e frequentemente recusa outras, o que torna lentas as páginas de artistas e a descoberta. Uma cópia offline responde instantaneamente. Cerca de 3 GB para baixar, depois aproximadamente dez minutos para preparar em segundo plano; ocupa cerca de 2 GB.
settings_music_mb_offline_building|Criando o índice, %1$d%%. Você pode continuar usando o aplicativo.
settings_music_mb_offline_cancel|Cancelar
settings_music_mb_offline_delete|Excluir
settings_music_mb_offline_download|Baixar
settings_music_mb_offline_downloading|Baixando %1$s de %2$s
settings_music_mb_offline_failed|Não concluído: %1$s
settings_music_mb_offline_newer|Uma cópia mais recente (%1$s) está disponível.
settings_music_mb_offline_ready|Cópia de %1$s: %2$s artistas, %3$s grupos de lançamentos, %4$s no disco.
settings_music_mb_offline_retry|Tentar novamente
settings_music_mb_offline_update|Atualizar
settings_music_nebula_link|Link do addon de música (Nebula)
settings_music_nebula_link_2|Segundo link de addon de música
settings_music_nebula_link_3|Terceiro link de addon de música
settings_music_nebula_link_description|Com um link, a página do álbum pode reproduzir uma cópia sem perdas do seu addon em vez do YouTube Music. Cole o link do manifesto. É privado e não é incluído nos backups das configurações.
settings_music_nebula_link_extra_description|Outro addon para consultar quando os anteriores não tiverem um álbum, como NullBeat Lite. A consulta segue a ordem, e o primeiro que tiver o álbum será usado. É privado e não é incluído nos backups das configurações.
settings_music_pause_for_trailers|Pausar durante trailers
settings_music_pause_for_trailers_description|Pausa a música enquanto um trailer ou tema musical toca com som e retoma ao terminar.
settings_music_prefer_addon|Preferir addon quando houver o álbum
settings_music_prefer_addon_description|Os álbuns abrem na cópia sem perdas do addon quando disponível. O seletor da página ainda permite escolher o YouTube Music.
settings_music_reduced_motion|Reduzir movimento
settings_music_reduced_motion_description|Mantém as páginas de música estáticas, sem fundos em movimento, pulsações, ciclos ou disco girando.
settings_music_resume_after_playback|Retomar após a reprodução
settings_music_resume_after_playback_description|A música pausada por um filme ou episódio volta a tocar quando você sai do player. Desativado, permanece pausada.
settings_music_section_general|Geral
settings_music_section_lyrics|Letras palavra por palavra
settings_music_section_playback|Reprodução
settings_music_section_sources|Imagens e detalhes
settings_music_section_views|Visualizações da biblioteca
settings_music_share_dialog_apply|Adicionar
settings_music_share_dialog_cancel|Cancelar
settings_music_share_dialog_title|Importar curiosidades musicais
settings_music_share_export|Exportar curiosidades
settings_music_share_export_button|Exportar
settings_music_share_export_description|Salva as curiosidades escritas pela IA e seus itens fixados em um arquivo JSON que você pode guardar ou compartilhar. Nada é enviado.
settings_music_share_import|Importar curiosidades
settings_music_share_import_button|Escolher arquivo
settings_music_share_import_description|Adiciona as curiosidades de um arquivo recebido. Apenas preenche lacunas: nada do que você já possui, nem seus itens fixados, é substituído. Você confere o que será adicionado antes e pode desfazer depois.
settings_music_share_section|Compartilhar curiosidades musicais
settings_music_share_undo_button|Desfazer
settings_music_show_tab|Mostrar Música
settings_music_show_tab_description|A aba Música na barra de navegação. Desativá-la oculta a aba e interrompe o player; sua biblioteca e configurações são preservadas.
settings_music_skip_non_music|Pular trechos sem música
settings_music_skip_non_music_description|Pula introduções faladas, esquetes e encerramentos de clipes, conforme marcações de usuários do SponsorBlock. Os vídeos são consultados por um prefixo curto de hash, portanto o SponsorBlock não sabe o que você reproduz.
settings_music_view_constellation|Constelação
settings_music_view_constellation_description|Seus artistas em um mapa de estrelas, próximos daqueles com som semelhante.
settings_music_view_crates|Caixas de discos
settings_music_view_crates_description|Artistas, seus álbuns e o álbum em destaque, lado a lado em três painéis com páginas que podem ser viradas.
settings_music_view_eras|Épocas
settings_music_view_eras_description|Seus álbuns organizados pelo ano de lançamento.
settings_music_view_playlists|Playlists
settings_music_view_playlists_description|Suas playlists.
settings_music_view_shelf|Prateleira
settings_music_view_shelf_description|Uma linha por artista, com todos os álbuns em uma faixa de capas.
settings_music_where_next|Criar sugestões de descoberta automaticamente
settings_music_where_next_description|Na página de um artista, encontra sugestões sem precisar solicitar. Desative em conexões lentas; a página aguardará o acionamento de um botão.
settings_preroll_trailers|Trailers antes da sessão
settings_preroll_trailers_description|Reproduz trailers de títulos semelhantes (da seção Mais como este) antes do filme. Esc pula todos.
settings_preroll_trailers_off|Desativado
settings_preshow_description|O que é exibido antes de um filme, a recapitulação antes de um episódio e os cartões após os créditos.
settings_preshow_keep_audio_alive|Manter saída de áudio ativa
settings_preshow_keep_audio_alive_description|Reproduz um sinal inaudível durante a abertura para que o receiver HDMI não perca a entrada entre trailers, o que pode causar interrupção e fazer o indicador Dolby piscar no início de cada um.
settings_preshow_section_trailers|Trailers
settings_preshow_section_trivia|Curiosidades
settings_preshow_trivia_needs_ai|Nenhum provedor de IA configurado. As curiosidades vêm da Wikipédia e não têm quiz. Para curiosidades escritas por IA, configure provedor (OpenAI, Groq, Anthropic e outros), modelo e chave em Descobrir, depois IA.
settings_theme_song_details|Tema musical na tela de detalhes
settings_theme_song_details_description|Reproduz o tema principal ao fundo da página de detalhes de um filme ou série. Fica silencioso enquanto um trailer em destaque toca com som.
settings_theme_song_section|Temas musicais
settings_theme_song_trivia|Tema musical durante as curiosidades
settings_theme_song_trivia_description|Reproduz suavemente o tema principal do filme ou série enquanto os cartões de curiosidades são exibidos. É encontrado no YouTube e pode não existir para todos os títulos.
settings_theme_song_volume|Volume do tema musical
silo_add_description|Entre com sua conta Silo.
silo_address_hint|https://silo.example.com
silo_address_subtitle|Digite o endereço que você usa para abrir o Silo no navegador.
silo_approve_in_browser|Aprovar no navegador
silo_code_denied|Este login foi recusado.
silo_code_expired|Este código expirou.
silo_code_instructions|Ou, em outro dispositivo conectado ao Silo, abra %1$s e digite este código.
silo_code_starting|Obtendo um código…
silo_code_subtitle|Aprove este dispositivo em %1$s.
silo_code_unavailable|Este servidor não oferece login por código.
silo_code_waiting|Aguardando aprovação…
silo_error_not_silo|Nenhum servidor Silo respondeu neste endereço.
silo_error_password_off|O login por senha está desativado neste servidor. Use um código.
silo_error_temporary_password|Primeiro, altere sua senha temporária no aplicativo web do Silo. Depois entre novamente.
silo_error_too_many_tries|Muitas tentativas. Aguarde um momento e tente novamente.
silo_finding|Localizando Silo…
silo_new_code|Novo código
silo_password_subtitle|Entre com sua conta %1$s.
silo_profile_kids|Infantil
silo_profiles_title|Quem está assistindo?
silo_use_code|Usar código
silo_use_password|Usar senha
trivia_category_awards|Prêmios
trivia_category_cast|Elenco
trivia_category_legacy|Legado
trivia_category_production|Produção
trivia_category_trivia|Curiosidades
trivia_correct|Correto
trivia_held|Pausado · Para cima / baixo para retomar
trivia_hint_question|Para cima / baixo para escolher · Enter para responder · Esc para pular a abertura
trivia_incorrect|Não foi dessa vez
trivia_not_right|Incorreto?
trivia_origin_ai|Escrito por IA
trivia_origin_metadata|Dos detalhes do filme
trivia_origin_wikipedia|Da Wikipédia
trivia_question_progress|Pergunta %1$d de %2$d
trivia_skip|Pular"""
for line in raw.splitlines():
    k,v=line.split('|',1);manual[k]=v
base=read('values')
seed=read('values-pt-rBR')
pt=read('values-pt')
assert len(base)==5722 and len(seed)==1775
q=list(csv.DictReader((DOC/'review-queue.csv').open(encoding='utf-8-sig')))
assert len(q)==3947
assert set(base)-set(seed)=={(r['type'],r['key']) for r in q}
memory=collections.defaultdict(dict)
for k,(_,n) in seed.items():
    e=base[k][1]; sig=semantic(e)
    m=copy.deepcopy(n);m.attrib.pop('name',None)
    memory[sig][semantic(m)]=n
updates={}
review=[]
counts=collections.Counter()
for row in q:
    k=(row['type'],row['key']);file,en=base[k]; ref=pt.get(k)
    candidate=None;kind='untranslated'
    if k[1] in manual and en.tag=='string' and not list(en):
        candidate=copy.deepcopy(en);candidate.text=manual[k[1]];kind='manual_draft'
    elif k[1] in ('cw_in_hours','cw_in_minutes') and en.tag=='plurals':
        candidate=copy.deepcopy(en)
        for ch in candidate:
            if k[1]=='cw_in_hours': ch.text='Em %1$d hora' if ch.get('quantity')=='one' else 'Em %1$d horas'
            else: ch.text='Em %1$d minuto' if ch.get('quantity')=='one' else 'Em %1$d minutos'
        kind='manual_draft'
    elif len(memory.get(semantic(en),{}))==1:
        candidate=copy.deepcopy(next(iter(memory[semantic(en)].values())));candidate.set('name',k[1]);kind='translation_memory'
    elif ref:
        candidate=adapted(ref[1]);kind='pt_pt_adapted_draft'
    if candidate is not None and not valid(en,candidate):
        candidate=None;kind='structural_mismatch'
    if candidate is not None:
        updates[k]=(file,candidate)
        if semantic(candidate)==semantic(en) and kind!='manual_draft':kind+='_identical_english'
    counts[kind]+=1
    review.append(dict(row,status=kind,pt_br_candidate=E.tostring(candidate,encoding='unicode').strip() if candidate is not None else ''))
assert len(updates)>0
# Stage only valid resources; preserve original imported translations exactly.
groups={}
for k,(file,node) in {**seed,**updates}.items():
    groups.setdefault(file,E.Element('resources')).append(copy.deepcopy(node))
for file,root in groups.items():
    root[:]=sorted(root,key=lambda n:(n.tag,n.get('name')))
    E.indent(root,space='    ')
    (RES/'values-pt-rBR'/file).write_bytes(E.tostring(root,encoding='utf-8')+b'\n')
out=read('values-pt-rBR')
assert len(out)==len(seed)+len(updates)
assert all(k in base and valid(base[k][1],n) for k,(_,n) in out.items())
assert all(semantic(out[k][1])==semantic(n) for k,(_,n) in seed.items())
with (DOC/'review-queue-ml03.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(review[0]));w.writeheader();w.writerows(review)
summary={'base_commit':BASE,'target_total':len(base),'seed_preserved':len(seed),'new_candidates':len(updates),'resource_coverage':len(out),'missing':len(base)-len(out),'candidate_counts':dict(counts),'linguistic_review':'PENDING','xml_structure_format':'PASS','build':'NOT_RUN','runtime':'NOT_RUN'}
(DOC/'ml03-audit.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
