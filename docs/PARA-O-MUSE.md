# Portal Luziense: passagem para o Muse operar

Situação em 20/12/2026. Escrito pelo Claude. **Nenhuma senha, token ou chave está aqui.** Os acessos entram pelas telas oficiais de conexão do Muse, com o login do dono.

## 1. Contas do Portal Luziense (todas no e-mail jornalismoportalonenews@gmail.com)

| Peça | Endereço | Situação | Como o Muse acessa |
|---|---|---|---|
| Google | jornalismoportalonenews@gmail.com | ✅ criada. Falta trocar o nome de exibição "Portal One News" para "Portal Luziense" (o Google pede para confirmar a identidade no celular do dono) | Login do dono |
| GitHub | https://github.com/portalluziense, repositório **portal-luziense** (público) | ✅ criado e com todos os arquivos (20/12/2026) | Conector GitHub do Muse → entrar como **portalluziense** → selecionar o repositório `portal-luziense` |
| YouTube | https://www.youtube.com/@portaluziense | ✅ canal criado (20/12/2026), sem foto ainda | Conector YouTube do Muse com a conta Google acima |
| Instagram | @portaluziense | Existe; hoje está ligado à estrutura do Portal ONE News | Conector Instagram do Muse → entrar com o @portaluziense |
| Meta (portfólio empresarial "Portal Luziense", Página do Facebook, app) | — | ⏳ pendente: a Meta exige um perfil pessoal do Facebook como dono. O dono escolhe qual | Meta Business do Muse |
| TikTok | — | ⏳ opcional | — |
| Site | — | ⏳ opcional (domínio e hospedagem têm custo) | — |

## 2. O que o Muse faz, rodada a rodada

O jeito de trabalhar está todo no repositório:
- `REGRAS.md`: a seção do topo é do Luziense e manda mais que tudo; o resto é o livro de regras herdado do Portal ONE News.
- `docs/PROMPT-ROBO-NOTICIAS.md`: a rodada passo a passo. Feito para o Claude, mas vale igual para o Muse; onde fala em `publicar.py` e cofre do Claude, o Muse usa o conector Instagram dele.
- `robo/`: os scripts. A arte do feed sai com `node robo/artes.js` (moldura `robo/modelo/moldura.html`, padrão `luziense`). Reels com `robo/encerramento.py --portal luziense`.

**Resumo editorial:**
- Só Santa Luzia, até 15 posts por dia, sem collab.
- Plantão primeiro: greve, temporal, interdição, falta d'água.
- **Nunca** mudar a moldura: título em 3 linhas, transparência preta só embaixo, atrás do texto, logo oficial.
- Nada de foto da AgNews, de Marcelo Sá Barretto nem do Gshow. Nunca citar concorrentes. Nunca repetir post.
- Post que mira pessoa ou instituição só sai com aprovação do dono.
- Mensagens a órgãos vão assinadas por "Luzia, atendente virtual do Portal Luziense".

## 3. O que só o dono faz
1. No Muse, conectar o GitHub (conta portalluziense), o Instagram @portaluziense e o YouTube (conta Google acima), digitando as próprias senhas e códigos.
2. Escolher o perfil do Facebook que vai ser dono do portfólio "Portal Luziense" na Meta.
3. Na venda: entregar o e-mail (trocando senha e celular de recuperação), adicionar o comprador como administrador na Meta e sair.

## 4. Separação do Portal ONE News
- Nada aqui usa a estudioeleve, o repositório portal-artes-feed, o painel da Eleve ou as chaves do ONE News.
- O `robo/publicar.py` do Luziense só usa a API oficial da Meta, com token próprio do Luziense.
- **Atenção:** nunca rodar dois robôs no mesmo Instagram. Se o Muse operar o @portaluziense, nenhum robô do Claude posta nele.
