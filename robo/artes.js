// Gera as artes de dados/lote.json (itens com 'titulo', 'portal', 'ed', 'foto').
// uso: node robo/artes.js   -> artes/AAAA-MM-DD/<id>.jpg e grava 'linhas' (tem que ser 3)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const R=path.resolve(__dirname,'..');
// TRAVA DA MOLDURA (Israel, 22/12/2026: "sair do padrão, eu odeio isso"): se algum arquivo da moldura mudou, nenhuma arte sai.
const PAD=JSON.parse(fs.readFileSync(__dirname+'/moldura-padrao.json'));
for(const [a,h] of Object.entries(PAD)){if(require('crypto').createHash('sha256').update(fs.readFileSync(R+'/'+a)).digest('hex')!==h){console.log('MOLDURA FORA DO PADRÃO:',a,'foi alterada. Restaure com git; NÃO PUBLIQUE.');process.exit(1)}}
// ASSUNTO PRINCIPAL (Israel, 22/12/2026): n.assunto=[x0,y0,x1,y1] de 0 a 1 = o que não pode ser cortado nem coberto.
// Posiciona a foto para ele ficar inteiro, no centro, acima do balão. Só aproxima se n.zoom pedir.
function enquadrar(a,w,h,zoom){const k=Math.max(1080/w,1350/h)*Math.max(100,zoom||100)/100,W=w*k,H=h*k;const lim=(v,min)=>Math.min(0,Math.max(min,v));
 const x=lim(540-(a[0]+a[2])/2*W,1080-W),y=lim(470-(a[1]+a[3])/2*H,1350-H);
 const e=x+a[0]*W,d=x+a[2]*W,c=y+a[1]*H,b=y+a[3]*H;return{foco:x.toFixed(1)+'px '+y.toFixed(1)+'px',ok:e>=-2&&d<=1082&&c>=-2&&b<=850}}
(async()=>{const L=JSON.parse(fs.readFileSync(R+'/dados/lote.json'));
const dia=new Date(Date.now()-3*3600e3).toISOString().slice(0,10);fs.mkdirSync(R+'/artes/'+dia,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of L){ if(!n.titulo||!n.portal||!n.ed) continue;
 if(n.so_site) continue; // so_site nunca vira arte
 if(n.arte&&fs.existsSync(R+'/'+n.arte)&&!(n.foto&&fs.existsSync(path.resolve(R,n.foto)))){console.log(n.id,'arte já existe e a foto não está aqui: mantida',n.arte);continue}
 if(!n.foto||!fs.existsSync(path.resolve(R,n.foto))){console.log(n.id,'<<< SEM FOTO: NÃO PUBLICAR (arte não gerada)');delete n.arte;delete n.url_arte;continue}
 const u=new URL('file://'+path.resolve(__dirname,'modelo/moldura.html'));
 u.searchParams.set('portal',n.portal);u.searchParams.set('ed',n.ed);u.searchParams.set('ti',n.titulo);
 if(n.foto)u.searchParams.set('foto','file://'+path.resolve(R,n.foto));
 delete n.assunto_cortado;
 if(!Array.isArray(n.assunto)||n.assunto.length!==4){n.assunto_cortado=true;console.log(n.id,'<<< FALTA MARCAR O ASSUNTO: abra a foto e preencha "assunto":[x0,y0,x1,y1]. NÃO PUBLICAR')}
 else{const d=await p.evaluate(s=>new Promise(r=>{const i=new Image();i.onload=()=>r([i.width,i.height]);i.onerror=()=>r(null);i.src=s}),'data:image/jpeg;base64,'+fs.readFileSync(path.resolve(R,n.foto)).toString('base64'));
  const q=d&&enquadrar(n.assunto,d[0],d[1],n.zoom);if(!q||!q.ok){n.assunto_cortado=true;console.log(n.id,'<<< ASSUNTO CORTADO OU COBERTO na moldura: troque a foto ou deixe só no site. NÃO PUBLICAR')}if(q)n.foco=q.foco}
 if(n.foco)u.searchParams.set('foco',n.foco);if(n.soaba)u.searchParams.set('soaba','1');if(n.zoom)u.searchParams.set('zoom',String(n.zoom));
 if(n.selo)u.searchParams.set('selo',n.selo);  // denúncia/sugestão: DENÚNCIA ANÔNIMA, DENÚNCIA DE <NOME>, SUGESTÃO DE PAUTA (sem protocolo)
 await p.goto(u.href);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>document.body.dataset.zoom==='ok',null,{timeout:8000}).catch(()=>{});await p.waitForTimeout(250);
 n.linhas=+await p.evaluate(()=>document.body.dataset.linhas);
 n.balao_ok=(await p.evaluate(()=>document.body.dataset.balao_ok))==='1';
 n.arte='artes/'+dia+'/'+n.id+'.jpg';
 await p.locator('#arte').screenshot({path:R+'/'+n.arte,type:'jpeg',quality:90});
 n.url_arte='https://raw.githubusercontent.com/portalluziense/portal-luziense/main/'+n.arte;
 const ok=(n.linhas===3&&n.titulo.length<=85);console.log(n.id,'linhas:',n.linhas,'chars:',n.titulo.length,ok?'OK':'<<< REESCREVER O TÍTULO (exatamente 3 linhas, até 85 caracteres contando espaços e pontuação; fonte nunca diminui)',n.balao_ok?'':'<<< BALÃO COM MAIS DE 16 CARACTERES: use o nome curto do bairro',n.arte)}
fs.writeFileSync(R+'/dados/lote.json',JSON.stringify(L,null,1));await b.close()})();
