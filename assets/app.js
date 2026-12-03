(function(){
  var d=document,w=window,html=d.documentElement,$=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||d).querySelectorAll(s))};
  var reduce=w.matchMedia('(prefers-reduced-motion:reduce)').matches;
  var fine=w.matchMedia('(hover:hover) and (pointer:fine)').matches;

  /* ---- language ---- */
  var lang='ar';
  try{lang=localStorage.getItem('vivit-lang')||'ar'}catch(e){}
  function setLang(l){
    lang=l;html.lang=l;html.dir=l==='ar'?'rtl':'ltr';
    $$('[data-en]').forEach(function(el){var v=el.getAttribute('data-'+l);if(v!=null)el.innerHTML=v});
    $('#lang').textContent=l==='ar'?'EN':'ع';
    try{localStorage.setItem('vivit-lang',l)}catch(e){}
  }
  $('#lang').addEventListener('click',function(){setLang(lang==='ar'?'en':'ar')});
  setLang(lang);

  /* ---- AI-generated image slots: swap in real files if present ---- */
  $$('[data-slot]').forEach(function(s){
    var n=s.getAttribute('data-slot'),img=new Image();
    img.alt='';img.loading='lazy';
    img.onload=function(){s.insertBefore(img,s.firstChild);var t=$('.tag',s);if(t)t.remove()};
    img.src='assets/gen/'+n+'.webp';
  });


  /* ---- reels: real videos if present in assets/reels/reel-N.mp4 ---- */
  var vio=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting)v.play().catch(function(){});else v.pause()})},{threshold:.25});
  $$('.rl[data-slot^="reel-"]').forEach(function(s){
    var n=s.getAttribute('data-slot'),v=d.createElement('video');
    v.muted=true;v.loop=true;v.playsInline=true;v.preload='metadata';v.setAttribute('playsinline','');
    v.style.cssText='position:absolute;inset:0;width:100%;height:100%;object-fit:cover';
    v.onloadeddata=function(){s.insertBefore(v,s.firstChild);var p=$('.play',s);if(p)p.style.display='none';if(!reduce)vio.observe(v)};
    v.src='assets/reels/'+n+'.mp4';
  });

  /* ---- loader ---- */
  function start(){
    $('#loader').classList.add('done');d.body.classList.remove('loading');
    $$('#h1 .line').forEach(function(l,i){setTimeout(function(){l.classList.add('in')},350+i*140)});
  }
  if(d.fonts&&d.fonts.ready){Promise.race([d.fonts.ready,new Promise(function(r){setTimeout(r,1200)})]).then(function(){setTimeout(start,reduce?0:500)})}else{setTimeout(start,600)}

  /* ---- reveal ---- */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.15,rootMargin:'0px 0px -6% 0px'});
  $$('.rv').forEach(function(el){io.observe(el)});

  /* ---- counters ---- */
  var cio=new IntersectionObserver(function(es){es.forEach(function(e){
    if(!e.isIntersecting)return;cio.unobserve(e.target);
    var el=e.target,to=parseFloat(el.dataset.count),dec=+el.dataset.dec||0,t0=performance.now(),dur=1600;
    (function f(t){var p=Math.min(1,(t-t0)/dur),k=1-Math.pow(1-p,4);el.textContent=(to*k).toFixed(dec);if(p<1)requestAnimationFrame(f)})(t0);
  })},{threshold:.5});
  $$('[data-count]').forEach(function(el){cio.observe(el)});

  /* ---- scroll: progress, nav hide, parallax, rail, process ---- */
  var prog=$('#prog'),nav=$('#nav'),rail=$('#rail'),reels=$('#reels'),steps=$('#steps'),pars=$$('[data-par]'),lastY=0,ticking=false;
  function onScroll(){
    var y=w.scrollY,h=html.scrollHeight-w.innerHeight;
    prog.style.transform='scaleX('+(h>0?y/h:0)+')';
    nav.classList.toggle('hide',y>lastY&&y>400);lastY=y;
    if(!reduce){
      pars.forEach(function(p){p.style.transform='translate3d(0,'+(y*parseFloat(p.dataset.par)/100)+'px,0) rotate('+(y*.03)+'deg)'});
      var r=reels.getBoundingClientRect(),vh=w.innerHeight;
      if(r.top<vh&&r.bottom>0){
        var pr=(vh-r.top)/(vh+r.height),max=Math.max(0,rail.scrollWidth-w.innerWidth+40);
        rail.style.transform='translate3d('+(-max*pr)+'px,0,0)';
      }
    }
    var sr=steps.getBoundingClientRect(),sp=Math.max(0,Math.min(1,(w.innerHeight*.75-sr.top)/sr.height));
    steps.style.setProperty('--p',sp.toFixed(3));
    $$('.st',steps).forEach(function(s,i){s.classList.toggle('on',sp>(i)/5+.02)});
    ticking=false;
  }
  w.addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(onScroll)}},{passive:true});
  w.addEventListener('resize',onScroll);onScroll();

  /* ---- mobile menu ---- */
  var sheet=$('#sheet');
  $('#burger').addEventListener('click',function(){sheet.classList.toggle('open')});
  $$('a',sheet).forEach(function(a){a.addEventListener('click',function(){sheet.classList.remove('open')})});

  if(reduce||!fine)return;

  /* ---- cursor ---- */
  var cur=$('#cur'),cx=0,cy=0,tx=0,ty=0;
  d.addEventListener('mousemove',function(e){tx=e.clientX;ty=e.clientY});
  (function loop(){cx+=(tx-cx)*.2;cy+=(ty-cy)*.2;cur.style.transform='translate('+(cx-7)+'px,'+(cy-7)+'px)';requestAnimationFrame(loop)})();
  $$('a,button').forEach(function(el){el.addEventListener('mouseenter',function(){cur.classList.add('big')});el.addEventListener('mouseleave',function(){cur.classList.remove('big')})});

  /* ---- magnetic buttons ---- */
  $$('[data-mag]').forEach(function(b){
    b.addEventListener('mousemove',function(e){var r=b.getBoundingClientRect();b.style.transform='translate('+((e.clientX-r.left-r.width/2)*.25)+'px,'+((e.clientY-r.top-r.height/2)*.35)+'px)'});
    b.addEventListener('mouseleave',function(){b.style.transform=''});
  });

  /* ---- tilt cards + glow ---- */
  $$('[data-tilt]').forEach(function(c){
    c.addEventListener('mousemove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform='perspective(900px) rotateY('+(x*8)+'deg) rotateX('+(-y*8)+'deg) translateY(-6px)'});
    c.addEventListener('mouseleave',function(){c.style.transform=''});
  });
  $$('[data-glow]').forEach(function(c){c.addEventListener('mousemove',function(e){var r=c.getBoundingClientRect();c.style.setProperty('--mx',(e.clientX-r.left)+'px');c.style.setProperty('--my',(e.clientY-r.top)+'px')})});
  $$('[data-dev]').forEach(function(dv){
    var l=$('.laptop',dv);
    dv.addEventListener('mousemove',function(e){var r=dv.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;l.style.setProperty('--ry',(x*10)+'deg');l.style.setProperty('--rx',(-y*8)+'deg')});
    dv.addEventListener('mouseleave',function(){l.style.setProperty('--ry','0deg');l.style.setProperty('--rx','0deg')});
  });
})();
