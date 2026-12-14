/* Plantillas añadidas en la v18: carruseles (E5 e I8), buscador (L7). */
(function(){
  var calma=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Carruseles (P8 y E5) */
  document.querySelectorAll('[data-slider]').forEach(function(sl){
    var track=sl.querySelector('.slides'),items=track.children,dots=sl.querySelector('.dots'),i=0,timer=null,parado=false;
    if(items.length<2){var c=sl.querySelector('.sl-ctrl');if(c)c.hidden=true;return;}
    for(var k=0;k<items.length;k++){dots.appendChild(document.createElement('i'));}
    function marcar(){for(var k=0;k<dots.children.length;k++){dots.children[k].className=k===i?'on':'';}}
    function ir(n){i=(n+items.length)%items.length;track.scrollTo({left:items[i].offsetLeft-track.offsetLeft,behavior:calma?'auto':'smooth'});marcar();}
    track.addEventListener('scroll',function(){var n=Math.round(track.scrollLeft/track.clientWidth);if(n!==i){i=n;marcar();}},{passive:true});
    sl.querySelector('[data-prev]').addEventListener('click',function(){parar();ir(i-1);});
    sl.querySelector('[data-next]').addEventListener('click',function(){parar();ir(i+1);});
    track.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();parar();ir(i+1);}if(e.key==='ArrowLeft'){e.preventDefault();parar();ir(i-1);}});
    var pb=sl.querySelector('[data-pause]'),ms=parseInt(sl.getAttribute('data-auto'),10);
    function parar(){parado=true;if(timer){clearInterval(timer);timer=null;}if(pb){pb.textContent='▶';pb.setAttribute('aria-label','Reanudar el paso automático');}}
    function seguir(){parado=false;if(ms&&!timer){timer=setInterval(function(){ir(i+1);},ms);}if(pb){pb.textContent='❙❙';pb.setAttribute('aria-label','Pausar el paso automático');}}
    if(pb){if(!ms||calma){pb.hidden=true;}else{pb.addEventListener('click',function(){if(parado)seguir();else parar();});}}
    marcar();if(ms&&!calma){seguir();['pointerdown','focusin'].forEach(function(ev){sl.addEventListener(ev,parar);});}
  });

  /* Buscador (L7) */
  document.querySelectorAll('[data-finder]').forEach(function(f){
    var inp=f.querySelector('input'),chips=f.querySelectorAll('.chip'),rows=f.querySelectorAll('.row'),cnt=f.querySelector('[data-count]'),empty=f.querySelector('[data-empty]'),cat='';
    function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');}
    function filtrar(){var q=norm(inp.value.trim()),n=0;
      rows.forEach(function(r){var ok=(!cat||r.getAttribute('data-cat')===cat)&&(!q||norm(r.getAttribute('data-txt')).indexOf(q)>-1);r.hidden=!ok;if(ok)n++;});
      cnt.textContent=n===1?'1 entrada':n+' entradas';empty.hidden=n>0;}
    inp.addEventListener('input',filtrar);
    chips.forEach(function(c){c.addEventListener('click',function(){cat=c.getAttribute('data-f');chips.forEach(function(x){x.setAttribute('aria-pressed',x===c);});filtrar();});});
  });

})();
