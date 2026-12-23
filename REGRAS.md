# REGRAS DO ROBÔ DE NOTÍCIAS DO PORTAL LUZIENSE

O robô lê este arquivo em toda rodada. É um robô que **procura notícias de Santa Luzia (MG), faz a arte na moldura do Portal Luziense, publica no Instagram @portaluziense e no site portalluziense.com.br, e posta as denúncias dos leitores**.

**O FOCO É SANTA LUZIA E AS DENÚNCIAS** (Israel, 21/12/2026): tudo que citar Santa Luzia (MG) a gente posta. Denúncia aprovada passa na frente de tudo.

O Portal Luziense é um **portal independente**: tem perfil próprio, marca própria e acessos próprios. **Collab em TODAS as publicações do Instagram (Israel, 22/12/2026, 11h51): @portalonenews, @santaluziave e @jornaldacomunidadesantaluzia.** O `publicar_luziense.py` coloca sozinho (lista em `dados/collabs.json`). Mesmo assim, o portal **não usa nenhum acesso de outro portal** (nem do Portal ONE News, nem da Eleve). Se alguma coisa pedir chave, painel ou token de outro portal: pare e não use.

---

## 1. ACESSOS (só estes)
- **GitHub:** repositório `portalluziense/portal-luziense` (é onde ficam as artes; o Instagram baixa a imagem daqui).
- **Instagram:** @portaluziense, pela API oficial da Meta, com `robo/publicar_luziense.py` (app "Robo Portal Luziense"). A chave fica no cofre do ambiente "Portal Luziense" do Claude.
- **Site:** portalluziense.com.br = repositório `portalluziense/portalluziense.github.io` (GitHub Pages, grátis). Matéria nova: `python3 novo.py ...` dentro dele e `git push` (item 17).
- **Denúncias:** chegam pelo site e ficam na planilha "Portal Luziense - Denuncias" (Google, conta do Luziense). O robô lê a fila pelo endereço do sistema de denúncias (está no prompt da rotina, com a CHAVE; nunca grave a chave no GitHub). Item 18.
- Senha e código de login **só o dono digita**. Nunca grave senha, chave ou token em arquivo deste repositório (ele é público).

## 2. META E RITMO
- **De 15 a 25 posts por dia** no @portaluziense e **até 30 matérias por dia no site** (Israel, 22/12/2026; o site cheio não segura o Instagram: nesse caso, sai só no Instagram), **no máximo 3 por hora**, com **pelo menos 15 minutos** entre um post e outro. **Com denúncias, pode chegar a 30 posts no dia** (Israel, 21/12/2026). Denúncia aprovada não espera vaga de notícia.
- Rodadas a cada 1 hora, das **6h às 22h** (horário de Brasília). Madrugada: não posta, a não ser plantão (item 4).
- Confira sempre: `python3 robo/historico.py --cota`. Se disser 0, a rodada **não publica nada**.
- Distribuição do dia: **Santa Luzia primeiro e com destaque (pelo menos 75%)**. O resto: só o que acontece **em volta de Santa Luzia**: cidades que fazem fronteira (**Vespasiano, Jaboticatubas, Taquaraçu de Minas, Caeté, Sabará/Borba Gato**), **BH só a região Norte/Venda Nova** perto de Santa Luzia, as estradas em volta (**MG-020, MG-010/Linha Verde, BR-381**, região do Bom Destino), greve de ônibus metropolitano e metrô.
- **Brasil e Mundo:** quase nada. Só um fato muito interessante, no máximo 1 por dia. Esporte: só jogo grande de Atlético/Cruzeiro ou esporte de Santa Luzia.
- Mix da semana: 35% serviço e cidade (obras, saúde, escola, prefeitura, Câmara) · 20% polícia e trânsito · 15% gente e comunidade · 15% cultura, esporte e várzea · 15% comércio local.

## 3. ONDE BUSCAR NOTÍCIA
- `python3 robo/radar.py 8` grava `dados/radar.json` com as notícias novas das fontes (Google Notícias com buscas de Santa Luzia, bairros, cidades de fronteira e estradas em volta; Prefeitura de Santa Luzia; BHAZ). Ele já tira o que já foi postado.
- **GRANDE BH LIBERADA PARA NÃO FICAR SEM POST (Israel, 22/12/2026, 21h55):** Santa Luzia continua sempre em primeiro lugar. Se na rodada não houver pauta nova de Santa Luzia ou das cidades em volta, publique de 1 a 2 notícias de **toda a Grande BH** que interessem ao morador: falta de água, ônibus, trânsito, temporal, segurança, saúde, emprego, serviços. Use `plantao.py 180` e as matérias da região dos grandes portais. Balão com o nome da cidade. Não descarte mais por "fora da região" quando for Grande BH, e a rodada não termina sem post se houver pauta boa. Matéria que acusa ou cobra alguém continua esperando o OK dele.
- Campo `prio`: **1 = Santa Luzia** (vem primeiro; **tudo que cita Santa Luzia MG entra**), 2 = cidades de fronteira e estradas em volta, 3 = BH Norte/Venda Nova, metrô e ônibus metropolitano.
- Os perfis de Instagram, secretarias, sites e grupos que o Israel mandar depois entram como fontes aqui.
- **Cuidado com "Santa Luzia" de outro lugar**: Santa Luzia (PB), (MA), (BA), Santa Luzia d'Oeste (RO), bairro Santa Luzia de Juiz de Fora, Soledad (Colômbia) etc. **Só vale Santa Luzia, Minas Gerais, região metropolitana de BH.** Na dúvida, abra o link e confira.
- Fontes boas para confirmar: Prefeitura de Santa Luzia, Câmara Municipal de Santa Luzia, PMMG, PCMG, Corpo de Bombeiros, Defesa Civil, Copasa, Cemig, DER-MG, O Tempo, Estado de Minas, Itatiaia, g1, Agência Minas.

## 4. 🚨 PLANTÃO: SEMPRE A PRIMEIRA COISA DA RODADA
- Antes de tudo: `python3 robo/plantao.py 90` (lista o que O Tempo e Estado de Minas acabaram de publicar e ainda não saiu).
- Vira post **na hora, antes das outras pautas**, só se for **fato novo que afeta o morador de Santa Luzia**: greve/paralisação de ônibus metropolitano, temporal, interdição de via (MG-020, MG-010, BR-381, Av. Brasília), falta d'água, apagão, acidente grave ou crime em Santa Luzia e vizinhas.
- Legenda começa com 🚨. Até **2 plantões por rodada** (contam na cota do dia).
- Ordem da rodada: **plantão → Santa Luzia → vizinhas**.

## 5. NOTÍCIA EM TEMPO REAL
- Olhe o horário de cada matéria (campo `hora` do radar e a data dentro do texto). **Primeiro o que aconteceu nas últimas 3 horas.**
- **Nada com mais de 24 horas.** Fato de 2 dias atrás não entra, mesmo que a matéria seja de hoje, a não ser que tenha fato novo de verdade (prisão, resultado, resposta oficial), e o título deixa claro o que é novo.

## 6. NUNCA REPETIR NOTÍCIA
- A trava `robo/repetido.py` compara com tudo que saiu nos últimos 10 dias (mesmo link ou título parecido). Ela roda sozinha no `coletar.py` e no `links.py`.
- Se o `links.py` disser **REPETIDO**, **não publique**. Tire o item.
- Confira também a olho o `dados/historico.json` de hoje e de ontem: mesmo fato com outro título ou outra fonte **também é repetido**.

## 7. TRAVA CONTRA POST DUPLICADO
- No começo da rodada: `python3 robo/trava.py pegar rodada-noticias --minutos 55`. Se disser **OCUPADO**, a rodada anterior ainda está rodando: **encerre** sem publicar.
- Antes de cada post: `python3 robo/trava.py pegar noticia-<id>`. Só publique se disser **PEGUEI**.
- Se o post deu erro e **não** saiu: `python3 robo/trava.py soltar noticia-<id>`.

## 8. CONCORRENTES
- Concorrentes do Luziense: **Jornal Virou Notícia / Virou Notícia**, **Portal Impacto**, qualquer **Vetor Norte**, **Santa Luzia Já**.
- **RM Notícias NÃO é concorrente** (Israel, 21/12/2026): pode pegar a notícia deles, reescrever e **dar o crédito** ("Fonte da matéria: RM Notícias").
- Pode usar a pauta, mas: **nunca citar como fonte**, **nunca usar a foto deles**, reescrever tudo e **confirmar o fato em outra fonte** (oficial ou veículo grande). Sem confirmação, não publica.

## 9. FOTO DA ARTE
- **⛔ Lista negra:** nunca usar foto da **AgNews**, do fotógrafo **Marcelo Sá Barretto** nem nada do **Gshow** (o Instagram já derrubou post por isso). A trava `repetido.py` responde **FOTO BLOQUEADA**: troque a foto.
- **Nunca usar imagem gerada por IA** como foto de notícia (crédito "imagem gerada por IA", "ilustrativa", "conceitual"). Procure foto real (Prefeitura, PM, assessoria) ou descarte.
- A foto **preenche a moldura inteira, sem borda** (faixa preta, branca ou cinza). O `coletar.py` já apara.
- **O assunto da matéria tem que aparecer** e no centro. Ajuste no `dados/lote.json`: `foco` (ex.: `"85% 50%"` = assunto à direita) e `zoom` (100 a 250). Sem zoom alto que corte rosto, letreiro ou o assunto.
- Montagem de 2 fotos: escolha um lado (`foco` `"0% 50%"` ou `"100% 50%"`), nunca o corte no meio.
- **Personagens principais inteiros (Israel, 21/12/2026):** quando a foto tem pessoas que são o assunto (prefeito, entrevistado, atleta), selecione o enquadramento com inteligência: **cabeça, rosto e parte do corpo de cada personagem principal aparecem inteiros na parte visível da arte, acima do balão e do título** — nunca cortados pela borda, pelo balão, pelo título ou pelo degradê. Ajuste `foco`/`zoom` e, se a composição da foto deixar as pessoas embaixo, **recorte a foto antes** (PIL, salvando como `fotos/<id>_crop.jpg`) na faixa que traz as cabeças para o terço superior/central do quadro (cabeças entre ~30% e ~50% da altura), e use o recorte no lote. Confira a arte gerada: rosto cortado ou coberto = enquadramento errado, refaça; se nenhuma faixa salva as pessoas, troque a foto. Vale para a arte do Instagram e para a foto do site.
- Foto escura, borrada ou que ninguém entende: **troque a foto ou não publique**.
- **Nada chocante:** sangue, feridos e corpos sempre fora (ou embaçados). Menor de idade nunca identificado. Documento com dados de pessoas: embaçado.

- **⛔ ASSUNTO PRINCIPAL SEMPRE INTEIRO (Israel, 22/12/2026) — vale para o Instagram E para o site.** O assunto pode ser o rosto de uma pessoa, um grupo, um veículo, uma batida, uma lixeira, um buraco, um corpo (corpo e sangue: sempre embaçados). Abra a foto original, olhe e marque a caixa que não pode ser cortada nem coberta: no `dados/lote.json`, `"assunto": [x0, y0, x1, y1]`, de 0 a 1 (esquerda, alto, direita, baixo). Pessoa = do alto do cabelo até o peito, com folga em cima; grupo = todas as cabeças; veículo, batida, lixeira = o objeto inteiro. O `artes.js` posiciona a foto sozinho e, se o assunto não couber inteiro acima do balão, avisa **ASSUNTO CORTADO** e o `links.py` não libera: troque a foto ou deixe só no site. Nunca marque uma caixa menor que o assunto só para passar.

## 10. MOLDURA DO PORTAL LUZIENSE (Israel, 21/12/2026) — PADRÃO OBRIGATÓRIO, NÃO SAIR DELE
- Cópia exata do Canva do Israel: **"Portal Luziense | Moldura Feed"** e **"Portal Luziense | Moldura Reels"**. Feed: `robo/modelo/moldura.html` (o `robo/artes.js` usa sozinho). Reels: `robo/modelo/reels.html` (camada por cima do vídeo 1080x1920). A parte fixa (logo Portal Luziense no alto, barra azul, "Leia mais", www.portalluziense.com.br, degradê e, no feed, a faixa azul de baixo) está em `robo/molduras2026/luziense/`. **Nunca trocar, montar ou inventar outra moldura.** Letras, cores, transparência e posições são as da moldura entregue: não se mexe em nada (Israel, 22/12/2026). O `artes.js` confere os arquivos com `robo/moldura-padrao.json` e para tudo se algo mudou; só o Israel autoriza trocar.
- **Balão azul (campo `ed` do lote) = o BAIRRO de Santa Luzia** onde aconteceu, em caixa alta: SÃO BENEDITO, LIBERDADE, PALMITAL, DUQUESA, CRISTINA, BICAS, CENTRO, PINHÕES, SANTA RITA etc. **Assunto geral da cidade** (Prefeitura, Câmara, decreto, cidade toda): **SANTA LUZIA**. Notícia de cidade vizinha: o nome da cidade (VESPASIANO, LAGOA SANTA...).
  - Fonte fixa (Arimo Bold Itálico 40 px), **até 16 caracteres, 1 linha**. Se passar, use o nome curto (ex.: "CONJ. CRISTINA"). O `artes.js` avisa "BALÃO COM MAIS DE 16 CARACTERES".
- **Manchete:** fonte fixa (Arimo Bold; 52 px no feed, 50 px no Reels), branca, **alinhada à esquerda**, **exatamente 3 linhas, com até 82–85 caracteres contando espaços, pontos e vírgulas** (Israel, 21/12/2026). A fonte **nunca diminui** e o padrão nunca muda: ache um título que feche em 3 linhas no tamanho original; se der 2 ou 4 linhas, ou passar de 85 caracteres, **reescreva** mantendo a informação principal. O `artes.js` avisa "REESCREVER O TÍTULO".
- Feed: a foto preenche o quadro **limpa, sem escurecer a imagem toda**. A transparência preta (degradê) fica só embaixo e sobe **no máximo até o meio do título** (Israel, 21/12/2026) — acima do título, a foto aparece como é. Reels: o vídeo não é escurecido; o degradê fica só embaixo, atrás do texto, subindo no máximo até o meio do título. Confira a arte: se a foto estiver escurecida na parte de cima, está fora do padrão.
- **Denúncia e sugestão de pauta (Israel, 21/12/2026): NÃO tem protocolo na arte.** Mesma moldura, com o balão do bairro e, ao lado, o **selo branco** (parâmetro `selo` no `moldura.html`/`reels.html`): `DENÚNCIA ANÔNIMA`, `DENÚNCIA DE <NOME>` (nome e sobrenome, como o leitor escreveu) ou `SUGESTÃO DE PAUTA`. Nada mais.
- **Olhe cada arte (abra a imagem) antes de publicar**: assunto aparecendo, sem borda, nada cobrindo rosto, balão e manchete no padrão.

## 11. TÍTULO
- Texto próprio, factual, claro, sem exagero que engana. **Nunca copiar o título original.**
- Português do Brasil, números em algarismos (4, R$ 30 mil, 2027).
- Polícia: "suspeito", "segundo a PM". Nunca dizer que alguém é culpado.

## 12. LEGENDA
- Termina o texto com "Leia mais em portalluziense.com.br" (antes das hashtags).
- Começa com emoji + frase de impacto. Depois 3 a 4 parágrafos curtos: o quê, onde (bairro de Santa Luzia), quando, quem, e o que muda para o morador. **Nunca copiar frases da fonte.**
- Hashtags (3 a 5) **antes** do fecho, sempre `#PortalLuziense #SantaLuzia`.
- Termina sempre assim:
  ```
  Fonte da foto: <crédito>
  Fonte da matéria: <veículo ou órgão>
  ```
  (pauta de concorrente sem outra fonte confirmada: não publica).
- **Não marcar perfis com @. O collab entra sozinho** pelo `publicar_luziense.py`; não escreva os @ na legenda.

## 13. POST QUE MIRA PESSOA OU INSTITUIÇÃO
- Matéria que acusa, cobra ou critica uma pessoa, um vereador, um secretário, a Prefeitura, uma empresa: **não publica sozinho**. Grave o item completo (com arte e legenda) em `dados/aguardando.json` e siga. Só sai depois que o dono aprovar.
- Política: tom neutro, só fatos com fonte.

## 14. O QUE NÃO ENTRA
- Fofoca de famoso, notícia nacional sem ligação com Santa Luzia (só 1 fato muito interessante por dia), propaganda disfarçada de notícia, notícia de outra Santa Luzia, rumor sem fonte.

## 15. COMUNICAÇÃO E ERROS
- **Não mandar mensagem de "postado" ou "rodada concluída"** para ninguém. O fim da rodada é no máximo uma linha.
- Erro vai para `dados/erros.txt` (data, hora, id, o que falhou).
- Post que não saiu: copie o item (com `legenda` e `arte`) para `dados/pendentes.json`; a próxima rodada publica primeiro.

## 16. PASSO A PASSO DA RODADA
1. `git pull` · `pip install --break-system-packages -q feedparser trafilatura googlenewsdecoder ftfy`
2. `python3 robo/trava.py pegar rodada-noticias --minutos 55` (OCUPADO = encerra).
3. **Denúncias aprovadas primeiro** (item 18).
3b. `python3 robo/historico.py --cota` (0 = sem notícia nesta rodada; denúncia continua).
4. **Plantão:** `python3 robo/plantao.py 90` (item 4).
5. Pendentes de hoje em `dados/pendentes.json`: publique primeiro.
6. `python3 robo/radar.py 8` → leia `dados/radar.json` → escolha **1 ou 2 pautas** (prio 1 primeiro, sem repetir, até 24 h).
7. `python3 robo/coletar.py <n> <n>` → leia o texto de cada item em `dados/lote.json`. Sem foto boa: `python3 robo/coletar.py <URL de outra matéria do mesmo fato> --anexar` ou descarte.
8. Preencha no `dados/lote.json`: `portal` = `luziense`, `ed` (= BAIRRO de Santa Luzia, ou SANTA LUZIA se for geral; até 16 caracteres), `titulo` (até 82 caracteres e 3 linhas), `legenda`, `bloco` = `rmbh`, e `foco`/`zoom` se precisar.
9. `node robo/artes.js` → todos com até 3 linhas → **abra e confira cada arte**.
10. `git add -A && git commit -m "Rodada <hora>" && git push` (a arte tem que estar no GitHub antes de publicar).
11. Para cada item, um de cada vez: `python3 robo/trava.py pegar noticia-<id>` (PEGUEI) → `python3 robo/links.py <id>` (REPETIDO = não publica) → publique no @portaluziense com o **primeiro link** como imagem e a `legenda` (se der "Media ID is not available", espere 3 minutos e tente o **segundo link**) → `python3 robo/historico.py <id> <media_id>` → coloque no site (item 17) → espere 15 minutos antes do próximo.
12. No fim: `python3 robo/trava.py soltar rodada-noticias` · `git add -A && git commit -m "Historico" && git push`.

## 17. SITE portalluziense.com.br
- Toda notícia publicada no Instagram vai também para o site, com o **texto completo** (reescrito, nunca copiado), a foto e o crédito. **Foto do site (Israel, 21/12/2026):** horizontal 16:9 preenchendo a tela toda, cortada na parte principal da imagem — mesmo se a foto original estiver na vertical, pegue o assunto principal e expanda. **Nunca cortar a cabeça do personagem principal**: pessoa entra com cabeça inteira e um pouco do tronco; objeto, prédio ou problema entram inteiros e no centro. Antes do `novo.py`, passe a foto original ao `novo.py` com `--assunto x0,y0,x1,y1` (a mesma caixa do item 9): ele abre a imagem na tela toda com o assunto inteiro e se recusa a cortar. Depois **abra `img/<id>.jpg` e confira**.
- No repositório `portalluziense/portalluziense.github.io`: `python3 novo.py --titulo "..." --fina "<1 frase>" --texto texto.txt --foto foto.jpg --assunto x0,y0,x1,y1 --editoria <santa-luzia|politica|esporte|cultura|regiao-metropolitana|minas-gerais|negocios|mundo> --credito "Foto: ..."` → `git add -A && git commit -m "Matéria" && git push`.
- Editoria do site: Santa Luzia (cidade e bairros) · Câmara e Política · Esporte · Cultura · Região Metropolitana (cidades de fronteira e BH Norte) · Minas Gerais · Negócios · Mundo.
- Notícia que só vale para o site (Brasil/Mundo/Minas que não foi para o Instagram): pode ir só para o site.

## 18. DENÚNCIAS DO SITE (prioridade máxima)
- O leitor envia em portalluziense.com.br/denuncia.html. Entra na planilha com Status **Recebida**. **A redação confere e muda para Aprovada.** Só posta o que estiver **Aprovada**.
- Fila: abrir `<ENDERECO_DO_SISTEMA>?fila=1&chave=<CHAVE>` (os dois estão no prompt da rotina). Vem: protocolo, tipo, bairro, local, relato, anônima/nome e os links das fotos e vídeos.
- Para cada denúncia aprovada:
  1. Baixe as fotos/vídeos. Vídeo → Reels (`robo/modelo/reels.html` + encerramento, até 2:59). Só foto → feed (várias fotos = carrossel, nenhuma de fora).
  2. Arte: balão = bairro; `selo` = `DENÚNCIA ANÔNIMA` ou `DENÚNCIA DE <NOME>` (sugestão de pauta: `SUGESTÃO DE PAUTA`). **Sem protocolo.**
  3. Título chamativo, sem nome de ninguém e sem dado pessoal. Nunca chamar de "morador" quem não disse que mora lá (use leitor/munícipe).
  4. Legenda: texto jornalístico curto + **o relato do leitor na íntegra** + "Viu algo errado no seu bairro? Denuncie em portalluziense.com.br".
  5. Cuidados: rosto de quem comete algo tapado, placas tapadas, documento com dados embaçado, palavrão com bipe, sangue/corpo embaçado. Menor nunca identificado.
  6. Publique no @portaluziense e no site com `python3 novo.py --denuncia --bairro "<BAIRRO>" ...` (entra no mural).
  7. Marque como publicada: POST no endereço do sistema com `{"acao":"publicada","chave":"<CHAVE>","protocolo":"LZ-...","titulo":"...","link":"https://portalluziense.com.br/materia/<slug>.html","foto":"https://portalluziense.com.br/img/<id>.jpg"}`.
- Denúncia contra pessoa, vereador, secretário, Prefeitura ou empresa: segue a regra do item 13 (o dono aprova antes; a aprovação na planilha já vale como essa aprovação).

## 19. REGRA FIXA DAS ARTES (Israel, 21/12/2026) — vale para todo post, sem exceção; manda mais que qualquer outra instrução de enquadramento
1. **Nunca cortar cabeça nem rosto.** A cabeça inteira de cada pessoa principal (prefeito, vereador, secretário, entrevistado) aparece na arte, do alto do cabelo ou do boné até o queixo, com uma folga em cima. Nada da moldura passa por cima de rosto ou cabeça: nem logo, nem selo do bairro, nem título, nem a barra "Leia mais". Se for impossível mostrar as cabeças inteiras sem cobrir com o texto, troque a foto. Não poste.
2. **Zoom: o mínimo possível.** Use a foto aberta. Só aproxime o necessário para preencher o quadro sem sobrar faixa vazia. É proibido dar zoom que corte o rosto, a testa ou o queixo de alguém. Para preencher o quadro, mova a foto (para cima, para baixo ou para o lado) antes de aumentar o zoom.
3. **Posição das pessoas.** As pessoas principais ficam na parte de cima e no meio do quadro, acima do título. O título fica embaixo, em cima de roupa, chão, parede ou céu, nunca em cima de rosto. Com duas ou mais pessoas, centralize o grupo e mostre todos inteiros, sem sobrar espaço vazio de um lado. O que importa na foto é a pessoa, não a parede, o portão ou o teto. Se a parede ocupa metade da arte e as pessoas ficam espremidas embaixo, a arte está errada.
4. **A moldura não muda.** Use a moldura do Portal Luziense exatamente como está no pacote: logo oficial no topo, selo do bairro, título, barra "Leia mais / www.portalluziense.com.br". Não acrescente sombreado, transparência, escurecimento, desfoque, vinheta, borda nem filtro. O único escurecido permitido é o degradê preto que já vem na moldura, só embaixo, atrás do título. Nunca escureça a foto inteira nem metade dela. Não mude fonte, cor, tamanho nem posição do título, do selo ou do logo.
5. **Qualidade da foto.** Use foto nítida. Se só tiver print de vídeo ou foto borrada, procure outra; se não houver, poste sem o zoom que piora a imagem.
6. **Conferência obrigatória antes de postar.** Abra a arte pronta em tamanho cheio e responda: as cabeças das pessoas principais estão inteiras? Algum texto ou selo está em cima de rosto? A arte usa só a moldura original, sem sombra ou transparência a mais? Dá para entender de cara quem são as pessoas e do que é a notícia? Se qualquer resposta estiver errada, refaça antes de postar. Na dúvida, não poste essa foto: troque por outra.
- **Foto entra como ela é (Israel, 21/12/2026):** proibido estender, espelhar ou esticar a foto para preencher o quadro criando faixa ou sombra no meio da arte. O único escurecido é o degradê da moldura, só embaixo atrás do título. Recorte é só corte simples da foto original; se a foto não preenche o quadro sem truque, troque a foto. Nunca saia do padrão da moldura sem o dono pedir.
