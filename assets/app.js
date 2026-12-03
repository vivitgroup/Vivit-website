(function(){
  var d=document,w=window,html=d.documentElement,$=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||d).querySelectorAll(s))};
  var reduce=w.matchMedia('(prefers-reduced-motion:reduce)').matches;

  /* language */
  var lang='ar';try{lang=localStorage.getItem('vivit-lang')||'ar'}catch(e){}
  function setLang(l){
    lang=l;html.lang=l;html.dir=l==='ar'?'rtl':'ltr';
    $$('[data-en]').forEach(function(el){var v=el.getAttribute('data-'+l);if(v!=null)el.innerHTML=v});
    $('#lang').textContent=l==='ar'?'EN':'ع';
    try{localStorage.setItem('vivit-lang',l)}catch(e){}
  }
  $('#lang').addEventListener('click',function(){setLang(lang==='ar'?'en':'ar')});
  setLang(lang);

  /* hero line reveal */
  requestAnimationFrame(function(){requestAnimationFrame(function(){$('#hero').classList.add('go')})});

  /* reveals */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
  $$('.rv').forEach(function(el){io.observe(el)});

  /* counters */
  var co=new IntersectionObserver(function(es){es.forEach(function(e){
    if(!e.isIntersecting)return;co.unobserve(e.target);
    var el=e.target,to=parseFloat(el.dataset.count),dec=+el.dataset.dec||0,t0=null;
    if(reduce){el.textContent=to.toFixed(dec);return}
    (function step(t){t0=t0||t;var p=Math.min((t-t0)/1400,1),k=1-Math.pow(1-p,3);el.textContent=(to*k).toFixed(dec);if(p<1)requestAnimationFrame(step)})(performance.now());
  })},{threshold:.5});
  $$('[data-count]').forEach(function(el){co.observe(el)});

  /* scroll: progress, nav hide, hero parallax */
  var nav=$('#nav'),prog=$('#prog'),art=$('.hart'),last=0,tick=false;
  function onScroll(){
    var y=w.scrollY,h=html.scrollHeight-w.innerHeight;
    prog.style.transform='scaleX('+(h>0?y/h:0)+')';
    nav.classList.toggle('hide',y>last&&y>300);last=y;
    if(art&&!reduce&&y<900)art.style.transform='translateY('+(y*.08)+'px)';
    tick=false;
  }
  w.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(onScroll)}},{passive:true});


  /* elevator */
  var lf=$('#lift'),pin=lf&&$('.pin',lf),fl=$('#fl');
  function lift(){if(!lf)return;var r=lf.getBoundingClientRect(),t=r.height-w.innerHeight,p=Math.min(Math.max(-r.top/t,0),1);var e=Math.min(Math.max((p-.15)/.6,0),1);pin.style.setProperty('--p',reduce?1:e.toFixed(3));if(fl)fl.textContent=e>.5?'HOSPITALITY':'TECH';}
  w.addEventListener('scroll',lift,{passive:true});lift();


  /* contact form -> WhatsApp */
  var cf=$('#cf');if(cf)cf.addEventListener('submit',function(e){e.preventDefault();var f=cf.elements,t='VIVIT — '+f.n.value+(f.c.value?' ('+f.c.value+')':'')+'\n'+f.s.value+'\n'+f.m.value;w.open('https://wa.me/201156802222?text='+encodeURIComponent(t),'_blank','noopener')});

  /* menu */
  var sh=$('#sheet');
  $('#burger').addEventListener('click',function(){sh.classList.toggle('open')});
  $$('#sheet a').forEach(function(a){a.addEventListener('click',function(){sh.classList.remove('open')})});

  /* reels: lazy load, play only when visible */
  var vio=new IntersectionObserver(function(es){es.forEach(function(e){
    var v=e.target;
    if(e.isIntersecting){if(!v.src&&v.dataset.src)v.src=v.dataset.src;v.play().catch(function(){})}else v.pause();
  })},{threshold:.2});
  if(!reduce)$$('video[data-src]').forEach(function(v){vio.observe(v)});
})();
