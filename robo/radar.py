"""Radar: lê as fontes e grava dados/radar.json com notícias recentes que ainda não foram postadas.
uso: python3 robo/radar.py [horas=8]"""
import json,re,sys,time,calendar,urllib.parse,os,unicodedata
import feedparser,requests
B=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(B)
F=json.load(open(f'{B}/fontes.json'))
H=float(sys.argv[1]) if len(sys.argv)>1 else 8
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36'}
now=time.time();out=[]
def norm(s):
  s=unicodedata.normalize('NFD',(s or '').lower());s=''.join(c for c in s if unicodedata.category(c)!='Mn')
  return re.sub(r'[^a-z0-9 ]',' ',s)
def conc(*t):
  x=' '.join(norm(a) for a in t);y=x.replace(' ','')
  return any(norm(c) in x or norm(c).replace(' ','') in y for c in F['concorrentes'])
# Prioridade (Israel, 21/12/2026): 1 = Santa Luzia MG (TUDO que cita Santa Luzia); 2 = cidades que fazem fronteira (Vespasiano, Jaboticatubas, Taquaraçu, Caeté, Sabará/Borba Gato) e rodovias em volta (MG-020, MG-010, BR-381); 3 = BH só a região Norte/Venda Nova perto de Santa Luzia, metrô e ônibus metropolitano; 9 = resto (fora)
SL_FORA=re.compile(r"pmba|barreiras|costa sul|d oeste|doeste|paraiba|\bpb\b|maranhao|\bma\b|alagoas|\bal\b|sergipe|rondonia|mossoro|\brn\b|patos\b|patoense|reporter pb|jordan bez|defato|rondoniaovivo|bahia|ceara|pernambuco|santa luzia do|santa luzia d |monte alegre|cais santa luzia|angra|chuvisca|sertao|maranhense|alo juca|soledad|colombia|juiz de fora|ponta grossa|parana|rio grande do sul|goias|espirito santo")
# Israel, 21/12/2026: só as cidades que fazem FRONTEIRA com Santa Luzia e o que fica em volta dela.
P2=re.compile(r"vespasiano|jaboticatubas|taquaracu|caete|sabara|borba gato|bom destino")
ESTRADA=re.compile(r"mg 020|mg 10\b|mg 010|linha verde|br 381|fernao dias")
PERTO=re.compile(r"santa luzia|vespasiano|sabara|caete|jaboticatubas|taquaracu|grande bh|belo horizonte|\bbh\b|lagoa santa|confins|sao jose da lapa")
P3=re.compile(r"venda nova|regiao norte de bh|zona norte de bh|norte de bh|jardim felicidade|ribeiro de abreu|novo aarao reis|aarao reis|paulo vi|jaqueline|\btupi\b|ceu azul|mantiqueira|serra verde|isidoro|granja werneck|vilarinho|estacao vilarinho|cristiano machado|metro\b|move\b|onibus metropolitan|greve de onibus|paralisacao de onibus")
def prio(fonte,titulo):
  t=norm(titulo);f=norm(fonte)
  if 'santa luzia' in t:
    return 0 if SL_FORA.search(t+' '+f) else 1
  if P2.search(t): return 2
  if ESTRADA.search(t) and PERTO.search(t): return 2   # estrada em volta de Santa Luzia (não vale BR-381 em Ipatinga etc.)
  if P3.search(t) and PERTO.search(t+' '+f): return 3  # BH Norte: só se a matéria for de BH
  return 9
def add(bloco,fonte,titulo,link,ts,gn=False):
  titulo=(titulo or '').strip()
  if gn: titulo=re.sub(r'\s+-\s+[^-]{2,45}$','',titulo)
  if not titulo: return
  p=prio(fonte,titulo)
  if p==0: return  # Santa Luzia de outro estado
  if p in (1,2,3) and SL_FORA.search(norm(titulo+' '+fonte)) and 'santa luzia' not in norm(titulo): return  # vizinha de outro estado (ex.: Sabará de Ponta Grossa)
  if p==9: return  # Portal Luziense: só Santa Luzia (1) e vizinhas/Vetor Norte/trânsito (2-3), e destas só o que afeta o luziense
  if now-ts>(max(H,24) if p==1 else H)*3600: return  # Santa Luzia: até 24 h (Israel, 14/12/2026: notícia em tempo real, nada de 2 dias atrás)
  out.append(dict(bloco=bloco,fonte=fonte,titulo=titulo,link=link,ts=min(ts,now),gnews=gn,concorrente=conc(fonte,link,titulo),prio=p))
for bloco,u in F['rss']:
  try:
    d=feedparser.parse(u,agent=UA['User-Agent'])
    for e in d.entries:
      t=e.get('published_parsed') or e.get('updated_parsed')
      if t: add(bloco,u.split('/')[2],e.get('title',''),e.get('link'),calendar.timegm(t))
  except Exception as ex: print('erro',u,ex,file=sys.stderr)
for bloco,u in F['paginas_g1']:
  try:
    s=requests.get(u,headers=UA,timeout=25).text
    for t,l in re.findall(r'"title":"([^"]{20,180})","url":"(https://g1\.globo\.com/mg/[^"]+?/noticia/\d{4}/\d{2}/\d{2}/[^"?]+?\.ghtml)',s):
      dt=re.search(r'/noticia/(\d{4})/(\d{2})/(\d{2})/',l)
      add(bloco,'g1.globo.com',json.loads('"'+t+'"'),l,calendar.timegm((int(dt[1]),int(dt[2]),int(dt[3]),23,59,0)) - 6*3600)
  except Exception as ex: print('erro',u,ex,file=sys.stderr)
for bloco,q in F['gnews']:
  u='https://news.google.com/rss/search?q='+urllib.parse.quote(q+(' when:1d' if 'Santa Luzia' in q else ' when:12h'))+'&hl=pt-BR&gl=BR&ceid=BR:pt-419'
  try:
    for e in feedparser.parse(u).entries:
      t=e.get('published_parsed');src=(e.get('source') or {}).get('title','')
      if t: add(bloco,src,e.title,e.link,calendar.timegm(t),gn=True)
  except Exception as ex: print('erro',q,ex,file=sys.stderr)
hist=json.load(open(f'{R}/dados/historico.json')) if os.path.exists(f'{R}/dados/historico.json') else []
def palavras(s): return set(w for w in norm(s).split() if len(w)>3)
vistos=[palavras(h.get('titulo_orig',''))|palavras(h.get('titulo','')) for h in hist if h.get('media_id')!='SITE']  # só o que já foi para o Instagram barra (14/12/2026)
site_vistos=[palavras(h.get('titulo_orig',''))|palavras(h.get('titulo','')) for h in hist if h.get('media_id')=='SITE']
def parecido(a,lst): return any(len(a & b)>=max(4,0.5*len(a)) for b in lst)
links={h.get('link') for h in hist}
uniq=[];ja=[]
for o in sorted(out,key=lambda x:(x['concorrente'],x['gnews'],-x['ts'])):
  w=palavras(o['titulo'])
  if o['link'] in links or parecido(w,vistos) or parecido(w,ja): continue
  o['ja_no_site']=parecido(w,site_vistos)
  ja.append(w);uniq.append(o)
uniq.sort(key=lambda x:-x['ts'])
for i,o in enumerate(uniq): o['n']=i;o['hora']=time.strftime('%d/%m %H:%M',time.gmtime(o['ts']-3*3600))
os.makedirs(f'{R}/dados',exist_ok=True)
json.dump(uniq,open(f'{R}/dados/radar.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(uniq),'notícias novas',dict(Counter(o['bloco'] for o in uniq)),'| de concorrentes:',sum(o['concorrente'] for o in uniq))
print('prioridade (1=Santa Luzia, 2=cidades de fronteira e rodovias, 3=BH Norte/metrô/ônibus):',dict(Counter(o['prio'] for o in uniq if o['prio']<9)))
