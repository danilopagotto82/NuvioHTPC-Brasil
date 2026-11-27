import csv,collections,copy,json,pathlib,re,xml.etree.ElementTree as E
from ptbr_validate import read,valid,validate
ROOT=pathlib.Path(__file__).resolve().parents[1]
RES=ROOT/'composeApp/src/commonMain/composeResources'
DOC=ROOT/'docs-ptbr'
en=read('values'); br=read('values-pt-rBR')
edits={}
raw="""cloud_library_connect_message|Conecte uma conta nas configurações de Serviços Debrid para acessar arquivos reproduzíveis da sua biblioteca na nuvem.
cloud_library_disabled_action|Abrir Serviços Debrid
cloud_library_disabled_message|Ative a biblioteca na nuvem nas configurações de Serviços Debrid para acessar arquivos das contas conectadas.
cloud_library_empty_message|Nenhum arquivo reproduzível na nuvem corresponde aos filtros atuais.
cloud_library_select_provider|Selecionar provedor
collections_trakt_credentials_missing|Credenciais do Trakt ausentes. Configure um ID de cliente nas Configurações.
compose_search_empty_no_active_addons_message|Instale e valide pelo menos um addon antes de pesquisar.
compose_settings_page_debrid|Serviços Debrid
compose_settings_root_appearance_description|Estrutura da tela inicial e estilos de pôster
compose_trakt_list_picker_subtitle|Escolha em quais listas deseja salvar este título
continue_watching_up_next|A seguir
discover_empty_no_active_addons_message|Instale e valide pelo menos um addon antes de navegar pelos catálogos de descoberta.
discover_empty_no_catalogs_message|Os addons instalados não disponibilizam catálogos compatíveis com o painel Descobrir.
home_empty_no_active_addons_message|Instale e valide pelo menos um addon antes de carregar as linhas de catálogo na tela inicial.
home_empty_no_rows_message|Os addons instalados não disponibilizam catálogos compatíveis com o painel sem parâmetros adicionais obrigatórios.
settings_account_sign_out_confirm_message|Suas configurações permanecem neste PC para quando você entrar novamente, separadas das configurações de outras pessoas que entrarem aqui. Em um computador compartilhado ou público, escolha Sair e apagar para remover também suas configurações, sessões e chaves deste PC. O Nuvio reinicia em ambos os casos.
settings_appearance_liquid_glass_description|Use a barra de abas nativa do iPhone no iOS 26 e versões posteriores. A troca instantânea de perfil pela barra fica indisponível enquanto esta opção estiver ativa.
settings_continue_watching_blur_next_up_description|Desfoca as miniaturas do próximo episódio em Continuar assistindo para evitar spoilers.
settings_continue_watching_click_action_details_upcoming|Detalhes apenas para os próximos
settings_continue_watching_resume_prompt_description|Se o Nuvio fechar ou travar enquanto um vídeo estiver em reprodução, oferece retomá-lo na próxima abertura.
settings_continue_watching_section_up_next_behavior|COMPORTAMENTO DO PRÓXIMO EPISÓDIO
settings_continue_watching_sort_mode_default|Assistido por último
settings_continue_watching_sort_mode_default_desc|Ordena tudo pela data em que você assistiu pela última vez
settings_continue_watching_sort_mode_streaming|Lançados primeiro
settings_continue_watching_sort_mode_streaming_desc|Episódios a seguir ainda não lançados ficam por último, começando pelos mais próximos do lançamento
settings_continue_watching_up_next_description|Ative para rever séries. Ao rever uma série pelo SIMKL, a reprodução sempre continua a partir do último episódio dessa revisão.
settings_continue_watching_up_next_title|Próximo a partir do episódio mais avançado
settings_debrid_enable_description|Solicita links reproduzíveis a um serviço conectado quando necessário.
settings_debrid_prepare_stream_count_warning|Mantenha este valor baixo: os serviços podem limitar a resolução de links. Abrir um título conta mesmo que você não pressione Assistir, pois os links são preparados antecipadamente.
settings_debrid_section_instant_playback|Preparação de links
settings_debrid_section_result_management|Gerenciamento de resultados
settings_debrid_section_title|Serviços Debrid
settings_homescreen_empty_message|Instale um addon com catálogos compatíveis com o painel para configurar as linhas da tela inicial.
settings_licenses_attributions_mdblist_body|O Nuvio utiliza o MDBList para avaliações e dados de provedores externos de notas. O Nuvio não é afiliado nem endossado pelo MDBList.
settings_licenses_attributions_nuvio_body|Este projeto é baseado no Nuvio Desktop. O código-fonte e os termos da licença estão disponíveis no repositório do projeto.
settings_licenses_attributions_nuvio_title|Nuvio Desktop
settings_licenses_attributions_simkl_body|O Nuvio HTPC se conecta ao SIMKL para autenticação da conta, registro de progresso de reprodução, sincronização da biblioteca e dados do calendário de séries e filmes acompanhados. O Nuvio HTPC não é afiliado nem endossado pelo SIMKL.
settings_p2p_clear_cache_usage_pending|O uso é medido depois que o P2P inicia; selecione para limpar os dados de torrents em cache
settings_playback_addon_subtitle_startup_all_description|Busca e exibe todas as legendas de addons para o vídeo.
settings_playback_addon_subtitle_startup_fast_description|Não busca legendas de addons automaticamente até que você as solicite no player.
settings_playback_addon_subtitle_startup_mode|Carregamento inicial de legendas de addons
settings_playback_addon_subtitle_startup_preferred_description|Busca legendas de addons, mas exibe apenas as dos idiomas preferidos.
settings_playback_auto_play_next_episode|Reproduzir próximo episódio automaticamente
settings_playback_auto_play_next_episode_description|Aceita automaticamente o próximo episódio e pula a contagem regressiva.
settings_playback_external_player_forward_subtitles_description|Busca legendas de addons no seu idioma preferido (ou no idioma do dispositivo, se não houver preferência) e as envia ao player externo.
settings_playback_intro_submit_enabled_description|Envia os tempos de abertura e encerramento ao SkipDB. Após pular um capítulo, pressione novamente a tecla de pular para enviá-los; caso contrário, pressione no início de um trecho, no final e mais uma vez para enviar.
settings_playback_ios_audio_output_auto_desc|Tenta primeiro AVFoundation e, se necessário, usa AudioUnit.
settings_playback_pause_overlay_description|Mostra o que você está assistindo alguns segundos após pausar.
settings_playback_prefer_binge_group_description|Tenta primeiro o mesmo perfil de fonte (mesmo addon e grupo de qualidade).
settings_playback_preload_next_episode_description|Começa a buscar fontes para o próximo episódio pouco antes de exibir o cartão correspondente, para que a reprodução automática possa começar imediatamente.
settings_playback_threshold_mode_minutes_before_end|Minutos
settings_search_placeholder|Pesquisar
settings_simkl_connect|Conectar ao SIMKL
settings_simkl_connected_as|Conectado como
settings_stream_badges_in_player_description|Exibe selos do vídeo e áudio em reprodução abaixo do título do player. Requer um pacote de selos compatível com texto simples, como 2160p ou Atmos.
settings_stream_display_section|Exibição
settings_stream_player_badges_title|Pacote de selos do player
settings_tmdb_section_title|Enriquecimento de dados do TMDB
settings_trakt_finish_sign_in|Conclua o login do Trakt no navegador
settings_trakt_missing_credentials|Adicione as credenciais da API do Trakt abaixo antes de conectar.
settings_trakt_save_actions_description|Suas ações de salvar agora podem ser direcionadas à lista de títulos para assistir e às listas pessoais do Trakt.
settings_trakt_sign_in_description|Entre com o Trakt para ativar o salvamento em listas e o modo de biblioteca do Trakt.
trakt_library_source_dialog_subtitle|Escolha onde salvar e gerenciar os itens da sua biblioteca
trakt_library_source_subtitle|Escolha qual biblioteca usar para salvar e visualizar sua coleção
trakt_public_list_missing_credentials|Credenciais do Trakt ausentes. Configure um ID de cliente nas Configurações.
compose_player_panel_streams|Fontes
compose_settings_page_streams|Fontes
player_hud_stream|Fonte
player_hud_streams|Fontes
stream_default_name|Fonte
player_hud_upscaling|Upscaling
player_hud_debanding|Debanding
settings_playback_render_type_cues|Legendas padrão
settings_playback_render_type_effects_canvas|Efeitos via Canvas
settings_playback_render_type_effects_opengl|Efeitos via OpenGL
settings_playback_render_type_overlay_canvas|Sobreposição via Canvas
settings_updates_channel_nightly|Nightly (experimental)
settings_mdb_refresh_pace_auto|Automático
lang_portuguese_brazil|Português (Brasil)
lang_portuguese_portugal|Português (Portugal)
settings_licenses_attributions_wikipedia_title|Wikipédia
"""
for line in raw.splitlines():
    k,v=line.split('|',1);edits[k]=v
edits['p2p_consent_body']=r'Esta fonte usa tecnologia peer-to-peer (P2P). Ao ativar o P2P, você reconhece e concorda que:\n\n• Seu endereço IP ficará visível para outros participantes da rede\n• Você é o único responsável pelo conteúdo que acessa\n• Você confirma que tem o direito legal de reproduzir esse conteúdo em sua jurisdição\n• O Nuvio não hospeda, distribui ou controla conteúdo P2P\n• O Nuvio não assume responsabilidade por consequências legais decorrentes do uso de streaming P2P\n\nVocê usa este recurso por sua conta e risco. O P2P pode ser desativado a qualquer momento nas Configurações.'
# Prioritize changed source corrections, and retain technical names and format-only values.
# Explicitly scoped typography/terminology improvements for short interface labels.
for k,(_,node) in br.items():
    if k[0]=='string' and node.text and len(node.text)<90 and not list(node):
        s=node.text
        for a,b in [('Serviços Ligados','Serviços Debrid'),('Continuar a Ver','Continuar assistindo'),('Continuar a ver','Continuar assistindo'),('Iniciar sessão','Entrar'),('Terminar sessão','Sair'),('Póster','Pôster'),('póster','pôster'),('pósteres','pôsteres'),('Gestão de','Gerenciamento de')]:
            s=s.replace(a,b)
        if s!=node.text:edits.setdefault(k[1],s)
byfile=collections.defaultdict(dict)
for name,value in edits.items():
    k=('string',name)
    assert k in br,k
    file,old=br[k]
    node=copy.deepcopy(old);node.text=value
    assert valid(en[k][1],node),name
    byfile[file][name]=node
for file,patch in byfile.items():
    path=RES/'values-pt-rBR'/file;root=E.parse(path).getroot()
    for i,node in enumerate(root):
        if node.get('name') in patch:root[i]=patch[node.get('name')]
    E.indent(root,space='    ');path.write_bytes(E.tostring(root,encoding='utf-8')+b'\n')
assert validate()
q=list(csv.DictReader((DOC/'review-queue-ml03.csv').open(encoding='utf-8-sig')))
after=read('values-pt-rBR')
reviewed=[]
for row in q:
    k=(row['type'],row['key'])
    if k[1] in edits and k[0]=='string':
        row['pt_br_candidate']=E.tostring(after[k][1],encoding='unicode').strip()
        row['review_status']='targeted_correction'
        reviewed.append(k[1])
    elif row['status'].endswith('identical_english'):
        row['review_status']='technical_or_identical_reviewed_list'
    else:row['review_status']='pending_context_review'
with (DOC/'review-queue-ml03.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(q[0]));w.writeheader();w.writerows(q)
report={'targeted_key_updates':len(edits),'queue_corrections':len(reviewed),'review_queue_status':dict(collections.Counter(r['review_status'] for r in q)),'structural_validation':'PASS','full_context_review':'PENDING'}
(DOC/'ml03-targeted-review.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
