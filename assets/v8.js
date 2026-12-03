/* VIVIT v8 — behaviours. Vanilla, no deps. */
(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var clamp=function(v,a,b){return Math.max(a,Math.min(b,v))};
var CO=document.body.getAttribute('data-co');
var COL={mkt:'#A71A25',tech:'#0B0F14',hosp:'#B8832E',lobby:'#2a0a0e'};
var URLS={mkt:'/vivit-marketing',tech:'/tech',hosp:'/hospitality',lobby:'/'};
var store={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
var sess={get:function(k){try{return sessionStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{sessionStorage.setItem(k,v)}catch(e){}},del:function(k){try{sessionStorage.removeItem(k)}catch(e){}}};

/* ---------- language ---------- */
var lang=store.get('vivit-lang')||'ar';
function applyLang(l){
  lang=l;store.set('vivit-lang',l);
  var h=document.documentElement;h.lang=l;h.dir=l==='ar'?'rtl':'ltr';
  $$('[data-en]').forEach(function(e){var v=e.getAttribute(l==='ar'?'data-ar':'data-en');if(v!=null)e.innerHTML=v});
  $$('[data-ph-en]').forEach(function(e){e.placeholder=e.getAttribute(l==='ar'?'data-ph-ar':'data-ph-en')});
  var b=$('#lang');if(b)b.textContent=l==='ar'?'EN':'عربي';
  document.dispatchEvent(new CustomEvent('vv-lang',{detail:l}));
}
var lb=$('#lang');if(lb)lb.addEventListener('click',function(){applyLang(lang==='ar'?'en':'ar')});
applyLang(lang);

/* ---------- nav ---------- */
var burger=$('#burger'),sheet=$('#sheet');
if(burger)burger.addEventListener('click',function(){sheet.classList.toggle('on')});
$$('#sheet a').forEach(function(a){a.addEventListener('click',function(){sheet.classList.remove('on')})});
var prog=$('#prog'),stk=$('#stk');
function onScroll(){
  var h=document.documentElement,max=h.scrollHeight-innerHeight;
  if(prog)prog.style.transform='scaleX('+(max>0?scrollY/max:0)+')';
  if(stk)stk.classList.toggle('on',scrollY>innerHeight*.6);
  var hb=$('.hero .hb img');if(hb&&!RM&&scrollY<innerHeight)hb.style.setProperty('--py',(scrollY*.12)+'px');
}
addEventListener('scroll',onScroll,{passive:true});onScroll();

/* ---------- reveal + counters ---------- */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
$$('.rv').forEach(function(e){io.observe(e)});
var cio=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;cio.unobserve(e.target);var t=+e.target.getAttribute('data-count'),s=performance.now();(function f(n){var k=clamp((n-s)/1200,0,1);e.target.textContent=Math.round(t*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f)})(s)})},{threshold:.4});
$$('[data-count]').forEach(function(e){cio.observe(e)});

/* ---------- lazy imgs ---------- */
var lio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=e.target;if(i.dataset.src){i.src=i.dataset.src;i.removeAttribute('data-src')}lio.unobserve(i)}})},{rootMargin:'120% 0px'});
$$('img[data-src]').forEach(function(i){lio.observe(i)});

/* ---------- pinned image-sequence scenes ---------- */
var scenes=$$('.scene').map(function(s){
  var imgs=$$('.stg.seq>img',s),lay=$$('.stg.layers .ly[data-at]',s),caps=$$('.cp b',s),dots=$$('.dots i',s);
  var sio=new IntersectionObserver(function(es){if(es[0].isIntersecting){$$('img[data-src]',s).forEach(function(i){i.src=i.dataset.src;i.removeAttribute('data-src')});sio.disconnect()}},{rootMargin:'150% 0px'});
  sio.observe(s);
  return {el:s,imgs:imgs,lay:lay,caps:caps,dots:dots,cur:-1};
});
function tickScenes(){
  var nav=64;
  scenes.forEach(function(S){
    var r=S.el.getBoundingClientRect(),tot=r.height-(innerHeight-nav);
    if(r.bottom<0||r.top>innerHeight)return;
    var p=clamp((nav-r.top)/tot,0,1),n=S.imgs.length||(S.lay.length+1),i=Math.min(n-1,Math.floor(p*n));
    if(S.lay.length){i=0;S.lay.forEach(function(l){var on=p>=+l.dataset.at;l.classList.toggle('on',on);if(on)i++});i=Math.min(i,n-1)}
    if(i!==S.cur){
      S.cur=i;S.imgs.forEach(function(m,k){m.classList.toggle('on',k===i)});
      S.caps.forEach(function(c,k){c.style.display=(k===Math.min(S.caps.length-1,Math.floor(i*S.caps.length/n)))?'inline-block':'none'});
      S.dots.forEach(function(d,k){d.classList.toggle('on',k===i)});
    }
  });
}

/* ---------- pendulum "we got you" ---------- */
var pends=$$('.pend').map(function(el){
  var words=JSON.parse(el.getAttribute('data-words')),you=JSON.parse(el.getAttribute('data-you'));
  return {el:el,rope:$('.rope',el),tile:$('.tile',el),tb:$('.tile b',el),chips:$('.pchips',el),words:words,you:you,side:0,n:0};
});
function setTile(P,isYou,txt){
  P.tile.classList.toggle('you',isYou);
  P.tb.setAttribute('data-en',txt[0]);P.tb.setAttribute('data-ar',txt[1]);P.tb.innerHTML=txt[lang==='ar'?1:0];
}
pends.forEach(function(P){setTile(P,false,P.words[0])});
function tickPend(){
  var nav=64;
  pends.forEach(function(P){
    var r=P.el.getBoundingClientRect(),tot=r.height-(innerHeight-nav);
    if(r.bottom<0||r.top>innerHeight)return;
    var p=clamp((nav-r.top)/tot,0,1),C=P.words.length+.5,A=34;
    var end=clamp((p-.84)/.16,0,1),env=1-end*end*(3-2*end);
    var ang=-A*Math.cos(p*C*2*Math.PI)*env;
    P.rope.style.transform='rotate('+ang.toFixed(2)+'deg)';
    var side=ang>A*.8?1:(ang<-A*.8?-1:P.side);
    if(p>.9){if(P.side!==2){P.side=2;setTile(P,true,P.you)}}
    else if(side!==P.side){
      P.side=side;
      if(side===1){P.n=Math.min(P.words.length-1,Math.max(0,Math.round(p*C-.5)));setTile(P,false,P.words[P.n])}
      else if(side===-1){setTile(P,true,P.you)}
    }
    P.chips.classList.toggle('on',p>.9);
  });
}
document.addEventListener('vv-lang',function(){pends.forEach(function(P){P.tb.innerHTML=P.tb.getAttribute(lang==='ar'?'data-ar':'data-en')})});

var ticking=false;
addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(function(){tickScenes();tickPend();ticking=false})}},{passive:true});
addEventListener('resize',function(){tickScenes();tickPend()});
tickScenes();tickPend();

/* ---------- services explorer ---------- */
$$('.stt').forEach(function(b){b.addEventListener('click',function(){var i=b.dataset.st;$$('.stt').forEach(function(x){x.classList.toggle('on',x===b)});$$('.spane').forEach(function(x){x.classList.toggle('on',x.dataset.p===i);x.scrollLeft=0})})});

/* ---------- split-flap board ---------- */
var CH='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789%+.,x';
$$('.flip').forEach(function(f){
  var rows=JSON.parse(f.getAttribute('data-rows')),W=Math.max.apply(null,rows.map(function(r){return r.length}));
  f.innerHTML='';
  var cells=[];
  rows.forEach(function(t,ri){
    var row=document.createElement('div');row.className='flrow'+(ri===0?' hl':'');
    for(var i=0;i<W;i++){var c=document.createElement('span');c.className='flc sp';c.textContent=' ';row.appendChild(c);cells.push({el:c,t:(t[i]||' ').toUpperCase(),d:ri*260+i*45})}
    f.appendChild(row);
  });
  var done=false;
  new IntersectionObserver(function(es,ob){if(!es[0].isIntersecting||done)return;done=true;ob.disconnect();
    cells.forEach(function(c){
      var st=performance.now()+c.d,flips=6+Math.floor(Math.random()*6),k=0;
      (function loop(){
        if(performance.now()<st)return setTimeout(loop,40);
        if(k<flips){c.el.classList.remove('sp');c.el.classList.add('go');c.el.textContent=CH[Math.floor(Math.random()*CH.length)];k++;setTimeout(loop,70)}
        else{c.el.classList.remove('go');c.el.textContent=c.t;if(c.t===' ')c.el.classList.add('sp')}
      })();
    });
  },{threshold:.4}).observe(f);
});

/* ---------- terminal ---------- */
$$('.term').forEach(function(t){
  var body=$('.tbody',t),lines=JSON.parse(t.getAttribute('data-lines')),done=false;
  new IntersectionObserver(function(es,ob){if(!es[0].isIntersecting||done)return;done=true;ob.disconnect();
    var li=0,ci=0,out='';
    (function type(){
      if(li>=lines.length){body.innerHTML=out+'<span class="cur"></span>';return}
      var L=lines[li],txt=L.t;
      if(L.k==='cmd'){
        if(ci<=txt.length){body.innerHTML=out+'<span class="dim">$ </span>'+txt.slice(0,ci)+'<span class="cur"></span>';ci++;setTimeout(type,RM?0:38)}
        else{out+='<span class="dim">$ </span>'+txt+'\n';li++;ci=0;setTimeout(type,300)}
      }else{out+='<span class="'+(L.k||'')+'">'+txt+'</span>\n';body.innerHTML=out;li++;setTimeout(type,RM?0:260)}
    })();
  },{threshold:.35}).observe(t);
});

/* ---------- stack + launch ---------- */
$$('.stackw').forEach(function(s){new IntersectionObserver(function(es,ob){if(es[0].isIntersecting){s.classList.add('in');ob.disconnect()}},{threshold:.3}).observe(s)});
$$('.lchk').forEach(function(s){var lis=$$('li',s);new IntersectionObserver(function(es,ob){if(!es[0].isIntersecting)return;ob.disconnect();lis.forEach(function(l,i){setTimeout(function(){l.classList.add('on')},500+i*520)});setTimeout(function(){s.classList.add('go')},500+lis.length*520)},{threshold:.4}).observe(s)});

/* ---------- lightbox ---------- */
var LB=$('#lb');
if(LB){
  var lbi=$('img',LB);
  $$('[data-big]').forEach(function(e){e.addEventListener('click',function(){lbi.src=e.getAttribute('data-big');LB.classList.add('on')});e.addEventListener('keydown',function(ev){if(ev.key==='Enter')e.click()})});
  LB.addEventListener('click',function(){LB.classList.remove('on')});
  addEventListener('keydown',function(e){if(e.key==='Escape')LB.classList.remove('on')});
}

/* ---------- WhatsApp form ---------- */
var cf=$('#cf');
if(cf)cf.addEventListener('submit',function(e){e.preventDefault();var d=new FormData(cf);
  var m='VIVIT '+(CO||'')+' — '+(d.get('n')||'')+(d.get('c')?' · '+d.get('c'):'')+'\n'+(d.get('s')||'')+'\n'+(d.get('m')||'');
  window.open('https://wa.me/201156802222?text='+encodeURIComponent(m),'_blank')});

/* ---------- page transitions (curtain) ---------- */
var cur=$('#curtain');
function curtainGo(co,href){
  if(!cur){location.href=href;return}
  cur.style.setProperty('--c',COL[co]||'#A71A25');
  var lg=$('img',cur);if(lg)lg.src={mkt:'/assets/img/vivit-mark.png',tech:'/assets/img/vivit-tech-logo.png',hosp:'/assets/img/vivit-hosp-mark.png',lobby:'/assets/img/vivit-mark.png'}[co]||'';
  cur.classList.add('cover');sess.set('vv-curtain',co);
  setTimeout(function(){location.href=href},RM?0:520);
}
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a[data-go]');
  if(!a||e.metaKey||e.ctrlKey||e.shiftKey)return;
  e.preventDefault();var co=a.getAttribute('data-go');store.set('vv-last',co);curtainGo(co,a.getAttribute('href'));
});
var pc=sess.get('vv-curtain');
if(pc&&cur){
  sess.del('vv-curtain');
  cur.style.setProperty('--c',COL[pc]||'#A71A25');cur.classList.add('hold');
  requestAnimationFrame(function(){requestAnimationFrame(function(){cur.classList.remove('hold');cur.classList.add('leave');setTimeout(function(){cur.classList.remove('leave');cur.style.display='none'},700)})});
}

/* ---------- arrival: doors open onto this floor ---------- */
var arr=$('#arrive'),av=sess.get('vv-arrive');
if(arr&&av===CO&&!RM){
  sess.del('vv-arrive');
  var P=innerHeight>innerWidth?'P':'L';
  arr.style.backgroundImage='url(/assets/v/01-gateway/elevator/doors/elev-doors-'+CO+'-08-'+P+'.webp)';
  arr.hidden=false;
  setTimeout(function(){arr.classList.add('go')},350);
  setTimeout(function(){arr.hidden=true},1500);
}else if(arr){arr.hidden=true;sess.del('vv-arrive')}

/* ---------- lobby / elevator gateway ---------- */
var lob=$('.lobby');
if(lob){
  var lcd=$('.lcd',lob),btns=$$('.bt',lob),pimgs=$$('.pimg',lob),dfx=$('.doorsfx',lob),busy=false,ready=false;
  var FL={hosp:{n:3,en:'VIVIT HOSPITALITY',ar:'فيفيت هوسبيتاليتي'},tech:{n:2,en:'VIVIT TECH',ar:'فيفيت تك'},mkt:{n:1,en:'VIVIT MARKETING',ar:'فيفيت ماركتينج'}};
  function say(en,ar){lcd.textContent=lang==='ar'?ar:en;lcd.dataset.en=en;lcd.dataset.ar=ar;lcd.classList.remove('blink');void lcd.offsetWidth;lcd.classList.add('blink')}
  document.addEventListener('vv-lang',function(){if(lcd.dataset.en)lcd.textContent=lcd.dataset[lang==='ar'?'ar':'en'];$$('.np',lob).forEach(function(n){n.textContent=FL[n.dataset.co][lang==='ar'?'ar':'en']})});
  $$('.np',lob).forEach(function(n){n.textContent=FL[n.dataset.co][lang==='ar'?'ar':'en']});
  function showPanel(co){pimgs.forEach(function(i){i.classList.toggle('on',i.dataset.s===(co||'unlit'))})}
  var framesCache={};
  function preload(co){if(framesCache[co])return;var P=innerHeight>innerWidth?'P':'L';framesCache[co]=[];for(var i=1;i<=8;i++){var im=new Image();im.src='/assets/v/01-gateway/elevator/doors/elev-doors-'+co+'-0'+i+'-'+P+'.webp';framesCache[co].push(im)}}
  ['mkt','tech','hosp'].forEach(function(c){setTimeout(function(){preload(c)},1200)});
  function ding(){try{var A=new (window.AudioContext||window.webkitAudioContext)(),o=A.createOscillator(),g=A.createGain();o.type='sine';o.frequency.value=880;g.gain.setValueAtTime(.0001,A.currentTime);g.gain.exponentialRampToValueAtTime(.18,A.currentTime+.02);g.gain.exponentialRampToValueAtTime(.0001,A.currentTime+1.1);o.connect(g);g.connect(A.destination);o.start();o.stop(A.currentTime+1.2)}catch(e){}}
  function choose(co){
    if(busy||!ready)return;busy=true;store.set('vv-last',co);
    showPanel(co);say('OK ✓','تمام ✓');preload(co);
    var n=FL[co].n,k=1;
    setTimeout(function(){
      lob.classList.add('riding');
      (function climb(){
        lcd.textContent='▲ '+k;
        if(k<n){k++;setTimeout(climb,RM?0:520)}
        else setTimeout(function(){
          lob.classList.remove('riding');lcd.textContent='● '+n;ding();
          var P=innerHeight>innerWidth?'P':'L';dfx.innerHTML='';
          var fr=framesCache[co];fr.forEach(function(im,i){var c=document.createElement('img');c.src=im.src;c.alt='';dfx.appendChild(c)});
          var imgs=$$('img',dfx),i=0;
          (function open(){imgs.forEach(function(m,j){m.classList.toggle('on',j===i)});
            if(i<imgs.length-1){i++;setTimeout(open,RM?0:130)}
            else setTimeout(function(){sess.set('vv-arrive',co);curtainGo(co,URLS[co])},350)})();
        },RM?0:400);
      })();
    },RM?0:450);
  }
  btns.forEach(function(b){var co=b.dataset.co;
    b.addEventListener('mouseenter',function(){if(!busy){showPanel(co);preload(co)}});
    b.addEventListener('focus',function(){if(!busy)showPanel(co)});
    b.addEventListener('mouseleave',function(){if(!busy)showPanel()});
    b.addEventListener('click',function(){choose(co)});
  });
  addEventListener('keydown',function(e){var m={'1':'mkt','2':'tech','3':'hosp'}[e.key];if(m)choose(m)});
  showPanel();
  var lastco=store.get('vv-last');
  var cont=$('#cont');if(cont&&lastco&&FL[lastco]){cont.hidden=false;cont.href=URLS[lastco];cont.setAttribute('data-go',lastco);$('b',cont).textContent=FL[lastco].en}
  say('Going up?','طالع؟');
  setTimeout(function(){say('Which floor?','أنهي دور؟');ready=true},RM?200:1700);
}

if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('/sw.js').catch(function(){});
})();
