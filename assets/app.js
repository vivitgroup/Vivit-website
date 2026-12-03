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
  requestAnimationFrame(function(){requestAnimationFrame(function(){var hh=$('#hero');if(hh)hh.classList.add('go')})});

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




  /* contact form -> WhatsApp */
  var cf=$('#cf');if(cf)cf.addEventListener('submit',function(e){e.preventDefault();var f=cf.elements,t='VIVIT — '+f.n.value+(f.c.value?' ('+f.c.value+')':'')+'\n'+f.s.value+'\n'+f.m.value;w.open('https://wa.me/201156802222?text='+encodeURIComponent(t),'_blank','noopener')});


  /* scroll-scrubbed scenes */
  var scenes=$$('.scene').map(function(sc){var v=$('video[data-scrub]',sc);return {sc:sc,v:v,cur:0,tgt:0,dur:0,vend:sc.id==='lift'?0.58:0.92,loaded:false,pend:0}});
  var sio=new IntersectionObserver(function(es){es.forEach(function(e){scenes.forEach(function(s){if(s.sc===e.target&&e.isIntersecting&&!s.loaded){s.loaded=true;s.v.src=s.v.dataset.scrub;s.v.addEventListener('loadedmetadata',function(){s.dur=s.v.duration||0});s.v.addEventListener('loadeddata',function(){var pr=s.v.play();if(pr&&pr.then)pr.then(function(){s.v.pause();s.v.currentTime=0.001}).catch(function(){})});s.v.load()}})})},{rootMargin:'120% 0px'});
  scenes.forEach(function(s){sio.observe(s.sc)});
  function tickScenes(){
    scenes.forEach(function(s){
      var r=s.sc.getBoundingClientRect(),vh=w.innerHeight,t=r.height-vh,p=Math.min(Math.max(-r.top/t,0),1);
      if(r.bottom<-50||r.top>vh+50)return;
      if(!s.dur&&s.v.duration)s.dur=s.v.duration;
      s.tgt=reduce?s.dur:Math.min(p/s.vend,1)*s.dur;
      s.cur+=(s.tgt-s.cur)*0.28;
      if(s.dur&&Math.abs(s.v.currentTime-s.cur)>0.025){try{s.v.currentTime=s.cur}catch(e){}}
      var caps=$$('.cap',s.sc),act=-1;caps.forEach(function(c,i){if(p>=parseFloat(c.dataset.at))act=i});caps.forEach(function(c,i){c.classList.toggle('on',i===act)});
      var k=$('.kpi',s.sc);if(k)k.classList.toggle('on',p>=parseFloat(k.dataset.at));
      var fp=$('.fp',s.sc);if(fp){var on=p>=0.62;fp.classList.toggle('on',on);s.sc.classList.toggle('fpon',on)}
    });
    requestAnimationFrame(tickScenes);
  }
  if(scenes.length)requestAnimationFrame(tickScenes);


  /* service explorer */
  $$('.stt').forEach(function(b){b.addEventListener('click',function(){var i=b.dataset.st;$$('.stt').forEach(function(x){x.classList.toggle('on',x===b)});$$('.spane').forEach(function(x){x.classList.toggle('on',x.dataset.p===i);x.scrollLeft=0})})});

  /* menu */
  var sh=$('#sheet');
  $('#burger').addEventListener('click',function(){sh.classList.toggle('open')});
  $$('#sheet a').forEach(function(a){a.addEventListener('click',function(){sh.classList.remove('open')})});

  /* reels: lazy load, play only when visible */
  var vio=new IntersectionObserver(function(es){es.forEach(function(e){
    var v=e.target;
    if(e.isIntersecting){if(!v.src&&v.dataset.src){v.src=v.dataset.src;if(v.dataset.t){v.addEventListener('loadedmetadata',function(){try{v.currentTime=parseFloat(v.dataset.t)}catch(e){}},{once:true})}}v.play().catch(function(){})}else v.pause();
  })},{threshold:.2});
  if(!reduce)$$('video[data-src]').forEach(function(v){vio.observe(v)});
})();
