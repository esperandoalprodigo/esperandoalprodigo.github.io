"""Barrido de pantallas: abre todas las páginas de la web construida en 320, 375, 393, 430, 768 y 1024 px (o los anchos que se pasen como argumentos)
y avisa si algo se sale de la pantalla, queda cortado, tiene letra de menos de 16 px
o está justificado en una línea tan estrecha que abre huecos entre palabras.
Uso (con la web construida en /tmp/sprev y servida en el puerto 8733):
    python3 _comprobaciones/barrido_pantallas.py
Se pasa antes de entregar cada versión, junto con comprobar.py. Necesita Playwright.
"""
import os,json
from playwright.sync_api import sync_playwright
raiz="/tmp/sprev"; urls=[]
for d,_,fs in os.walk(raiz):
  for f in fs:
    if f.endswith(".html"):
      r=os.path.relpath(os.path.join(d,f),raiz).replace("index.html","")
      urls.append("/"+r)
JS="""()=>{const vw=document.documentElement.clientWidth;const out=[];
if(document.documentElement.scrollWidth>vw+1)out.push('PAGINA_ANCHA '+document.documentElement.scrollWidth);
for(const e of document.body.querySelectorAll('*')){if(e.closest('.saltar,.visualmente-oculto,.sr-only'))continue;const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden')continue;
 const r=e.getBoundingClientRect();if(!r.width)continue;
 let p=e.parentElement,scroller=false;while(p){const o=getComputedStyle(p).overflowX;if(o==='auto'||o==='scroll'||o==='hidden'||o==='clip'){scroller=true;break}p=p.parentElement}
 if(!scroller&&(r.right>vw+1||r.left<-1)&&!['svg','path','circle','rect','g','line','ellipse'].includes(e.tagName.toLowerCase()))out.push('SALE '+e.tagName+'.'+(e.className.baseVal??e.className)+' '+Math.round(r.left)+'..'+Math.round(r.right));
 if(e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&parseFloat(cs.fontSize)<16&&!e.closest('[aria-hidden=true]'))out.push('LETRA<16 '+e.tagName+'.'+e.className+' '+cs.fontSize);
 if(cs.textAlign==='justify'&&r.width/parseFloat(cs.fontSize)<22&&e.textContent.trim().length>60)out.push('JUSTIFICADO_ESTRECHO '+e.tagName+'.'+e.className+' '+Math.round(r.width)+'px');
 if(cs.overflow==='hidden'&&e.scrollWidth>e.clientWidth+2&&e.textContent.trim().length&&cs.textOverflow!=='ellipsis'&&!/sym|signo|arco|heroe|b-pregunta|halo/.test(e.className))out.push('CORTADO '+e.tagName+'.'+e.className)}
return [...new Set(out)].slice(0,8)}"""
res={}
with sync_playwright() as p:
  br=p.chromium.launch()
  import sys
  anchos=[int(a) for a in sys.argv[1:]] or [320,375,393,430,768,1024]
  for w in anchos:
    pg=br.new_page(viewport={"width":w,"height":900})
    for u in sorted(urls):
      try:
        pg.goto("http://localhost:8733"+u,wait_until="load"); pg.wait_for_timeout(150)
        r=pg.evaluate(JS)
        if r: res.setdefault(u,{})[w]=r
      except Exception as ex: res.setdefault(u,{})[w]=[str(ex)[:80]]
    pg.close()
  br.close()
print(len(urls),"páginas")
import collections;c=collections.Counter(x for u in res for w in res[u] for x in res[u][w]);print(len(res),"páginas con avisos");[print(n,k) for k,n in c.most_common(30)];[print(u,res[u]) for u in list(res)[:12]]
