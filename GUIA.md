# GUIA do BLACK SUN 777
Canal: @blacksunstudio777 no YouTube e TikTok (Zernio 6b354c8f769faebe01709fba). Tudo publicado em ingles.
INSTAGRAM: em 30/12/2026 ele mandou tirar do Zernio para economizar. O perfil continua no ar, mas NAO publicar la, nao reconectar e nao citar nos textos, a menos que ele peca.

## Identidade
- Terror sci-fi: o medo vem da realidade falhando (tempo quebrado, copias, sinais, simulacoes). Nada de fantasma, porta ou camera: isso e do The 13th Die, que e outro canal.
- Fio condutor: o sol negro aparece em todo filme. Cada historia e completa, final surpreendente.
- Cores: preto, cinza metalico, prata. Slogan: Reality is not what it seems.

## Tom (exigencia dele em 30/12/2026)
- NADA INFANTIL. Suspense psicologico adulto: culpa, luto, casamento, identidade, solidao. Atuacao contida, rostos reais, luz de cinema.
- Nada de monstro, susto bobo, frase de efeito obvia, narrador explicando nem moral no fim. O que assusta e o que nao se explica.
- Cada filme: uma pergunta nos 2 primeiros segundos, uma mentira que o publico percebe antes do personagem e um final que obriga a rever.
- A palavra "again" aparece em todo filme a partir do 02: e a pista da temporada.

## Temporadas (aprovado por ele em 30/12/2026)
- 7 episodios por temporada, um por sexta. Temporada 1, "The Eye", termina em 12/02/2027. Playlist no YouTube com o mesmo nome: publicar.txt "playlist NN" depois de cada filme.
- Enredo da temporada 1 APROVADO por ele em 30/12/2026. O enredo completo e o final NAO ficam aqui, porque este repositorio e publico: estao na tarefa programada de segunda. Nunca escrever o final em arquivo, log ou texto publicado.

## Regras do dono (King Bale)
- Nada publicado sem ele aprovar o filme. Nenhuma compra sem ele autorizar. Dizer o custo antes de gastar.
- Trilha no ElevenMusic, nunca Suno. Cenas em movimento, nunca fotos paradas. Eclipse final em 3D (Three.js).
- Textos nao falam de IA. A marcacao da plataforma fica ligada (YouTube containsSyntheticMedia, TikTok videoMadeWithAi).

## Producao (filme de 30 s, custo do 01: 182 creditos vidIQ + 1 ElevenMusic)
- Cenas: vidiq_generate_video, minimax-h3, 768p, draft false, 9:16, scenes, voiceover off_not_suited, captions off.
- VOZES (padrao aprovado por ele em 30/12/2026, "teste D" do 7:77): suspense e horror com VOZ CHEIA, grave e tensa. NUNCA sussurro (ele recusou). Nada de voz acolhedora (nao usar mais Sarah, nem Bill sem tratamento).
  - vidiq_voiceover_generate com dialogue, tags como [grave, tense, full voice], [deep, menacing, full voice], [deep, cold, threatening]. Homem = Adam pNInz6obpgDQGcFmaJgB; velho = Bill pqHfZKP75CvOlQylNhV4. Custa 3 a 4 creditos.
  - Tratamento em ferramentas/02/voz.py (funcao make, versao D): tom mais grave por asetrate (homem 0.90, velho 0.84), eco curto e baixo. Nao usar rubberband, sopro nem copias atrasadas: soam como sussurro.
  - Conferir com ferramentas/medir_voz.py: a parte "sonora" de cada fala deve ficar perto de 30% ou mais (sussurro da menos de 20%).
  - MULHER = Matilda XrExE9yKIg1WjnnlVkGX, tom 0.93, tags [fearful, ominous, full voice] (ferramentas/voz_mulher.py). Ele mandou eu escolher e vai ouvir na chamada c01; se reclamar, trocar antes do filme 03.
  - Sem fala com boca visivel. ferramentas/02/tirar_voz.py tira a voz antiga de um filme pronto, se houver o mp3 dela.
- TikTok: arquivo proprio videos/NN/tiktok.mp4, sem o grave fundo (passa-altas 75 Hz) e um pouco mais baixo.
- Montagem: ferramentas/ (eclipse page.html + shot.mjs, imagem build.py, som snd.sh). Legendas em ingles, musica mais baixa sob as vozes, final com logo.
- Conferir sempre os quadros: relogios e textos na cena, cena clara demais, ordem da historia.

## Publicacao
- videos/NN/filme.mp4 + video.json. YouTube: publicar.txt "NN AAAA-MM-DDTHH:MM" ou "NN publico"; gravar o id no video.json.
- TikTok: create_post no Zernio com a URL raw.githubusercontent.com do filme, externalId black-sun-777-NN, opcoes iguais ao post black-sun-777-01 (publico, comentarios ligados, dueto e costura desligados).
- Banner e bio do YouTube: canal.txt "configurar". Comentarios: workflow comentarios.

## Ritmo e custo (aprovado por ele em 30/12/2026)
- PLANO ECONOMICO: 1 filme por semana, SEXTA as 20:00, e 3 chamadas curtas por semana, DOMINGO, TERCA e QUINTA as 20:00. YouTube e TikTok no mesmo horario (Brasilia).
- Limite: cerca de 100 creditos vidIQ por filme e 500 por mes. No maximo 3 cenas geradas por filme (as que tem personagem, 4 a 6 s cada, 6 creditos por segundo em 768p). O resto: 3D (ferramentas/page.html) e filmagem real do Pexels (vidiq_find_broll, 1 credito por busca, no maximo 4).
- Chamadas: ZERO credito. Cortes de 10 a 15 s dos filmes prontos, com frase nova na tela e pergunta no fim. Pastas videos/cNN. Cada uma diferente da outra.
- Refazer cena: so depois de avisar o custo. Saldo do vidIQ abaixo de 1000: avisar antes de produzir.
- Ele aprova duas vezes: a historia (antes de gastar) e o filme pronto. As chamadas ele aprova junto, por mensagem. Aprovacoes ate as 20h da vespera.

- Toda descricao leva os canais: no YouTube, o bloco "Follow BLACK SUN 777" com os dois links (YouTube e TikTok); no TikTok, a linha "YouTube and TikTok: @blacksunstudio777" antes das hashtags.

## Situacao
- 01 The Sun Didn't Rise: publicado em 30/12/2026 (YouTube rs1hbHTQjCk).
- c01: APROVADA e agendada no YouTube e no TikTok para domingo 03/01/2027 20:00 (YouTube nl8MJ900LX4, com as vozes novas; o Y01KO-uoOl8 e a versao antiga, privada: nunca publicar; TikTok usa videos/c01/tiktok.mp4; Zernio externalId black-sun-777-c01).
- 02 "7:77": APROVADO e agendado no YouTube e no TikTok para sexta 08/01/2027 20:00 (YouTube BiI-UM4GDbU, com as vozes novas; o hdpBfjuGdEE e a versao antiga, privada e sem agendamento: nunca publicar; Zernio externalId black-sun-777-02, usa videos/02/tiktok.mp4). Gastou 94 creditos vidIQ + 1 ElevenMusic. Nao produzir outro filme para essa sexta.
- Chamadas cortadas do filme 01: ele ainda tem as vozes antigas; trocar as falas (ferramentas/voz_mulher.py) ou usar trecho sem fala.
- Chamadas cortadas do 7:77: usar o filme.mp4 atual, que ja tem as vozes novas.
- FALTAM: chamadas de terca 05/01, quinta 07/01 e domingo 10/01; roteiro do filme 03 para sexta 15/01/2027.
- Proximas ideias: "Last Transmission" (o pedido de socorro e a voz dela, gravada amanha).
- Filmagem do Pexels: creditar o autor na descricao. Montagem economica de exemplo: ferramentas/02 (relogio em codigo, rua real congelada, sol negro 3D no ceu).
