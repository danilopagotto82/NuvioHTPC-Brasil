import copy,csv,json,collections,pathlib,re,xml.etree.ElementTree as E
from ptbr_validate import read,valid,validate
ROOT=pathlib.Path(__file__).resolve().parents[1];RES=ROOT/'composeApp/src/commonMain/composeResources';D=ROOT/'docs-ptbr'
en=read('values');br=read('values-pt-rBR')
raw="""cast_searching|Buscando TVs e players na sua rede…
gamepad_cursor_button_description|Mantenha pressionado para usar o analógico esquerdo como ponteiro do mouse. Mantenha pressionado ou toque novamente, ou pressione o direcional, para voltar. Um toque rápido continua executando a ação original do botão.
games_editor_add_your_twitch_application_credentials_before|Adicione as credenciais do seu aplicativo Twitch antes de pesquisar no IGDB.
games_launcher_args_with_url|Os argumentos de inicialização não podem ser usados com uma URL de protocolo; coloque-os na própria URL.
games_rows_intro|Os jogos aparecem em Instalados ou Desinstalados conforme tenham ou não algo para executar. Adicione linhas aqui — Em breve, Concluídos, Deixados de lado por enquanto — e mova um jogo pelo editor (clique com o botão direito na capa ou pressione E). As linhas aparecem nessa ordem na estante; as vazias são ignoradas.
hero_badge_desc_other|Exibido porque este título correspondeu a um dos critérios de descoberta configurados para o destaque.
iptv_error_stalker_mac|O portal rejeitou este MAC. Confira se ele está cadastrado no seu provedor.
iptv_proxy_description|Envia o tráfego da TV ao vivo por um proxy, para provedores bloqueados pelo seu provedor de internet. O restante do Nuvio se conecta diretamente.
player_seek_thumbnails_local_desc|Prévias apenas de arquivos neste PC e servidores na sua rede doméstica. Fontes Debrid, outras fontes da internet e torrents não exibem prévias.
player_seek_thumbnails_local_seekr_desc|Prévias locais para arquivos neste PC e na rede doméstica. Fontes Debrid e torrents usam as miniaturas prontas do Seekr quando o título está disponível; caso contrário, não exibem nenhuma, evitando consultar o servidor da fonte. Se o Seekr desativar as miniaturas, as fontes Debrid voltam às prévias locais. Requer uma chave do Seekr em Integrações.
player_skip_filler|Pular filler
playlist_add_name_first|Dê um nome à sua primeira playlist
playlist_delete_message|A playlist será removida. Nenhum título nela será removido da biblioteca nem desmarcado como assistido.
random_play_include_collections_description|Inclui também os catálogos configurados nas suas Coleções, não apenas as linhas da tela inicial.
settings_advanced_home_catalog_cache_description|Exibe imediatamente as linhas da tela inicial da última abertura enquanto elas são atualizadas, se estiverem dentro deste limite de idade. Continuar assistindo, A seguir e Em breve sempre usam o histórico atualizado.
settings_advanced_image_prewarm_description|Baixa em segundo plano as imagens do destaque, de Continuar assistindo, das linhas da tela inicial e da biblioteca, para estarem no disco antes de você chegar a elas. Pausa durante a reprodução.
settings_advanced_image_prewarm_collection_contents_description|Baixa também as imagens dos títulos dentro de cada pasta de coleção na tela inicial. Pré-carrega os catálogos de todas as pastas em segundo plano, por isso usa mais dados que as demais opções.
settings_ai_recap_model_knowledge_description|Permite que o modelo acrescente o que sabe sobre o final de uma temporada, algo que as sinopses escritas antes da exibição podem omitir. Limita-se aos eventos anteriores ao ponto de corte, mas pode errar e revelar spoilers.
settings_anime_id_preference_description|Escolha seu provedor de metadados de anime. Em caso de dúvida, escolha IMDb.
settings_appearance_app_font_preview|A rápida raposa marrom pula sobre o cachorro preguiçoso
settings_appearance_app_font_scale_description|Redimensiona o texto na fonte escolhida para ocupar aproximadamente o mesmo espaço da fonte incluída no aplicativo. Requer uma fonte diferente da padrão.
settings_appearance_desktop_top_bar_always_visible_description|Mantém a barra superior visível na tela em vez de ocultá-la gradualmente.
settings_cw_seed_nuvio_description|Quando ativado, usa o Nuvio Sync além do provedor de Continuar assistindo.
settings_desktop_navigation_search_description|Escolha entre navegação no desktop pela barra superior ou pela barra lateral.
settings_discord_presence_search_description|Exibe o título e o episódio que você está assistindo no seu perfil do Discord.
settings_discover_add_custom_row_description|Crie uma linha a partir da sua própria pesquisa no TMDB: escolha os gêneros, anos e a nota mínima. Linhas personalizadas ficam apenas em Descobrir; não são coleções nem são sincronizadas.
settings_discover_ai_error_rate_limited|Limite de solicitações atingido: %1$s. Os modelos gratuitos usam um conjunto de recursos compartilhado, com limites independentes da cota da sua conta. Muitas vezes outro modelo funciona imediatamente.
settings_discover_ai_error_rate_limited_wait|Limite de solicitações atingido: %1$s. Tente novamente em cerca de %2$d segundos ou use outro modelo. Os modelos gratuitos compartilham recursos do provedor com limites independentes da cota da sua conta.
settings_discover_custom_companies_description|Digite o nome de um estúdio e selecione-o na lista. Um título será incluído se corresponder a qualquer um dos estúdios.
settings_discover_hidden_gems_description|Títulos bem avaliados do seu gênero favorito, com poucos votos, dos últimos 30 anos aproximadamente. Talk shows, reality shows, notícias e programas infantis ficam de fora.
settings_discover_import_row_limit|Você já tem %1$d listas importadas. Remova uma primeiro.
settings_discover_mdblist_no_static_lists|Você ainda não tem listas estáticas. Crie uma abaixo.
settings_discover_mdblist_not_connected|Conecte primeiro o MDBList em Acompanhamento. A publicação exige sua chave de API.
settings_discover_mdblist_publish_description|Adiciona os títulos de uma linha a uma das suas listas estáticas do MDBList, para que AIOMetadata, BingeCat e outros serviços possam lê-la como um catálogo comum.
settings_games_missing_credentials|Adicione as duas credenciais do seu aplicativo Twitch para pesquisar no IGDB e buscar capas.
settings_homescreen_tv_mode_description|Preenche a tela inicial com o destaque e exibe uma linha de catálogo por vez. Navegue verticalmente para mudar de linha.
settings_integrations_discord_description|Exibe o que você está assistindo no Nuvio em seu perfil do Discord
settings_lights_govee_devices_idle|Carregue as luzes da sua conta Govee e escolha quais deseja controlar
settings_local_library_intro|Adicione pastas neste PC para incluir seus filmes e séries na Biblioteca. O Nuvio associa os títulos ao TMDB para registrar o progresso de reprodução; corrija manualmente os que não forem identificados.
settings_mdb_section_library_lists_description|Escolha quais listas do MDBList aparecem na Biblioteca. As ocultas não são baixadas. Sua lista de títulos para assistir sempre aparece.
settings_playback_desktop_audio_passthrough_desc|Envia áudio comprimido (AC3, DTS, E-AC3, TrueHD, DTS-HD) sem alterações a um receiver AV por HDMI ou S/PDIF. Deixe desativado se não tiver receiver ou se uma fonte não iniciar.
settings_playback_desktop_hdr_mode_description|Controla como o conteúdo HDR é tratado na sua tela.
settings_playback_desktop_inverse_tone_mapping_peak_desc|Controla o brilho das áreas mais claras. Um valor próximo ao pico HDR da sua tela é um bom ponto de partida; valores menores ficam mais próximos do SDR original.
settings_playback_desktop_seek_thumbnails_desc|Exibe prévias de quadros ao passar o mouse pela linha do tempo. Apenas local mostra prévias de arquivos neste PC ou na sua rede, evitando limites de solicitações Debrid. Local + Seekr acrescenta miniaturas do Seekr. Fica desativado no perfil de conexão limitada.
settings_playback_hero_tv_trailer_fullscreen_description|Reproduz o trailer em tela cheia em vez de dentro do destaque. Pressione T, Esc ou mova o foco para sair.
settings_playback_manual_next_episode_description|Nunca seleciona automaticamente a fonte do próximo episódio. Ao terminar, aguarda no cartão do próximo episódio; clique nele para abrir a lista de fontes. Substitui o modo maratona.
settings_playback_prefetch_resolve_links_description|Estende a preparação de links às buscas em segundo plano: também resolve o link Debrid do melhor resultado, para iniciar a reprodução sem esperar pelo provedor
settings_playback_skip_anime_filler_description|Ao reproduzir o próximo episódio de um anime, pula os episódios que o AnimeFillerList classifica como filler. Episódios mistos de cânone e filler continuam sendo reproduzidos.
settings_playback_skip_auto_accept_any_description|Também pula automaticamente aberturas e recapitulações com base nos tempos informados pela comunidade e pelas APIs, cuja precisão varia conforme a fonte.
settings_playback_skip_auto_accept_chapters_description|Pula automaticamente aberturas e recapitulações marcadas nos capítulos do próprio arquivo. Encerramentos sempre aguardam o acionamento do botão.
settings_playback_skip_auto_accept_outros|Pular também os encerramentos automaticamente
settings_playback_skip_auto_accept_outros_description|Encerramentos são pulados como as aberturas, usando as mesmas fontes. Quando não há nada depois do encerramento, pular termina o episódio e avança, como se o botão fosse pressionado.
settings_playback_skip_movie_credits_to_post_credits|Pular créditos do filme até as cenas pós-créditos
settings_playback_skip_movie_credits_to_post_credits_description|Quando um filme tem uma cena pós-créditos, pula automaticamente os créditos até ela. Os créditos que seguem até o fim ainda aguardam o acionamento do botão.
settings_playback_skipdb_api_key_description|Necessária para enviar dados ao SkipDB. Uma chave da sua conta SkipDB também permite votar e permanece válida após reinstalações; uma chave criada aqui não exige conta, mas não permite votar.
settings_playback_stream_failover_timeout_description|Quanto tempo aguardar o início de uma fonte antes de tentar a próxima.
settings_playback_subtitle_track_kind_forced_description|Prefere legendas forçadas no idioma escolhido, usando legendas comuns se não estiverem disponíveis.
settings_playback_subtitle_track_kind_sdh_description|Prefere legendas SDH, CC, HI ou HOH no idioma escolhido, usando legendas comuns se não estiverem disponíveis.
settings_poster_watchlist_badge_description|Marca com um ícone os pôsteres dos títulos salvos na biblioteca. Não é exibido nos títulos já marcados como assistidos.
settings_qualicache_missing_server|Primeiro, adicione o endereço do seu servidor QualiCache abaixo.
settings_shortcuts_reset_player|Restaurar todos os atalhos padrão do player
settings_simkl_daily_visit|Abrir SIMKL na inicialização
settings_simkl_daily_visit_desc|Abre o SIMKL no navegador padrão na primeira vez que o Nuvio inicia a cada dia.
settings_stream_scoring_question_language_caption|Qual a importância de o áudio corresponder ao seu idioma preferido (definido em Reprodução).
settings_stream_scoring_question_three_d_caption|Você possui equipamento para exibir conteúdo 3D? Se não, os lançamentos 3D ficam no final da lista.
settings_sync_description|Escolha quais configurações compatíveis este computador pode ler e gravar no perfil Nuvio. Novas opções ficam desativadas por padrão.
settings_tmdb_hero_artwork_description|Aplica-se apenas ao destaque da Pesquisa e da Biblioteca. A tela inicial sempre usa as imagens do próprio addon de metadados.
settings_what_plays_pick_by_desc|A ordem de prioridade reproduz a primeira fonte pronta do addon mais bem posicionado em Prioridade das fontes. A melhor pontuação classifica as fontes pelo perfil de pontuação; a prioridade serve apenas para desempatar.
setup_wizard_posters_subtitle|Tamanho e formato dos cartões em todas as linhas. Navegue pela tela inicial para ver as mudanças.
shortcut_player_skip_interval|Pular abertura ou encerramento, reproduzir o próximo episódio ou enviar tempos ao SkipDB (conforme o que estiver na tela)
streams_browser_download_failed|Não foi possível abrir o download no navegador.
streams_download_pack_inspecting|Abrindo este pacote no seu serviço Debrid…
updates_message_portable_ready|A atualização portátil foi baixada. Abra o arquivo, feche o Nuvio e extraia o conteúdo sobre a pasta existente do Nuvio.
usenet_indexer_fallback_description|Pula indexadores de menor prioridade quando um de maior prioridade encontra um lançamento que atinge a pontuação mínima abaixo (requer Pontuação de fontes; caso contrário, qualquer lançamento restante interrompe a busca alternativa).
usenet_user_agent_description|Define como pesquisas e downloads de NZB se identificam nos indexadores. Genérico envia o valor padrão da biblioteca HTTP, sem o nome do aplicativo. Confira as regras do indexador antes de alterá-lo.
"""
edits=dict(line.split('|',1) for line in raw.splitlines())
# Fix grammar patterns introduced by earlier drafts, without touching proper names or format strings.
for k,(_,n) in br.items():
 if k[0]!='string' or list(n) or not n.text or k[1] in edits:continue
 s=n.text
 for a,b in [('no sua tela','na sua tela'),('do sua tela','da sua tela'),('na padrão','no padrão'),('Já você tem','Você já tem'),('Ainda não você tem','Você ainda não tem'),('do último inicialização','da última inicialização'),('ao próximo fonte','à próxima fonte'),('a fonte próximo','a próxima fonte'),('episódio próximo','próximo episódio'),('género','gênero'),('géneros','gêneros'),('espaço em disco para pósteres','espaço em disco para pôsteres')]:
  s=s.replace(a,b)
 if s!=n.text:edits[k[1]]=s
groups=collections.defaultdict(dict)
for name,s in edits.items():
 k=('string',name);assert k in br,k
 file,n=br[k];nn=copy.deepcopy(n);nn.text=s
 assert valid(en[k][1],nn),name
 groups[file][k]=nn
for f,patch in groups.items():
 p=RES/'values-pt-rBR'/f;root=E.parse(p).getroot()
 for i,n in enumerate(root):
  k=(n.tag,n.get('name'))
  if k in patch:root[i]=patch[k]
 E.indent(root,space='    ');p.write_bytes(E.tostring(root,encoding='utf-8')+b'\n')
assert validate()
q=list(csv.DictReader((D/'review-queue-ml03.csv').open(encoding='utf-8-sig')))
new=read('values-pt-rBR')
for row in q:
 k=(row['type'],row['key'])
 if k[0]=='string' and k[1] in edits:
  row['pt_br_candidate']=E.tostring(new[k][1],encoding='unicode').strip()
  row['review_status']='targeted_context_correction'
with (D/'review-queue-ml03.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(q[0]));w.writeheader();w.writerows(q)
r={'context_corrections_and_grammar':len(edits),'review_status':dict(collections.Counter(x['review_status'] for x in q)),'structure':'PASS','full_context_review':'PENDING'}
(D/'ml03-context-audit.json').write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
print(json.dumps(r,indent=2))
