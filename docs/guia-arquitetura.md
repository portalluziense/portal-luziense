# Kit de replicação — como o Portal ONE News funciona e como montar o mesmo num perfil novo

Escrito pelo Claude em 20/12/2026, para o Israel entregar ao Muse. Não tem nenhuma senha, token nem chave. Onde aparece `<CHAVE>`, o valor fica com o Israel.

## O que tem neste ZIP

| Arquivo/pasta | O que é |
|---|---|
| `00-LEIA-PRIMEIRO.md` | Este guia: a arquitetura e o passo a passo para replicar |
| `01-Dossie-operacao-Portal-ONE-News.md` | Como a operação atual roda: robôs, contas, credenciais (só os nomes), erros e emergência |
| `03-prompts-dos-robos.md` | As instruções exatas dos 2 robôs (notícias e denúncias), sem as chaves |
| `04-codigo-e-regras/REGRAS.md` | O livro de regras editoriais e visuais (cerca de 710 linhas, cada regra com data e motivo). **É o arquivo mais importante.** |
| `04-codigo-e-regras/robo/` | Todos os scripts: radar, coleta, artes, site, publicação, denúncias, Reels, travas, anti-duplicado |
| `04-codigo-e-regras/robo/RODADA-DENUNCIAS.md` e `RODADA-RESPOSTAS.md` | Passo a passo das denúncias e do direito de resposta |
| `04-codigo-e-regras/robo/youtube/` | Código do site que manda os Reels para o YouTube Shorts e o TikTok |
| `04-codigo-e-regras/tema/portal-one-2.4.4.zip` | Tema e plugin do WordPress: site, denúncias, API, importação do `site.json`, YouTube e TikTok |
| `04-codigo-e-regras/portal-usa/` | Regras de fontes do Portal USA, uma primeira tentativa de replicar num perfil novo (EUA) |

O vídeo de drone do resumo do dia (33 MB) e as artes e fotos já publicadas ficaram de fora, para o ZIP ficar leve. Eles estão no repositório.

---

## 1. Arquitetura (o desenho todo)

```
                 FONTES                                   CÉREBRO                             SAÍDAS
 RSS, Google News, g1, sitemaps   ──►  tarefas agendadas (Claude) que leem  ──►  Instagram @portalonenews (feed, carrossel, Reels)
 (O Tempo, Estado de Minas),           o REGRAS.md e rodam os scripts             │   collab automática por moldura
 Prefeitura, releases por e-mail       de robo/ num repositório GitHub            ├─► Site WordPress (busca dados/site.json a cada 15 min)
 denúncias do site                                                                ├─► YouTube Shorts e TikTok (pelo plugin do site)
 pedidos do Israel na conversa                                                    └─► registros em dados/ (histórico, travas, erros)
```

**Princípio central:**
- O **repositório GitHub** guarda o código, as regras, as artes geradas e o estado (o que já saiu).
- O **site** puxa as matérias sozinho.
- O **Instagram** recebe pela API oficial da Meta.
- O robô é um agente de IA que lê as regras a cada rodada. Por isso, mudar o comportamento = editar o `REGRAS.md`.

### Peças e para que serve cada uma

| Peça | Arquivo | Função |
|---|---|---|
| Radar de pautas | `robo/radar.py` + `robo/fontes.json` | Lê RSS e Google News e dá nota de prioridade (`prio`: cidade principal primeiro) → `dados/radar.json` |
| Plantão | `robo/plantao.py` | Urgências dos últimos 90 min (greve, temporal, interdição...) pelos sitemaps de notícias |
| Coleta | `robo/coletar.py` | Baixa o texto e a foto da matéria (trafilatura) → `dados/lote.json` |
| Anti-repetido | `robo/repetido.py`, `robo/links.py`, `robo/foto_repetida.py` | Bloqueia link igual, título parecido (10 dias), foto repetida, lista negra de fotos e assuntos proibidos |
| Arte do feed | `robo/artes.js` + `robo/modelo/moldura.html` | Playwright renderiza a moldura HTML (1080x1350) com foto, editoria e título de 3 linhas |
| Colagem | `robo/colagem.py` | Junta 2 fotos e centraliza a pessoa |
| Arte de denúncia | `robo/denuncia_arte/` (PHP + GD) | Moldura própria de denúncia (feed e Reels), com protocolo |
| Reels | `robo/modelo/reels.html`, `robo/estatico_video.py`, `robo/encerramento.py`, `robo/encerramentos/` | Moldura de Reels, foto que vira vídeo, vinheta final do portal |
| Vídeos longos e matéria de TV | `robo/video_longo.py`, `robo/materia-tv/`, `robo/resumo-jornal/` | Cortes, tarjas, resumo do dia estilo telejornal |
| Censura | `robo/censura.py` (YOLO) | Borra placas, rostos e dados em fotos e vídeos de denúncia |
| Site | `robo/site.py` → `dados/site.json` | Gera a matéria do site (título, linha fina, texto, categoria, tags, foto 16:9 com `capa16x9.py`) |
| Publicação | `robo/publicar.py` + `robo/collabs.json` | 1º API Graph da Meta (foto, carrossel e Reels com collab); 2º painel da Eleve; 3º Windsor |
| Cota | `robo/historico.py --cota` | Controla posts por hora e por dia (o Instagram aceita 100 em 24h) |
| Trava | `robo/trava.py` + `dados/travas.json` | Impede duas rodadas ao mesmo tempo e post em dobro |
| Denúncias | `robo/denuncias.py`, `robo/denuncia_fotos.py`, `RODADA-DENUNCIAS.md` | Lê a API de denúncias do site, monta e publica, marca como postada |
| Direito de resposta | `RODADA-RESPOSTAS.md` | Resposta da Prefeitura por e-mail → arte + nota na matéria |
| Colunistas | `robo/colunas.py`, `robo/coluna-nery/` | Publicação das colunas e vídeos de colunista |

### Site (WordPress, tema/plugin `portal-one`)

- Importa `dados/site.json` a cada 15 minutos (por id; desde 18/12 o id leva a data, `AAMMDD_<id>`, para não repetir).
- **Denúncias:** formulário em `/denuncia`, tipo de post `po_denuncia`, aprovação no wp-admin e pedido automático de posicionamento à Prefeitura por e-mail.
- API REST protegida por `chave`:
  - `wp-json/portalone/v1/denuncias` (listas, título, texto, postada);
  - `wp-json/po/v1/youtube-enviar|youtube-fila|youtube-status`;
  - `wp-json/po/v1/tiktok-enviar|tiktok-fila|tiktok-status`.
- **YouTube e TikTok:** OAuth guardado nas opções do WordPress (menu "YouTube Shorts" e "TikTok" no painel). Os limites ficam numa fila: YouTube cerca de 6 a 10 por dia; TikTok no máximo ~15 por dia e, sem a aprovação do app, só como rascunho.

### Facebook e comentários

- **Facebook:** no Portal, **não** tenho publicação automática na Página do Facebook rodando. O app da Meta tem a permissão `pages_manage_posts`, então dá para ligar.
- **Resposta automática a comentários:** **não** existe no Portal. Existe só a automação "comenta PALAVRA e recebe o link no Direct", noutro projeto (perfil @israelpfer / Mapa do Voto). Para o perfil novo, é preciso montar do zero (webhook de comentários do app da Meta + resposta pela API de mensagens).

---

## 2. Passo a passo para montar o MESMO num perfil novo

### A. Contas e acessos (o Israel faz ou aprova)
1. Instagram novo como **conta profissional**, ligado a uma **Página do Facebook**, dentro do **Business Manager**.
2. **App da Meta**, ou reusar o "Robo Portal ONE" adicionando o perfil novo, com os escopos:
   - `instagram_basic`, `instagram_content_publish`;
   - `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`;
   - `business_management`;
   - para comentários e Direct: `instagram_manage_comments` e `instagram_manage_messages`.
   Crie um **usuário do sistema** com token de longa duração e guarde o token no cofre.
3. **Domínio + hospedagem WordPress** (no Portal é a Hostinger) e e-mail da redação.
4. **GitHub:** repositório novo (pode ser público para servir as imagens pelo `raw.githubusercontent.com`; nesse caso **nunca** grave chave nele).
5. **Google Cloud** (API do YouTube Data v3, OAuth) e **TikTok for Developers** (Content Posting API), se for postar lá também.

### B. Código
1. Copie a pasta `04-codigo-e-regras` para o repositório novo.
2. Troque o que é do Portal:
   - logos e textos das molduras em `robo/modelo/` (`moldura.html`, `reels.html`, logos);
   - `robo/encerramentos/` (vinhetas);
   - `robo/collabs.json` (os @ de collab);
   - `robo/fontes.json` (fontes e buscas da cidade nova);
   - em `robo/publicar.py`, o id da conta do Instagram e o endereço do painel (ou tire o painel e deixe só a API da Meta);
   - em `robo/site.py`, as categorias (`CATS`) e o endereço raw do repositório.
3. No `REGRAS.md`, troque as regras de foco local (Santa Luzia → a cidade nova), os concorrentes, as molduras e os @. **Mantenha** as regras gerais, que valem para qualquer portal:
   - trava;
   - anti-repetido;
   - lista negra de fotos;
   - transparência só embaixo;
   - 3 linhas de título;
   - qualidade de vídeo;
   - plantão;
   - "tudo que vai pro Instagram vai pro site".
4. Instale o tema `portal-one-2.4.4.zip` no WordPress novo e ajuste o nome, as cores e o endereço do `site.json` que ele importa. Gere uma `CHAVE` nova para a API.

### C. Robôs
1. Crie as tarefas agendadas no Muse a partir de `03-prompts-dos-robos.md`: notícias de hora em hora; denúncias de hora em hora ou a cada 20 minutos.
2. Teste sem publicar: gere as artes, olhe e compare com o padrão. Depois publique 1 post, confira o site em 15 minutos e só então ligue o agendamento.

### D. Dependências técnicas
- Python 3: `feedparser`, `trafilatura`, `googlenewsdecoder`, `ftfy`, `Pillow`, `opencv-python`, `ultralytics` (YOLO, para a censura).
- Node + Playwright (Chromium), para as artes.
- ffmpeg (vídeo: preset fast, crf 17, até 12 Mbps, 1080x1920 para Reels).
- PHP com GD (arte de denúncia).
- `yolov8s.pt` (modelo da censura, está na raiz do repositório do Portal).

---

## 3. Lições aprendidas (para não repetir os erros)

1. **Nunca sair do padrão da moldura:** letra, tamanho, aba, transparência. O dono percebe na hora.
2. **Transparência preta só embaixo, atrás do texto.** Nunca subir tampando a foto.
3. **Post repetido é inaceitável:** use trava e anti-repetido antes de todo post.
4. **Tudo que sai no Instagram tem que sair no site também**, inclusive o que é postado à mão.
5. **O id da matéria no site tem que ser único por dia.** Ids que se repetiram fizeram o site ignorar matérias.
6. **Plantão primeiro:** greve, temporal e falta d'água têm que sair na hora, não horas depois.
7. **Instagram:**
   - limite de 100 posts em 24h;
   - o painel com muitas ações seguidas toma bloqueio "too many actions" por horas;
   - Reels pelo Windsor saem sem collab, então use a API da Meta.
8. **Fotos:** lista negra (AgNews, Marcelo Sá Barretto, Gshow), porque uma foto deles fez o Instagram restringir a página. Sempre dar crédito.
9. **Vídeo comercial (pago) sai sempre na resolução máxima.**
10. **Post que mira uma pessoa ou instituição só sai com aprovação do dono.**
11. **Mensagens a fontes e órgãos vão assinadas por uma atendente virtual** ("Luzia, atendente virtual do Portal ONE News"), nunca como o dono.
12. **Não gastar à toa:** o robô de denúncias primeiro checa se há algo; se as listas estão vazias, encerra sem clonar nada.

---

## 4. O que só o Israel entrega ao Muse (pelo cofre, nunca no chat)
- `CHAVE` (API do site) e `ROBO_CHAVE` (painel da Eleve), ou chaves novas geradas para o perfil novo.
- O token do usuário do sistema da Meta.
- Os logins do WordPress, da Hostinger e do e-mail da redação.
- O acesso ao repositório GitHub.
- As credenciais OAuth do Google (YouTube) e do TikTok, que são cadastradas na tela do próprio site.
