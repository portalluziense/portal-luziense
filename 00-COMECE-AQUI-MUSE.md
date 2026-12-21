# Portal Luziense — passagem para o Muse operar

Montado pelo Claude em 21/12/2026, a pedido do Israel Fernandes. O Muse opera o Portal Luziense: notícias, denúncias, artes, Instagram e site.

**Regra de ouro:** o Luziense é independente do Portal ONE News. Todos os acessos são **do Luziense**, conectados **dentro do Muse**, com o login do Luziense.
- Não usar nenhum acesso, chave, painel ou token do Portal ONE News nem da Eleve. Sem collab.
- Este pacote **não tem senha nem token**. Senha e código, só o dono digita na tela de conexão do Muse.

---

## 1. Acessos (todos no e-mail jornalismoportalonenews@gmail.com)

| # | Acesso | Endereço | Para que serve |
|---|---|---|---|
| 1 | GitHub | conta **portalluziense**: repositórios **portal-luziense** (robô) e **portalluziense.github.io** (site) | código, regras, molduras, artes (link público das imagens) e o site |
| 2 | Instagram | **@portaluziense** | posts, carrosséis e Reels |
| 3 | Site | **portalluziense.com.br** | GitHub Pages (grátis). Domínio no registro.br |
| 4 | Denúncias | planilha "Portal Luziense - Denuncias" + pasta no Drive, no Google do Luziense | o leitor envia pelo site, a redação aprova na planilha, o robô posta |
| 5 | YouTube | canal **@portaluziense** | Shorts (opcional) |

## 2. Primeira coisa: atualizar o repositório
Suba **todo o conteúdo deste zip** por cima do repositório `portalluziense/portal-luziense` (branch `main`), mantendo as pastas. Depois disso, o GitHub é a fonte oficial.

## 3. Ligar o robô
1. Crie no Muse uma rotina agendada **a cada 1 hora, das 6h às 22h, horário de Brasília**.
2. Cole o texto de `docs/PROMPT-ROBO-MUSE.md`, trocando `<ENDERECO_DO_SISTEMA>` e `<CHAVE>` pelos valores que o dono passar (só no prompt, nunca no GitHub).
3. **Teste:** rode uma vez com "MODO TESTE: gere as artes e a legenda, mas NÃO publique" e mande as artes para o Israel ver.
4. Depois do OK dele, a rotina passa a publicar.

## 4. Foco e ritmo
- **Santa Luzia e denúncias.** Tudo que cita Santa Luzia (MG) entra. Em volta, só: Vespasiano, Jaboticatubas, Taquaraçu de Minas, Caeté, Sabará/Borba Gato, BH Norte/Venda Nova e as estradas MG-020, MG-010 e BR-381.
- Notícias: até 3 por hora e 20 por dia. Com denúncias, até 30 posts no dia.
- Brasil e Mundo: só 1 fato muito interessante por dia.

## 5. Padrão visual (não mudar)
- **Moldura:** cópia exata do Canva "Portal Luziense | Moldura Feed" e "| Moldura Reels".
  - Feed: `robo/modelo/moldura.html` (o `node robo/artes.js` usa sozinho).
  - Reels: `robo/modelo/reels.html` (camada por cima do vídeo 1080x1920).
  - Parte fixa: `robo/molduras2026/luziense/`.
- **Balão azul = bairro** de Santa Luzia (ou SANTA LUZIA se for geral), até 16 caracteres.
- **Manchete:** Arimo Bold, alinhada à esquerda, até 82 caracteres e 3 linhas. **A fonte nunca diminui:** se não couber, reescrever.
- **Denúncia/sugestão:** a mesma moldura + selo branco (`selo=`): DENÚNCIA ANÔNIMA, DENÚNCIA DE <NOME> ou SUGESTÃO DE PAUTA. **Sem protocolo.**
- **Encerramento de todo Reels:** `robo/encerramentos/fim-luziense.mp4`, emendado pelo `robo/encerramento.py --portal luziense`. Reels no máximo 2:59.

## 6. Regras editoriais
Estão no `REGRAS.md` (manda mais que este guia). Resumo do dia a dia: `docs/PLANEJAMENTO-LUZIENSE.md`.

## 7. Na venda do portal
1. Trocar a senha e o celular de recuperação do e-mail jornalismoportalonenews@gmail.com e entregar ao comprador (vão junto GitHub, YouTube, planilha e pasta de denúncias).
2. Transferir o domínio portalluziense.com.br no registro.br (troca de titularidade).
3. Instagram @portaluziense: passar o login e o e-mail de recuperação.
