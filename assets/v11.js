/* VIVIT v11 — tiny, no scroll-scrub. IntersectionObserver + CSS only. */
(function(){
var d=document,$=function(s,r){return(r||d).querySelector(s)},$$=function(s,r){return[].slice.call((r||d).querySelectorAll(s))};
var ST={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
var SS={get:function(k){try{return sessionStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{sessionStorage.setItem(k,v)}catch(e){}},del:function(k){try{sessionStorage.removeItem(k)}catch(e){}}};
var PORT=function(){return matchMedia('(orientation:portrait)').matches?'-9x16':''};
var LP=function(c,n){return '/assets/p/LOBBY-06-'+{mkt:'MARK',tech:'TECH',hosp:'HOSP'}[c]+'-0'+n+PORT()+'.webp'};
var URLS={mkt:'/vivit-marketing',tech:'/tech',hosp:'/hospitality',lobby:'/'};
var COL={mkt:'#A71A25',tech:'#0B0F14',hosp:'#B8832E',lobby:'#7A1420'};
/* ---------- language ---------- */
var lang=ST.get('vivit-lang')||'ar';
function applyLang(l){lang=l;ST.set('vivit-lang',l);var h=d.documentElement;h.lang=l;h.dir=l==='ar'?'rtl':'ltr';
 $$('[data-en]').forEach(function(e){var v=e.getAttribute('data-'+l);if(v!=null)e.innerHTML=v});
 $$('[data-ph-en]').forEach(function(e){e.placeholder=e.getAttribute('data-ph-'+l)});
 $$('.lang').forEach(function(b){b.textContent=l==='ar'?'EN':'عربي'});
 $$('option[data-en]').forEach(function(o){o.textContent=o.getAttribute('data-'+l)});}
applyLang(lang);
$$('.lang').forEach(function(b){b.addEventListener('click',function(){applyLang(lang==='ar'?'en':'ar')})});
/* ---------- progress bar ---------- */
var pr=$('#prog'),tk=0;
if(pr)addEventListener('scroll',function(){if(tk)return;tk=requestAnimationFrame(function(){tk=0;var h=d.documentElement.scrollHeight-innerHeight;pr.style.transform='scaleX('+(h>0?scrollY/h:0)+')'})},{passive:true});
/* ---------- reveal / counters / steppers ---------- */
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');e.target.dispatchEvent(new Event('seen'));io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.12}):null;
$$('.rv,[data-count],.lg,.term,[data-step]').forEach(function(e){io?io.observe(e):e.classList.add('in')});
function count(e){var to=parseFloat(e.dataset.count),dec=(e.dataset.dec|0),pre=e.dataset.pre||'',suf=e.dataset.suf||'',t0=performance.now(),D=1300;
 (function f(t){var p=Math.min(1,(t-t0)/D);p=1-Math.pow(1-p,3);e.textContent=pre+(to*p).toLocaleString('en',{minimumFractionDigits:dec,maximumFractionDigits:dec})+suf;if(p<1)requestAnimationFrame(f)})(t0)}
$$('[data-count]').forEach(function(e){e.addEventListener('seen',function(){count(e)})});
/* frame steppers (wire / door): step frames while visible */
$$('[data-step]').forEach(function(box){var im=$$('img',box),caps=$$('.wcap span'),i=0,t=null,loop=box.dataset.loop==='1',ms=+box.dataset.step||800;
 function show(n){im.forEach(function(x,k){x.classList.toggle('on',k===n)});if(box.dataset.caps)$$('#'+box.dataset.caps+' span').forEach(function(x,k){x.classList.toggle('on',k===n)})}
 function run(){clearInterval(t);i=0;show(0);t=setInterval(function(){i++;if(i>=im.length){if(loop){i=0}else{clearInterval(t);i=im.length-1;return}}show(i)},ms)}
 box.addEventListener('seen',run);box.addEventListener('click',run);show(0)});
/* ---------- services filter + show-all + preselect ---------- */
var sg=$('.sgrid'),flt='all';
function paint(){$$('.sc').forEach(function(v){var more=v.hasAttribute('data-more'),show=flt==='all'?(!more||(sg&&sg.classList.contains('all'))):v.dataset.st===flt;v.hidden=!show;if(show)v.classList.add('in')})}
$$('.fchip').forEach(function(c){c.addEventListener('click',function(){$$('.fchip').forEach(function(x){x.classList.remove('on')});c.classList.add('on');flt=c.dataset.f;paint()})});
var mb=$('#moresv');if(mb)mb.addEventListener('click',function(){sg.classList.add('all');mb.parentNode.hidden=true;paint()});
var HAS=!!$('#contact');
if(HAS)$$('a[href="/contact"]').forEach(function(a){a.setAttribute('href','#contact')});
$$('.sc').forEach(function(s){s.addEventListener('click',function(e){var sel=$('#cf select');if(sel)sel.value=s.dataset.name;if(HAS){e.preventDefault();$('#contact').scrollIntoView()}})});
/* ---------- nav: lobby dropdown + burger ---------- */
var lm=$('.lmenu');if(lm){var lb2=$('.lbtn',lm);lb2.addEventListener('click',function(e){e.stopPropagation();var o=lm.classList.toggle('open');lb2.setAttribute('aria-expanded',o)});d.addEventListener('click',function(){lm.classList.remove('open')})}
var bg=$('.burger'),mn=$('#mnav');if(bg&&mn){bg.addEventListener('click',function(){var o=mn.classList.toggle('on');bg.setAttribute('aria-expanded',o);d.body.style.overflow=o?'hidden':''});$$('a',mn).forEach(function(x){x.addEventListener('click',function(){mn.classList.remove('on');d.body.style.overflow=''})})}
/* ---------- pendulum ---------- */
var pe=$('.pend[data-words]');
if(pe){var needs=JSON.parse(pe.dataset.words),you=JSON.parse(pe.dataset.you),sg=$('.sg',pe),pv=$('.pv',pe),n=0,wi=0;
 function set(txt){sg.setAttribute('data-en',txt[0]);sg.setAttribute('data-ar',txt[1]);sg.textContent=lang==='ar'?txt[1]:txt[0]}
 set(needs[0]);
 pv.addEventListener('animationiteration',function(){n++;if(n%2===1){set(you)}else{wi=(wi+1)%needs.length;set(needs[wi])}});
 var po=new IntersectionObserver(function(es){es.forEach(function(e){pe.classList.toggle('run',e.isIntersecting)})},{threshold:.2});po.observe(pe)}
/* ---------- terminal typing ---------- */
var tm=$('.term');
if(tm){var L=JSON.parse(tm.dataset.lines),b=$('.tbody',tm),started=0;
 tm.addEventListener('seen',function(){if(started)return;started=1;var li=0;(function nextLine(){if(li>=L.length)return;var ln=L[li++],el=d.createElement('div');el.className=ln.k;b.appendChild(el);var ci=0;(function ch(){el.textContent=ln.t.slice(0,++ci);if(ci<ln.t.length)setTimeout(ch,ln.k==='cmd'?32:10);else setTimeout(nextLine,ln.k==='cmd'?260:120)})()})()})}
/* ---------- checklist ---------- */
$$('.lg').forEach(function(box){box.addEventListener('seen',function(){$$('li',box).forEach(function(li,k){setTimeout(function(){li.classList.add('in')},k*300)})})});
/* ---------- real videos: play only while visible ---------- */
$$('video[data-play]').forEach(function(v){if(!io)return;var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){v.preload='auto';v.play().catch(function(){})}else v.pause()})},{threshold:.35});o.observe(v)});
/* lobby intro: elevator film, once per session */
var intro=$('#intro');
if(intro){var iv=$('video',intro);function endIntro(){intro.classList.remove('on');iv.pause();SS.set('vv-intro','1')}
 if(!SS.get('vv-intro')){intro.classList.add('on');var pp=iv.play();if(pp&&pp.catch)pp.catch(endIntro);iv.addEventListener('ended',endIntro);setTimeout(endIntro,13000)}
 $('.skipi',intro).addEventListener('click',endIntro)}
/* ---------- lightbox ---------- */
var lb=$('#lb');
if(lb){$$('[data-big]').forEach(function(x){x.addEventListener('click',function(){$('img',lb).src=x.dataset.big;lb.classList.add('on')})});lb.addEventListener('click',function(){lb.classList.remove('on')})}
/* ---------- burger-less mobile nav: links hidden under 1000px (sticky CTA used) ---------- */
/* ---------- whatsapp form ---------- */
var cf=$('#cf');
if(cf)cf.addEventListener('submit',function(e){e.preventDefault();var f=new FormData(cf),m='VIVIT\n'+(f.get('n')||'')+(f.get('c')?' · '+f.get('c'):'')+'\n'+(f.get('s')||'')+'\n'+(f.get('m')||'');open('https://wa.me/201156802222?text='+encodeURIComponent(m),'_blank');setTimeout(function(){location.href='/thanks'},500)});
/* ---------- curtain + arrival ---------- */
var cur=$('#curtain');
function go(co){var u=URLS[co]||'/';if(!cur){location.href=u;return}cur.style.background=COL[co]||'#A71A25';cur.classList.add('in');SS.set('vv-curtain',co);setTimeout(function(){location.href=u},400)}
$$('a[data-go]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();go(a.dataset.go)})});
var vc=SS.get('vv-curtain');
if(vc&&cur){cur.style.background=COL[vc]||'#A71A25';cur.classList.add('hold');SS.del('vv-curtain');requestAnimationFrame(function(){requestAnimationFrame(function(){cur.classList.remove('hold');cur.classList.add('out');setTimeout(function(){cur.classList.remove('out')},600)})})}
var av=SS.get('vv-arrive'),ar=$('#arrive');
if(av&&ar&&d.body.dataset.co===av){ar.style.backgroundImage='url('+LP(av,8)+')';ar.hidden=false;SS.del('vv-arrive');setTimeout(function(){ar.remove()},1200)}else if(ar){ar.remove()}
/* ---------- lobby elevator ---------- */
var lobby=$('.lobby');
if(lobby){var panel=$('.panel'),imgs=$$('img',panel),lcd=$('.lcd'),bts=$$('.bt'),ride=$('#ride'),busy=0;
 var TXT=['طالع؟','أنهي دور؟'],ti=0;lcd.textContent=TXT[0];var lt=setInterval(function(){if(busy)return;ti=1-ti;lcd.textContent=TXT[ti]},2400);
 var NAMES={hosp:'3',tech:'2',mkt:'1'};
 var pl={};function pre(c){if(pl[c])return;pl[c]=1;for(var i=1;i<=8;i++){(new Image).src=LP(c,i)}}
 function lit(c){imgs.forEach(function(i){i.classList.toggle('on',i.dataset.s===(c||'off'))})}
 bts.forEach(function(b){var c=b.dataset.co;b.addEventListener('mouseenter',function(){if(!busy)lit(c);pre(c)});b.addEventListener('touchstart',function(){pre(c)},{passive:true});b.addEventListener('mouseleave',function(){if(!busy)lit()});b.addEventListener('focus',function(){if(!busy)lit(c)});b.addEventListener('blur',function(){if(!busy)lit()});b.addEventListener('click',function(){pick(c)})});
 addEventListener('keydown',function(e){var m={'1':'mkt','2':'tech','3':'hosp'}[e.key];if(m)pick(m)});
 var last=ST.get('vv-last'),cont=$('#cont');if(cont&&last&&URLS[last]&&last!=='lobby'){cont.hidden=false;cont.href=URLS[last];$('b',cont).textContent={mkt:'Marketing',tech:'Technology',hosp:'Hospitality'}[last];cont.addEventListener('click',function(e){e.preventDefault();pick(last)})}
 function pick(c){if(busy)return;busy=1;lit(c);ST.set('vv-last',c);lcd.textContent='تمام ✓';var fl=+NAMES[c],k=1;
  setTimeout(function(){lcd.textContent='▲ 1';var t=setInterval(function(){k++;lcd.textContent='▲ '+k;if(k>=fl){clearInterval(t);setTimeout(open,380)}},430);if(fl===1){clearInterval(t);setTimeout(open,380)}},650);
  function open(){lcd.textContent='🔔';ride.classList.add('on');var f=1;
   function frames(){(function step(){ride.style.backgroundImage='url('+LP(c,f)+')';if(f<8){f++;setTimeout(step,150)}else{done()}})()}
   function done(){SS.set('vv-arrive',c);setTimeout(function(){go(c)},350)}
   if(lobby.dataset.ride){var v=d.createElement('video');v.muted=true;v.playsInline=true;v.src='/assets/vid/VID-0'+({mkt:3,tech:4,hosp:5}[c])+(PORT()||'-16x9')+'.mp4';v.style.cssText='width:100%;height:100%;object-fit:cover';ride.appendChild(v);v.addEventListener('ended',done);v.addEventListener('error',function(){ride.removeChild(v);frames()});var pp=v.play();if(pp&&pp.catch)pp.catch(function(){ride.removeChild(v);frames()});setTimeout(function(){if(!SS.get('vv-arrive'))done()},9000)}else frames()}}}
if('serviceWorker' in navigator)addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})});
})();
