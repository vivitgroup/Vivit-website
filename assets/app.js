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
    img.alt='';img.decoding='async';
    img.onload=function(){s.insertBefore(img,s.firstChild);var t=$('.tag',s);if(t)t.remove()};
    img.src='assets/gen/'+n+'.webp';
  });


  /* ---- reels: lazy-load real videos, play only when visible ---- */
  var vio=new IntersectionObserver(function(es){es.forEach(function(e){
    var v=e.target;
    if(e.isIntersecting){if(!v.src&&v.dataset.src)v.src=v.dataset.src;v.play().catch(function(){})}else v.pause();
  })},{threshold:.2});
  if(!reduce)$$('.rl video').forEach(function(v){vio.observe(v)});

  /* ---- loader: elevator LED display (WELCOME -> up arrow) ---- */
  var G={W:['10001','10001','10001','10101','10101','11011','10001'],E:['11111','10000','10000','11110','10000','10000','11111'],L:['10000','10000','10000','10000','10000','10000','11111'],C:['01111','10000','10000','10000','10000','10000','01111'],O:['01110','10001','10001','10001','10001','10001','01110'],M:['10001','11011','10101','10101','10001','10001','10001'],'^':['00100','01110','10101','00100','00100','00100','00100']};
  var led=$('#led'),lc=led.getContext('2d');
  function drawLed(word){
    lc.clearRect(0,0,led.width,led.height);
    var cols=word.length*6-1,sz=Math.min(led.width/cols,led.height/7),r=sz*.36,ox=(led.width-cols*sz)/2,oy=(led.height-7*sz)/2;
    for(var ci=0;ci<word.length;ci++){var g=G[word[ci]];for(var y=0;y<7;y++)for(var x=0;x<5;x++){
      var on=g[y][x]==='1';lc.beginPath();lc.arc(ox+(ci*6+x+.5)*sz,oy+(y+.5)*sz,r,0,7);lc.fillStyle=on?'#fff':'rgba(255,255,255,.08)';lc.fill();}}
  }
  function start(){
    $('#loader').classList.add('done');d.body.classList.remove('loading');
    $$('#h1 .line').forEach(function(l,i){setTimeout(function(){l.classList.add('in')},350+i*140)});
  }
  drawLed('WELCOME');
  var ready=Promise.race([d.fonts&&d.fonts.ready?d.fonts.ready:Promise.resolve(),new Promise(function(r){setTimeout(r,1200)})]);
  ready.then(function(){
    if(reduce){start();return}
    setTimeout(function(){drawLed('^');setTimeout(start,650)},900);
  });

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


  /* ---- tree (apple-tree reel): grows when visible ---- */
  (function(){
    var svg=$('#treesvg');if(!svg)return;
    var NS='http://www.w3.org/2000/svg',seed=7;
    function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647}
    var parts=[],tips=[];
    function branch(x,y,a,len,depth,w){
      var x2=x+Math.cos(a)*len,y2=y+Math.sin(a)*len;
      parts.push({x:x,y:y,x2:x2,y2:y2,d:depth,w:w});
      if(depth>=8){tips.push([x2,y2]);return}
      var n=depth<2?3:2;
      for(var i=0;i<n;i++){var da=(i-(n-1)/2)*(.55+rnd()*.3)+(rnd()-.5)*.25;branch(x2,y2,a+da,len*(.72+rnd()*.1),depth+1,w*.7)}
    }
    branch(500,560,-Math.PI/2,120,0,16);
    var g=d.createElementNS(NS,'g');svg.appendChild(g);
    parts.forEach(function(p){var l=d.createElementNS(NS,'path');l.setAttribute('class','br');l.setAttribute('d','M'+p.x+' '+p.y+'L'+p.x2+' '+p.y2);l.setAttribute('stroke-width',Math.max(.8,p.w));
      var len=Math.hypot(p.x2-p.x,p.y2-p.y);l.style.strokeDasharray=len;l.style.strokeDashoffset=len;l.style.transition='stroke-dashoffset .6s ease '+(p.d*.35)+'s';g.appendChild(l)});
    var best=tips.reduce(function(a,t){return Math.abs(t[0]-500)+t[1]*.1<Math.abs(a[0]-500)+a[1]*.1?t:a},tips[0]);
    tips.forEach(function(t,i){var c=d.createElementNS(NS,'circle');c.setAttribute('cx',t[0]);c.setAttribute('cy',t[1]);
      var apple=t===best;c.setAttribute('r',apple?11:4+rnd()*3);c.setAttribute('class',apple?'ap':'lf');c.style.opacity=0;c.style.transition='opacity .6s ease '+(3.4+rnd()*.8)+'s';c.dataset.l=1;g.appendChild(c)});
    var tio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){tio.disconnect();
      $$('.br',svg).forEach(function(l){l.style.strokeDashoffset=0});$$('[data-l]',svg).forEach(function(c){c.style.opacity=1})}})},{threshold:.3});
    if(reduce){$$('.br',svg).forEach(function(l){l.style.strokeDashoffset=0;l.style.transition='none'});$$('[data-l]',svg).forEach(function(c){c.style.opacity=1})}else tio.observe(svg);
  })();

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
