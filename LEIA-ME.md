# Portal Luziense — robô de notícias e denúncias (estrutura independente)

Tudo do Portal Luziense fica no nome do e-mail **jornalismoportalonenews@gmail.com**. Para vender ou transferir o portal, passe esse e-mail e as contas abaixo. Nada depende do Portal ONE News nem do Israel.

## Contas (todas no e-mail novo)

| Peça | Conta | Situação |
|---|---|---|
| Google | jornalismoportalonenews@gmail.com | ✅ criada |
| GitHub | **portalluziense**, repositório **portal-luziense** | ✅ criada (20/12/2026) |
| Operador dos robôs | **Muse** (ver `docs/PARA-O-MUSE.md`). Alternativa: uma conta do Claude no e-mail novo | ⏳ conectar |
| Meta (Instagram @portaluziense + Página do Facebook) | portfólio empresarial "Portal Luziense" + app próprio + usuário do sistema | ⏳ a criar |
| YouTube | canal **@portaluziense** ("Portal Luziense") | ✅ criado (20/12/2026) |
| TikTok | conta "Portal Luziense" no e-mail novo | ⏳ opcional |
| Site | domínio e hospedagem no e-mail novo | ⏳ opcional (tem custo) |

## Como ligar o robô (uma vez só)

1. Na conta do Claude do e-mail novo, conecte o GitHub **portalluziense**: Configurações → Conectores → GitHub.
2. Cadastre o token da Meta do Luziense no **cofre do ambiente**: ambiente "Default" → Segredos de rede → host `graph.facebook.com`. Nunca no chat nem no repositório.
3. Descubra o id da conta @portaluziense (o próprio robô acha pela API, em `/me/accounts?fields=instagram_business_account`) e grave no `robo/publicar.py` (`IG_ONE`) ou na variável `IG_ID`.
4. Crie as tarefas agendadas colando os textos de `docs/PROMPT-ROBO-NOTICIAS.md` (e, se usar denúncias com site, o de denúncias).
5. Teste: uma rodada sem publicar, confira as artes, depois uma rodada valendo.

## Como transferir ou vender
1. Entregue o e-mail jornalismoportalonenews@gmail.com (troque a senha e o celular de recuperação para os do comprador).
2. No GitHub portalluziense, em Configurações → Aplicativos, revise os apps instalados.
3. Na Meta, adicione o comprador como administrador do portfólio "Portal Luziense" e saia.
4. O comprador cria a conta Claude dele (ou usa a do e-mail) e repete o "Como ligar o robô".

## Mapa do repositório
- `REGRAS.md`: regras do Luziense no topo, mais o livro completo herdado do Portal ONE News.
- `robo/`: scripts de radar, plantão, coleta, artes (`artes.js` + `modelo/moldura.html`), Reels, censura, trava, anti-repetido, publicação (`publicar.py`, só a API da Meta).
- `robo/RODADA-DENUNCIAS.md` e `RODADA-RESPOSTAS.md`: denúncias e direito de resposta (dependem de um site WordPress com o tema de `tema/`).
- `tema/portal-one-2.4.4.zip`: tema e plugin do site (denúncias, API, YouTube e TikTok).
- `dados/`: histórico, travas e filas (começam vazios).
- `docs/`: guia de arquitetura, prompts e este manual.
