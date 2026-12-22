#!/usr/bin/env python3
"""Publica no Instagram @portaluziense pela API oficial da Meta (app "Robo Portal Luziense", portfólio Portal Luziense).

Chave: fica no cofre (Segredos de rede, graph.facebook.com) do ambiente "Portal Luziense" do Claude e entra
sozinha nas chamadas. Nunca peça, imprima ou grave a chave: os repositórios são públicos.
Só roda no ambiente do Luziense (variável PORTAL_AMBIENTE=luziense), para nunca usar a chave de outro portal.

Uso:
  python3 robo/publicar_luziense.py --legenda-arquivo /tmp/leg.txt --imagem <url.jpg>
  python3 robo/publicar_luziense.py --legenda-arquivo /tmp/leg.txt --imagem <url1> --imagem <url2>   (carrossel)
  python3 robo/publicar_luziense.py --legenda-arquivo /tmp/leg.txt --video <url.mp4>                 (Reels)
  python3 robo/publicar_luziense.py --testar       (só confere o acesso, não publica)

Última linha: "OK <media_id> <link>" ou "ERRO <motivo>".
Collab: os perfis de dados/collabs.json entram sozinhos em TODA publicação (Israel, 22/12/2026). A Meta aceita até 3.
--collab perfil troca a lista só naquele post. Se um perfil der erro, o post sai sem ele e a saída avisa.
"""
import argparse, json, os, sys, time, urllib.parse, urllib.request, urllib.error

API = 'https://graph.facebook.com/v23.0/'
IG_LUZ = '17841480602493088'  # id do @portaluziense


def chamar(metodo, caminho, dados=None):
    if os.environ.get('PORTAL_AMBIENTE', '').strip() != 'luziense':
        raise RuntimeError('este não é o ambiente do Portal Luziense: nada foi enviado')
    d = dict(dados or {})
    corpo = urllib.parse.urlencode(d)
    if metodo == 'GET':
        req = urllib.request.Request(API + caminho + '?' + corpo)
    else:
        req = urllib.request.Request(API + caminho, data=corpo.encode(), method='POST')
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode() or '{}')
    except urllib.error.HTTPError as e:
        try:
            j = json.loads(e.read().decode() or '{}').get('error', {})
        except Exception:
            j = {}
        raise RuntimeError(f"Instagram {j.get('code')}/{j.get('error_subcode')}: {j.get('message') or e.code}")


def esperar(cid, limite):
    fim = time.time() + limite
    while True:
        st = chamar('GET', cid, {'fields': 'status_code,status'})
        c = st.get('status_code')
        if c in ('FINISHED', 'PUBLISHED'):
            return
        if c in ('ERROR', 'EXPIRED'):
            raise RuntimeError('o Instagram não conseguiu preparar a mídia: ' + str(st.get('status', '')))
        if time.time() > fim:
            raise RuntimeError('o Instagram demorou demais para preparar a mídia')
        time.sleep(6)


def fixos():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dados', 'collabs.json')
    return json.load(open(p, encoding='utf-8')).get('fixos', []) if os.path.exists(p) else []


def criar(dados, perfis):
    """Cria a mídia com collab. Perfil recusado fica de fora; bloqueio de acesso ou de chave não é repetido."""
    def tenta(ps):
        d = dict(dados, **({'collaborators': json.dumps(ps)} if ps else {}))
        return chamar('POST', f'{IG_LUZ}/media', d)['id']
    try:
        cid = tenta(perfis)
        print('collab:', ', '.join(perfis) or 'nenhuma')
        return cid
    except RuntimeError as e:
        if not perfis or not str(e).startswith('Instagram 100/') and 'collab' not in str(e).lower():
            raise
        print('AVISO collab recusada:', e)
    bons = []
    for p in perfis:
        try:
            tenta([p]); bons.append(p)
        except RuntimeError as e:
            print(f'AVISO collab @{p} ficou de fora: {e}')
    cid = tenta(bons if len(bons) < len(perfis) else [])
    print('collab:', ', '.join(bons) or 'nenhuma')
    return cid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--legenda-arquivo')
    ap.add_argument('--imagem', action='append', default=[])
    ap.add_argument('--video')
    ap.add_argument('--collab', action='append', default=[])
    ap.add_argument('--testar', action='store_true', help='só confere o acesso, não publica')
    a = ap.parse_args()
    try:
        if a.testar:
            nome = chamar('GET', IG_LUZ, {'fields': 'username'}).get('username')
            if nome != 'portaluziense':
                raise RuntimeError('a chave não dá acesso ao @portaluziense')
            print('OK acesso ao @portaluziense')
            return
        leg = open(a.legenda_arquivo, encoding='utf-8').read().strip()
        co = [c.lstrip('@').strip() for c in (a.collab or fixos())][:3]
        uid = IG_LUZ
        nome = chamar('GET', uid, {'fields': 'username'}).get('username')
        if nome != 'portaluziense':
            raise RuntimeError('a chave não dá acesso ao @portaluziense')
        if a.video:
            cid = criar({'media_type': 'REELS', 'video_url': a.video, 'caption': leg, 'share_to_feed': 'true'}, co)
            esperar(cid, 1200)
        elif len(a.imagem) == 1:
            cid = criar({'image_url': a.imagem[0], 'caption': leg}, co)
            esperar(cid, 180)
        elif len(a.imagem) > 1:
            filhos = []
            for u in a.imagem[:10]:
                f = chamar('POST', f'{uid}/media', {'image_url': u, 'is_carousel_item': 'true'})['id']
                esperar(f, 180)
                filhos.append(f)
            cid = criar({'media_type': 'CAROUSEL', 'children': ','.join(filhos), 'caption': leg}, co)
            esperar(cid, 300)
        else:
            raise RuntimeError('informe --imagem ou --video')
        mid = chamar('POST', f'{uid}/media_publish', {'creation_id': cid})['id']
        try:
            link = chamar('GET', mid, {'fields': 'permalink'}).get('permalink', '')
        except Exception:
            link = ''
        print('via: API da Meta (@portaluziense)')
        print(f'OK {mid} {link}')
    except Exception as e:
        print(f'ERRO {e}')
        sys.exit(1)


if __name__ == '__main__':
    main()
