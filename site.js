{
const flags=(location.hash||'').slice(1).split('-').filter(Boolean);
const has=f=>flags.includes(f);
const root=document.documentElement;
// language
function setLang(en){
  root.lang=en?'en':'ar';root.dir=en?'ltr':'rtl';
  document.querySelectorAll('[data-en]').forEach(el=>{if(!el.dataset.ar)el.dataset.ar=el.innerHTML;el.innerHTML=en?el.dataset.en:el.dataset.ar});
  ['alt','aria-label','placeholder'].forEach(a=>document.querySelectorAll(`[data-en-${a}]`).forEach(el=>{if(!el.hasAttribute(`data-ar-${a}`))el.setAttribute(`data-ar-${a}`,el.getAttribute(a)||'');el.setAttribute(a,el.getAttribute(en?`data-en-${a}`:`data-ar-${a}`))}));
  const tl=document.querySelector('title[data-en]');if(tl){if(!tl.dataset.ar)tl.dataset.ar=tl.textContent;document.title=en?tl.dataset.en:tl.dataset.ar}
  document.querySelectorAll('.js-lang').forEach(b=>{b.textContent=en?'ع':'EN';b.setAttribute('aria-label',en?'اعرض الموقع بالعربي':'Switch to English')});
}
let saved=null;try{saved=localStorage.getItem('vv-lang')}catch(e){}
let en=has('en')||(!has('ar')&&saved==='en');setLang(en);
document.querySelectorAll('.js-lang').forEach(b=>b.addEventListener('click',()=>{en=!en;setLang(en);try{localStorage.setItem('vv-lang',en?'en':'ar')}catch(e){}}));
// drawer
const dr=document.getElementById('drawer'),bg=document.querySelector('.burger');
function drawer(on){if(!dr)return;dr.classList.toggle('on',on);bg&&bg.setAttribute('aria-expanded',on);document.body.style.overflow=on?'hidden':''}
bg&&bg.addEventListener('click',()=>drawer(!dr.classList.contains('on')));
dr&&dr.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>drawer(false)));
if(has('drawer'))drawer(true);
// overlays
function open(id){const o=document.getElementById(id);if(!o)return;o.classList.add('on');const f=o.querySelector('input,button,video');f&&f.focus();const v=o.querySelector('video');v&&v.play().catch(()=>{})}
function close(o){o.classList.remove('on');const v=o.querySelector('video');v&&v.pause()}
document.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();const id=b.dataset.open;const o=document.getElementById(id);if(b.dataset.src&&o){const v=o.querySelector('video');v.src=b.dataset.src;v.poster=b.dataset.poster||''}open(id)}));
document.querySelectorAll('.ov').forEach(o=>{o.addEventListener('click',e=>{if(e.target===o||e.target.closest('[data-close]'))close(o)})});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){document.querySelectorAll('.ov.on').forEach(close);drawer(false)}});
if(has('lightbox'))document.querySelector('[data-open=lightbox]')?.click();
if(has('meeting'))open('meeting');
// form states
const form=document.getElementById('form'),ok=document.getElementById('form-ok'),err=document.getElementById('form-err');
function validate(){let bad=0;form.querySelectorAll('[required]').forEach(i=>{const f=i.closest('.v-field');const v=i.value.trim();const isBad=!v||(i.type==='tel'&&v.replace(/\D/g,'').length!==11);f.classList.toggle('is-error',isBad);i.setAttribute('aria-invalid',isBad);bad+=isBad});return !bad}
form&&form.addEventListener('submit',e=>{e.preventDefault();if(!validate())return;form.hidden=true;ok.hidden=false;ok.focus()});
if(has('formerror')&&form){form.querySelectorAll('[required]').forEach(i=>i.value='');form.querySelector('[type=tel]').value='0100 12';validate();err&&(err.hidden=false)}
if(has('formok')&&form){form.hidden=true;ok.hidden=false}
// work states
const wl=document.getElementById('work-grid'),sk=document.getElementById('work-skel'),em=document.getElementById('work-empty');
if(has('workloading')&&wl){wl.hidden=true;sk.hidden=false}
if(has('workempty')&&wl){wl.hidden=true;em.hidden=false}
document.querySelectorAll('.v-tabs .v-tab').forEach(t=>t.addEventListener('click',()=>{t.parentNode.querySelectorAll('.v-tab').forEach(x=>x.setAttribute('aria-selected',x===t));const k=t.dataset.k;if(!wl)return;let n=0;wl.querySelectorAll('[data-k]').forEach(c=>{const s=k==='all'||c.dataset.k.includes(k);c.hidden=!s;n+=s});wl.hidden=!n;em.hidden=!!n}));
document.getElementById('clear-filter')?.addEventListener('click',()=>document.querySelector('.v-tabs .v-tab')?.click());
// the page builds itself as it opens (hero, page head, hanging logo)
let built=false,holdBuild=false;
const build=()=>{if(built)return;built=true;document.querySelectorAll('.hero,.pagehead').forEach(h=>h.classList.add('built'));document.dispatchEvent(new Event('vv:built'))};
// intro
const intro=document.getElementById('intro');
if(intro){
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  let seen=false;try{seen=sessionStorage.getItem('vv-intro')==='1'}catch(e){}
  const show=has('intro')||(!has('nointro')&&!seen&&!reduce);
  if(!show)intro.remove();else{
    try{sessionStorage.setItem('vv-intro','1')}catch(e){}
    holdBuild=true;
    // the doors open, then the elevator waits until the visitor goes down
    const de=document.documentElement;de.classList.add('intro-on');scrollTo(0,0);
    let done=false;const ready=Date.now()+700;
    const end=()=>{if(done)return;done=true;setTimeout(build,250);intro.classList.add('out');de.classList.remove('intro-on');
      document.removeEventListener('keydown',kd);setTimeout(()=>{intro.remove();document.getElementById('main')?.focus?.({preventScroll:true})},850)};
    const busy=()=>!!document.querySelector('.ov.on')||Date.now()<ready;
    intro.querySelectorAll('.js-intro-down').forEach(b=>b.addEventListener('click',end));
    intro.addEventListener('wheel',e=>{if(!busy()&&e.deltaY>12)end()},{passive:true});
    let y0=null;intro.addEventListener('touchstart',e=>{y0=e.touches[0].clientY},{passive:true});
    intro.addEventListener('touchmove',e=>{if(y0!==null&&!busy()&&y0-e.touches[0].clientY>40){y0=null;end()}},{passive:true});
    const kd=e=>{if(busy())return;if(['ArrowDown','PageDown','End'].includes(e.key)||(e.key===' '&&e.target===document.body)){e.preventDefault();end()}};
    document.addEventListener('keydown',kd);
  }
}
if(!holdBuild)requestAnimationFrame(()=>requestAnimationFrame(build));
// reveal
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
}
// ===== batch 2 =====
{
const flags=(location.hash||'').slice(1).split('-').filter(Boolean),has=f=>flags.includes(f);
const isEn=()=>document.documentElement.lang==='en';
// guest / owner switch
const segBtns=document.querySelectorAll('.js-aud [data-aud]');
function aud(k){const g=document.getElementById('aud-guest'),o=document.getElementById('aud-owner');if(!g||!o)return;const el=k==='owner'?o:g;el.scrollIntoView({block:'start',behavior:'smooth'});segBtns.forEach(b=>b.setAttribute('aria-pressed',b.dataset.aud===k));o.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))}
document.querySelectorAll('[data-aud]').forEach(b=>b.addEventListener('click',()=>aud(b.dataset.aud)));
if(has('owner'))aud('owner');
// gallery thumbs
document.querySelectorAll('.gallery').forEach(g=>{const m=g.querySelector('.gallery__main');g.querySelectorAll('.thumb').forEach(b=>b.addEventListener('click',()=>{m.src=b.dataset.full;m.setAttribute('data-ar-alt',b.dataset.alt);m.setAttribute('data-en-alt',b.dataset.enAltFull);m.alt=isEn()?b.dataset.enAltFull:b.dataset.alt;g.querySelectorAll('.thumb').forEach(x=>x.setAttribute('aria-pressed',x===b))}))});
// gallery: room name on the photo, floating strip that moves on by itself (pauses on hover, off for reduced motion)
document.querySelectorAll('.gallery').forEach(g=>{const th=[...g.querySelectorAll('.thumb')];if(th.length<2)return;
  const strip=g.querySelector('.gallery__thumbs'),cap=document.createElement('span');cap.className='gallery__cap';cap.setAttribute('aria-hidden','true');g.prepend(cap);
  const box=g.closest('.udetail__box'),name=box?.querySelector('h2');
  const prog=document.createElement('span');prog.className='gallery__prog';prog.innerHTML='<i></i>';strip.append(prog);
  const cur=()=>th.find(x=>x.getAttribute('aria-pressed')==='true')||th[0];
  const paint=()=>{const b=cur(),en=isEn();cap.innerHTML=`<small>${name?name.textContent:''}</small><b>${en?b.dataset.enAltFull:b.dataset.alt}</b>`;strip.scrollLeft=b.offsetLeft-strip.clientWidth/2+b.offsetWidth/2};
  const restart=()=>{g.classList.remove('play');void g.offsetWidth;if(!matchMedia('(prefers-reduced-motion: reduce)').matches)g.classList.add('play')};
  th.forEach(b=>b.addEventListener('click',()=>{paint();restart()}));
  prog.querySelector('i').addEventListener('animationend',()=>{const i=th.indexOf(cur());th[(i+1)%th.length].click()});
  document.querySelectorAll('.js-lang').forEach(b=>b.addEventListener('click',()=>setTimeout(paint)));
  paint();restart()});
// booking forms
function check(f){let bad=0;f.querySelectorAll('[required]').forEach(i=>{const v=i.value.trim();let x=!v||(i.type==='tel'&&v.replace(/\D/g,'').length!==11);if(!x&&i.dataset.after){const a=document.getElementById(i.dataset.after).value;x=!!a&&v<=a}const fd=i.closest('.v-field');fd.classList.toggle('is-error',x);i.setAttribute('aria-invalid',x);bad+=x});return !bad}
document.querySelectorAll('.js-book').forEach(f=>{const box=f.closest('.book'),err=box.querySelector('.js-err'),ok=box.querySelector('.js-ok');
  f.addEventListener('submit',e=>{e.preventDefault();if(!check(f)){err.hidden=false;f.querySelector('[aria-invalid=true]')?.focus();return}err.hidden=true;f.hidden=true;ok.hidden=false;ok.focus()})});
// unit detail open state from flags
const firstUnit=document.getElementById('unit-1');
if(firstUnit&&(has('unit')||has('bookerror')||has('bookok'))){firstUnit.classList.add('on');
  const f=firstUnit.querySelector('.js-book'),box=firstUnit.querySelector('.book');
  if(has('bookerror')){f.querySelector('[id^=ci-]').value='2027-01-15';f.querySelector('[id^=co-]').value='2027-01-12';f.querySelector('[type=tel]').value='0100 12';check(f);box.querySelector('.js-err').hidden=false;firstUnit.querySelector('.udetail__box').scrollTop=9999}
  if(has('bookok')){f.hidden=true;box.querySelector('.js-ok').hidden=false;firstUnit.querySelector('.udetail__box').scrollTop=9999}}
// apartments filter
const grid=document.getElementById('units-grid'),empty=document.getElementById('units-empty'),count=document.querySelector('.js-count span');
function area(k){if(!grid)return;let n=0;grid.querySelectorAll('[data-area]').forEach(c=>{const s=k==='all'||c.dataset.area===k;c.hidden=!s;n+=s});grid.hidden=!n;empty.hidden=!!n;document.querySelectorAll('.filters .chip').forEach(c=>c.setAttribute('aria-pressed',c.dataset.area===k));
  if(count){count.dataset.ar=n===0?'مفيش شقق':n===1?'شقة واحدة':n===2?'شقتين':`${n} شقق`;count.dataset.en=`${n} apartment${n===1?'':'s'}`;count.innerHTML=isEn()?count.dataset.en:count.dataset.ar}}
document.querySelectorAll('.filters .chip').forEach(c=>c.addEventListener('click',()=>area(c.dataset.area)));
document.getElementById('units-all')?.addEventListener('click',()=>area('all'));
if(has('zayed'))area('zayed');
}
// ===== batch 3 =====
{
const flags=(location.hash||'').slice(1).split('-').filter(Boolean),has=f=>flags.includes(f);
// generic chip filters
document.querySelectorAll('.js-filter').forEach(fl=>{const g=document.getElementById(fl.dataset.grid),em=document.getElementById(fl.dataset.empty);
  const run=k=>{let n=0;g.querySelectorAll('[data-k]').forEach(c=>{const s=k==='all'||c.dataset.k.split(' ').includes(k);c.hidden=!s;n+=s});g.hidden=!n;em.hidden=!!n;fl.querySelectorAll('[data-f]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===k))};
  fl.querySelectorAll('[data-f]').forEach(b=>b.addEventListener('click',()=>run(b.dataset.f)));
  em&&em.querySelector('.js-clear')?.addEventListener('click',()=>run('all'));
  const pre=flags.find(f=>f.startsWith('f_'));if(pre)run(pre.slice(2));});
// pages without a contact section: "Book a meeting" opens the meeting modal
const mt=document.getElementById('meeting');
if(mt&&!document.getElementById('contact')){document.querySelectorAll('a[href="#contact"]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();document.getElementById('drawer')?.classList.remove('on');document.body.style.overflow='';mt.classList.add('on');mt.querySelector('input')?.focus()}))}
if(mt&&has('meetingerror')){mt.classList.add('on');const f=mt.querySelector('.js-book');f.querySelector('[type=tel]').value='0100 12';f.requestSubmit()}
if(mt&&has('meetingok')){mt.classList.add('on');mt.querySelector('.js-book').hidden=true;mt.querySelector('.js-ok').hidden=false}
// loading state for the work wall
const wg=document.getElementById('wgrid'),sk=document.getElementById('work-skel');
if(wg&&sk&&has('workloading')){wg.hidden=true;sk.hidden=false}
// open first FAQ when asked
if(has('faq'))document.querySelector('.faq')?.setAttribute('open','');
}
// ===== batch 4 =====
{
const flags=(location.hash||'').slice(1).split('-').filter(Boolean),has=f=>flags.includes(f);
const po=document.getElementById('proj');
function openProj(i){const tp=document.getElementById('proj-'+i);if(!po||!tp)return;const b=po.querySelector('.proj__body');b.innerHTML='';b.appendChild(tp.content.cloneNode(true));
  if(document.documentElement.lang==='en')b.querySelectorAll('[data-en]').forEach(el=>{el.dataset.ar=el.innerHTML;el.innerHTML=el.dataset.en});
  po.classList.add('on');po.querySelector('.v-close').focus()}
document.querySelectorAll('[data-proj]').forEach(c=>c.addEventListener('click',()=>openProj(c.dataset.proj)));
po&&po.querySelector('[data-open=meeting]')?.addEventListener('click',()=>po.classList.remove('on'));
if(has('proj'))openProj('0');
}
// ===== batch 5 =====
{
const flags=(location.hash||'').slice(1).split('-').filter(Boolean),has=f=>flags.includes(f);
const isEn=()=>document.documentElement.lang==='en';
// article search (works with the chip filter)
const q=document.getElementById('q'),ag=document.getElementById('agrid'),ae=document.getElementById('aempty');
function search(v){if(!ag)return;v=v.trim().toLowerCase();const fl=document.querySelector('.js-filter[data-grid=agrid]');if(v)fl?.querySelector('[data-f=all]')?.click();let n=0;ag.querySelectorAll('[data-title]').forEach(c=>{const s=!v||c.dataset.title.toLowerCase().includes(v);c.hidden=!s;n+=s});ag.hidden=!n;ae.hidden=!!n}
q&&q.addEventListener('input',()=>search(q.value));
ae&&ae.querySelector('.js-clear')?.addEventListener('click',()=>{if(q){q.value='';search('')}});
if(q&&has('search')){q.value='ERP';search('ERP')}
if(q&&has('noresults')){q.value='TikTok Shop';search('TikTok Shop')}
// show more: loading, then more cards
const more=document.getElementById('more');
function loadMore(done){if(!more||!ag)return;more.setAttribute('aria-busy','true');more.disabled=true;const h=document.getElementById('more-hint');h.textContent=isEn()?'Loading…':'بيحمّل…';
  setTimeout(()=>{if(done!==false){[...ag.querySelectorAll('.acard')].slice(0,3).forEach(c=>{const x=c.cloneNode(true);x.classList.add('in');ag.appendChild(x)});h.textContent=isEn()?'3 more articles added.':'اتضاف 3 مقالات.';more.disabled=false;more.removeAttribute('aria-busy')}},done===false?0:900)}
more&&more.addEventListener('click',()=>loadMore());
if(has('loadingmore'))loadMore(false);
// reading progress + toc
const pr=document.querySelector('.progress span');
if(pr){const upd=()=>{const a=document.querySelector('article');const r=a.getBoundingClientRect();const p=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)));pr.style.width=(p*100)+'%'};addEventListener('scroll',upd,{passive:true});upd()}
const tl=document.querySelectorAll('.toc a');
if(tl.length){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)tl.forEach(a=>a.setAttribute('aria-current',a.getAttribute('href')==='#'+e.target.id))}),{rootMargin:'-30% 0px -60% 0px'});document.querySelectorAll('.asec[id]').forEach(s=>io.observe(s))}
document.querySelectorAll('.js-share').forEach(b=>b.addEventListener('click',()=>{navigator.clipboard?.writeText(location.href.split('#')[0]).catch(()=>{});const sp=b.querySelector('[data-en]');if(sp){sp.dataset.ar='اتنسخ';sp.dataset.en='Copied';sp.textContent=isEn()?'Copied':'اتنسخ'}}));
// legal switch
const lg=document.querySelectorAll('.js-legal [data-l]');
function legal(k){document.getElementById(k==='terms'?'t1':'p1')?.scrollIntoView({block:'start'})}
lg.forEach(b=>b.addEventListener('click',()=>legal(b.dataset.l)));
if(lg.length&&has('terms'))legal('terms');
}
// ===== Phase 5: overlay focus handling =====
{
let back=null;
document.addEventListener('click',e=>{const t=e.target.closest('[data-open],[data-proj],a[href="#contact"]');if(t)back=t},true);
new MutationObserver(ms=>ms.forEach(m=>{const o=m.target;if(!o.classList||!o.classList.contains('ov'))return;
  if(o.classList.contains('on')){document.body.style.overflow='hidden'}
  else if(m.oldValue&&/\bon\b/.test(m.oldValue)){if(!document.querySelector('.ov.on'))document.body.style.overflow='';back&&back.focus&&back.focus()}
})).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true});
document.addEventListener('keydown',e=>{if(e.key!=='Tab')return;const o=[...document.querySelectorAll('.ov.on')].pop();if(!o)return;
  const f=[...o.querySelectorAll('a[href],button:not([disabled]),input:not([type=hidden]),select,textarea,video[controls],summary,[tabindex]:not([tabindex="-1"])')].filter(x=>x.offsetParent!==null||x.tagName==='VIDEO');
  if(!f.length)return;const first=f[0],last=f[f.length-1];
  if(!o.contains(document.activeElement)){e.preventDefault();first.focus();return}
  if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}});
}
// ===== Floors: elevator panel and door ride =====
{
const flags=(location.hash||'').slice(1).split('-').filter(Boolean),has=f=>flags.includes(f);
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const doors=document.querySelector('.liftdoors');
const inFrame=window.self!==window.top;
// floor number on the doors: where you are when they close, where you arrive when they open
const FN={'lobby.html':'G','legal.html':'G','404.html':'G','marketing.html':'01','tech.html':'02','hospitality.html':'03'};
const lcd=document.createElement('b');lcd.className='liftdoors__lcd';doors&&doors.append(lcd);
const here=document.querySelector('.v-nav .floorlcd b,.cab__lcd b')?.textContent||'G';
const show=n=>{lcd.textContent=n};
document.querySelectorAll('.lift__btn,.door,.coc,.cpath,.fbtn,.lfloor').forEach(a=>a.addEventListener('click',e=>{
  if(a.classList.contains('is-here')){e.preventDefault();document.getElementById('elevator')?.classList.remove('on');return}
  if(reduce||!doors)return;
  e.preventDefault();const to=FN[(a.getAttribute('href')||'').split(/[?#]/)[0]]||'';show(here+(to?' ▸ '+to:''));doors.classList.add('on');void doors.offsetWidth;doors.classList.add('closing');
  try{sessionStorage.setItem('vv-arrive','1')}catch(_){}
  setTimeout(()=>{location.href=a.getAttribute('href')},340);
}));
// arrival: doors open on the new floor
let arrive=false;try{arrive=sessionStorage.getItem('vv-arrive')==='1';sessionStorage.removeItem('vv-arrive')}catch(_){}
if(doors&&!reduce&&(arrive||has('arrive'))){show(here);doors.classList.add('on','shut');requestAnimationFrame(()=>requestAnimationFrame(()=>{doors.classList.remove('shut');doors.classList.add('opening');setTimeout(()=>doors.classList.remove('on','opening'),520)}))}
if(has('lift'))document.getElementById('elevator')?.classList.add('on');
}
document.querySelectorAll('[data-open=elevator]').forEach(b=>b.addEventListener('click',()=>{const d=document.getElementById('drawer');if(d&&d.classList.contains('on')){d.classList.remove('on');document.querySelector('.burger')?.setAttribute('aria-expanded','false')}}));

// ===== hanging logo: swings, grab it and throw it =====
{
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.pend').forEach(p=>{
  const arm=p.querySelector('.pend__arm'),tag=p.querySelector('.pend__tag');
  let a=0,w=0,drag=false,run=false,seen=true,t0=0,samples=[];
  const set=()=>{arm.style.transform=`rotate(${a}rad)`};
  const L=()=>Math.max(60,arm.offsetHeight);
  const loop=t=>{const dt=Math.min(.032,(t-(t0||t))/1000);t0=t;
    if(!drag){w+=(-(2600/L())*Math.sin(a)-.42*w)*dt;a+=w*dt;
      if(Math.abs(a)>Math.PI)a-=Math.sign(a)*2*Math.PI;
      if(Math.abs(w)<.004&&Math.abs(a)<.004){a=0;w=0;set();run=false;t0=0;return}}
    set();if(seen||drag)requestAnimationFrame(loop);else{run=false;t0=0}};
  const go=()=>{if(!run&&!reduce){run=true;requestAnimationFrame(loop)}};
  new IntersectionObserver(es=>{seen=es[0].isIntersecting;if(seen&&(Math.abs(a)>.004||Math.abs(w)>.004))go()}).observe(p);
  document.addEventListener('vv:built',()=>{if(reduce)return;setTimeout(()=>{w=2.4;go()},1100)});
  const angle=e=>{const r=p.getBoundingClientRect();return Math.atan2(-(e.clientX-r.left),e.clientY-r.top)};
  tag.addEventListener('pointerdown',e=>{e.preventDefault();drag=true;p.classList.add('drag');tag.setPointerCapture(e.pointerId);samples=[[performance.now(),a]];go()});
  tag.addEventListener('pointermove',e=>{if(!drag)return;let n=angle(e);while(n-a>Math.PI)n-=2*Math.PI;while(n-a<-Math.PI)n+=2*Math.PI;a=n;samples.push([performance.now(),a]);if(samples.length>6)samples.shift();if(reduce)set()});
  const up=()=>{if(!drag)return;drag=false;p.classList.remove('drag');const s0=samples[0],s1=samples[samples.length-1],dt=(s1[0]-s0[0])/1000;
    w=dt>0?Math.max(-28,Math.min(28,(s1[1]-s0[1])/dt)):0;if(reduce){a=0;w=0;set()}else go()};
  tag.addEventListener('pointerup',up);tag.addEventListener('pointercancel',up);
});
}

// ===== page changes: circle from the tap (view transitions), quick swipe where not supported =====
{
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const vt=('PageRevealEvent' in window)&&CSS.supports('view-transition-name: a');
const local=a=>{if(!a||a.target==='_blank'||a.hasAttribute('download'))return false;const h=a.getAttribute('href')||'';if(!h||h.startsWith('#')||/^(mailto|tel|javascript):/i.test(h))return false;try{const u=new URL(a.href,location.href);return u.origin===location.origin&&!(u.pathname===location.pathname&&u.hash)}catch(_){return false}};
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!local(a))return;
  try{sessionStorage.setItem('vv-xy',Math.round(e.clientX/innerWidth*100)+','+Math.round(e.clientY/innerHeight*100))}catch(_){}
  if(vt||reduce||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button!==0)return;
  e.preventDefault();const sw=document.createElement('div');sw.className='swipe';document.body.append(sw);void sw.offsetWidth;sw.classList.add('in');
  try{sessionStorage.setItem('vv-swipe','1')}catch(_){}
  setTimeout(()=>{location.href=a.href},460)});
addEventListener('pageswap',e=>{try{if(sessionStorage.getItem('vv-arrive')==='1')e.viewTransition?.skipTransition()}catch(_){}});
let sw0=false;try{sw0=sessionStorage.getItem('vv-swipe')==='1';sessionStorage.removeItem('vv-swipe')}catch(_){}
if(sw0&&!reduce){const sw=document.createElement('div');sw.className='swipe cover';document.body.append(sw);requestAnimationFrame(()=>requestAnimationFrame(()=>{sw.classList.add('out');setTimeout(()=>sw.remove(),500)}))}
addEventListener('pageshow',e=>{if(e.persisted)document.querySelectorAll('.swipe').forEach(x=>x.remove())});
}

// ===== Dec 20: rails, step rows, showcase tabs, drifting bands, and the TV screen =====
{
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const root=document.documentElement,rtl=()=>root.dir==='rtl';
const flags=(location.hash||'').slice(1).split('-').filter(Boolean),has=f=>flags.includes(f);
const navH=()=>document.querySelector('.v-nav')?.offsetHeight||0;
let VH=innerHeight,VW=innerWidth;root.style.setProperty('--vvh',VH+'px');
const main=document.getElementById('main');
const SCREEN=!!(main&&main.hasAttribute('data-screens')&&!reduce);

// --- rails: swipe, drag with the mouse, or the arrows
const rails=[...document.querySelectorAll('[data-rail]')].map(r=>{
  const tr=r.querySelector('.rail__track'),bar=r.querySelector('.rail__bar i'),[prev,next]=r.querySelectorAll('.rail__btn');
  const upd=()=>{const max=tr.scrollWidth-tr.clientWidth,pos=Math.abs(tr.scrollLeft),w=Math.min(1,tr.clientWidth/Math.max(1,tr.scrollWidth));
    bar.style.setProperty('--w',(w*100)+'%');bar.style.setProperty('--x',(max>0?pos/max*(1-w)/w*100:0)+'%');prev.disabled=pos<4;next.disabled=pos>max-4};
  tr.addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});
  [prev,next].forEach(b=>b.addEventListener('click',()=>{const d=+b.dataset.dir*(rtl()?-1:1);tr.scrollBy({left:d*tr.clientWidth*.8,behavior:reduce?'auto':'smooth'})}));
  let x0=null,s0=0,moved=false;
  tr.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button!==0)return;x0=e.clientX;s0=tr.scrollLeft;moved=false});
  addEventListener('pointermove',e=>{if(x0===null)return;const dx=e.clientX-x0;if(!moved&&Math.abs(dx)>6){moved=true;r.classList.add('dragging')}if(moved)tr.scrollLeft=s0-dx});
  addEventListener('pointerup',()=>{if(x0===null)return;x0=null;if(moved)setTimeout(()=>r.classList.remove('dragging'),0)});
  tr.addEventListener('click',e=>{if(moved){e.preventDefault();e.stopPropagation();moved=false}},true);
  new MutationObserver(()=>{tr.scrollLeft=0;setTimeout(upd,40)}).observe(tr,{subtree:true,attributes:true,attributeFilter:['hidden']});
  return {upd}});

// --- step rows: pinned and moved by scrolling on normal pages; inside the TV screen they are stepped like rails
const pins=[...document.querySelectorAll('[data-hpin]')].map(sec=>({sec,st:sec.querySelector('.hpin__sticky'),view:sec.querySelector('.hpin__view'),tr:sec.querySelector('.hpin__track'),bar:sec.querySelector('.hpin__bar i'),dist:0,top:0}));
pins.forEach(p=>p.view.addEventListener('scroll',()=>{if(!p.sec.classList.contains('static'))return;const max=p.view.scrollWidth-p.view.clientWidth;p.bar&&p.bar.style.setProperty('--p',max>0?Math.abs(p.view.scrollLeft)/max:0)},{passive:true}));
const layPins=()=>pins.forEach(p=>{p.sec.classList.remove('static');p.tr.style.transform='';p.sec.style.height='';
  p.dist=Math.max(0,p.tr.scrollWidth-p.view.clientWidth);p.top=navH();
  if(SCREEN||reduce||p.dist<20){p.sec.classList.add('static');return}
  p.sec.style.height=(p.st.offsetHeight+p.dist)+'px'});
const bands=[...document.querySelectorAll('.band img')];
const tick=()=>{pins.forEach(p=>{if(p.sec.classList.contains('static'))return;const k=Math.min(1,Math.max(0,(p.top-p.sec.getBoundingClientRect().top)/p.dist));
    p.tr.style.transform=`translate3d(${(rtl()?1:-1)*k*p.dist}px,0,0)`;p.bar&&p.bar.style.setProperty('--p',k)});
  if(!reduce&&!SCREEN)bands.forEach(im=>{const r=im.parentElement.getBoundingClientRect();if(r.bottom<0||r.top>VH)return;
    const k=(r.top+r.height/2-VH/2)/VH;im.style.setProperty('--py',Math.max(-34,Math.min(34,k*-60))+'px')})};
let busy=false;addEventListener('scroll',()=>{if(!busy){busy=true;requestAnimationFrame(()=>{busy=false;tick()})}},{passive:true});
const layout=()=>{root.style.setProperty('--navh',navH()+'px');layPins();rails.forEach(r=>r.upd());tick()};
let lt=0;const later=()=>{clearTimeout(lt);lt=setTimeout(layout,60)};
addEventListener('resize',()=>{if(innerWidth!==VW||Math.abs(innerHeight-VH)>150){VW=innerWidth;VH=innerHeight;root.style.setProperty('--vvh',VH+'px');later()}});
addEventListener('load',later);document.fonts&&document.fonts.ready.then(later);
document.querySelectorAll('.js-lang,.js-aud button').forEach(b=>b.addEventListener('click',later));

// --- showcase tabs (Tech): same height for every tab; moves on by itself on normal pages
const shows=[...document.querySelectorAll('[data-show]')].map(sh=>{
  const tabs=[...sh.querySelectorAll('.show__tab')],pans=[...sh.querySelectorAll('.show__panel')];
  let inView=false;const run=()=>{sh.classList.remove('play');void sh.offsetWidth;if(inView&&!reduce&&!SCREEN)sh.classList.add('play')};
  const cur=()=>tabs.findIndex(t=>t.getAttribute('aria-selected')==='true');
  const pick=(i,focus)=>{tabs.forEach((t,j)=>{const on=j===i;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;pans[j].hidden=!on});
    if(focus)tabs[i].focus();run();const L=tabs[i].parentElement;if(L.scrollWidth>L.clientWidth)L.scrollLeft=tabs[i].offsetLeft-L.clientWidth/2+tabs[i].offsetWidth/2};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>pick(i));
    t.addEventListener('animationend',()=>pick((i+1)%tabs.length));
    t.addEventListener('keydown',e=>{const k=e.key;let n=null;if(k==='ArrowDown'||k===(rtl()?'ArrowLeft':'ArrowRight'))n=(i+1)%tabs.length;if(k==='ArrowUp'||k===(rtl()?'ArrowRight':'ArrowLeft'))n=(i-1+tabs.length)%tabs.length;if(n!==null){e.preventDefault();e.stopPropagation();pick(n,true)}})});
  new IntersectionObserver(es=>{inView=es[0].isIntersecting;run()},{threshold:.4}).observe(sh);
  return {sh,step:d=>{const i=cur(),n=i+d;if(n<0||n>=tabs.length)return false;pick(n);return true}}});

// --- the TV screen: the page stays still, each section enters the frame in place of the last
if(SCREEN){
  root.classList.add('screen-on');
  const contact=document.querySelector('body>section#contact'),foot=document.querySelector('body>footer.v-footer');
  contact&&main.append(contact);foot&&main.append(foot);
  const items=[...main.children].filter(x=>x.tagName==='SECTION'||x.tagName==='FOOTER');
  const slides=items.map(it=>{const sl=document.createElement('div');sl.className='slide';it.before(sl);sl.append(it);
    if(it.classList.contains('band'))sl.classList.add('slide--band');if(it.tagName==='FOOTER')sl.classList.add('slide--foot');return sl});
  const horiz=sl=>!!sl.querySelector('[data-rail],[data-hpin]');
  const name=sl=>{const h=sl.querySelector('h1,h2,.band__txt p');return (h?h.textContent:'').trim().slice(0,60)||'VIVIT'};
  // channel dots and counter
  const dots=document.createElement('nav');dots.className='screen__dots';dots.setAttribute('aria-label',rtl()?'السكاشن':'Sections');
  slides.forEach((sl,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',name(sl));b.addEventListener('click',()=>go(i));dots.append(b)});
  const count=document.createElement('span');count.className='screen__count';count.setAttribute('aria-hidden','true');
  document.body.append(dots,count);
  let cur=0,anim=false,lock=0;
  const pad=n=>String(n).padStart(2,'0');
  const mark=()=>{slides.forEach((sl,i)=>{const on=i===cur;sl.classList.toggle('on',on);sl.inert=!on;if(on)sl.removeAttribute('aria-hidden');else sl.setAttribute('aria-hidden','true')});
    [...dots.children].forEach((b,i)=>{b.classList.toggle('on',i===cur);b.toggleAttribute('aria-current',i===cur)});count.textContent=pad(cur+1)+' / '+pad(slides.length);
    root.classList.toggle('screen-last',cur===slides.length-1)};
  const D=1100,E='cubic-bezier(.7,0,.2,1)',PIV='50% -55%';
  function go(j){if(anim||j===cur||j<0||j>=slides.length)return;anim=true;
    const a=slides[cur],b=slides[j],fwd=j>cur,hz=horiz(fwd?b:a),ax=hz?'X':'Y';
    let sg=fwd?1:-1;if(rtl())sg=-sg;
    b.scrollTop=0;b.querySelectorAll('.rv').forEach(x=>x.classList.remove('in'));b.classList.add('in');a.classList.add('out');setTimeout(()=>b.querySelectorAll('.rv').forEach((x,n)=>setTimeout(()=>x.classList.add('in'),n*70)),D*.45);
    // a pendulum: the new section swings in from a pivot above the screen and settles; the old one swings away into the depth
    a.style.transformOrigin=b.style.transformOrigin=PIV;
    const ao=a.animate([{transform:'none',opacity:1,filter:'brightness(1)'},{transform:`rotate(${-sg*20}deg) rotateY(${sg*14}deg) translateZ(-220px)`,opacity:0,filter:'brightness(.7)'}],{duration:D*.55,easing:'cubic-bezier(.55,0,.75,.4)',fill:'forwards'});
    b.animate([
      {transform:`rotate(${sg*24}deg) rotateY(${-sg*16}deg) translateZ(-140px)`,opacity:.35,offset:0,easing:'cubic-bezier(.25,.1,.25,1)'},
      {transform:`rotate(${-sg*4.5}deg) rotateY(${sg*3}deg)`,opacity:1,offset:.5,easing:'ease-in-out'},
      {transform:`rotate(${sg*1.8}deg) rotateY(${-sg}deg)`,opacity:1,offset:.72,easing:'ease-in-out'},
      {transform:`rotate(${-sg*.6}deg)`,opacity:1,offset:.88,easing:'ease-in-out'},
      {transform:'none',opacity:1,offset:1}],{duration:D}).finished.then(()=>{
      ao.cancel();a.style.transformOrigin=b.style.transformOrigin='';
      a.classList.remove('out');b.classList.remove('in');cur=j;mark();anim=false;lock=Date.now()+180});
    dots.children[j]&&[...dots.children].forEach((d,i)=>d.classList.toggle('on',i===j));count.textContent=pad(j+1)+' / '+pad(slides.length)}
  const hStep=(sl,d)=>{const el=sl.querySelector('.rail__track,.hpin__view');if(!el||!el.offsetParent)return false;
    const max=el.scrollWidth-el.clientWidth,pos=Math.abs(el.scrollLeft);if(max<8)return false;
    if(d>0&&pos>=max-6)return false;if(d<0&&pos<=6)return false;
    el.scrollBy({left:d*(rtl()?-1:1)*el.clientWidth*.85,behavior:'smooth'});lock=Date.now()+520;return true};
  const sStep=(sl,d)=>{const sh=shows.find(o=>sl.contains(o.sh));if(!sh)return false;const ok=sh.step(d);if(ok)lock=Date.now()+560;return ok};
  const step=d=>{if(anim||Date.now()<lock)return;const sl=slides[cur];if(hStep(sl,d)||sStep(sl,d))return;
    go(cur+d)};
  const overlay=()=>!!document.querySelector('.ov.on,.drawer.on')||root.classList.contains('intro-on');
  const canScroll=(sl,d)=>d>0?sl.scrollTop+sl.clientHeight<sl.scrollHeight-2:sl.scrollTop>2;
  // wheel: one step per gesture, so a trackpad's long glide doesn't skip sections
  let lastW=0,lastA=0;
  main.addEventListener('wheel',e=>{if(overlay())return;const sl=slides[cur];
    if(Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
    const d=e.deltaY>0?1:-1;if(e.target.closest('.slide')===sl&&canScroll(sl,d))return;
    e.preventDefault();const now=Date.now(),a=Math.abs(e.deltaY),fresh=now-lastW>160||a>lastA*1.6;lastW=now;lastA=a;
    if(a<4||!fresh)return;step(d)},{passive:false});
  // touch: swipe up or down
  let t0=null;
  main.addEventListener('touchstart',e=>{if(overlay()||e.touches.length!==1)return;const sl=slides[cur];t0={x:e.touches[0].clientX,y:e.touches[0].clientY,up:canScroll(sl,-1),down:canScroll(sl,1)}},{passive:true});
  main.addEventListener('touchmove',e=>{if(!t0)return;const dy=t0.y-e.touches[0].clientY,dx=t0.x-e.touches[0].clientX;if(Math.abs(dy)>Math.abs(dx)&&((dy>0&&!t0.down)||(dy<0&&!t0.up))&&e.cancelable)e.preventDefault()},{passive:false});
  main.addEventListener('touchend',e=>{if(!t0)return;const t=e.changedTouches[0],dy=t0.y-t.clientY,dx=t0.x-t.clientX;const s=t0;t0=null;
    if(Math.abs(dy)<45||Math.abs(dy)<Math.abs(dx)*1.2)return;const d=dy>0?1:-1;if((d>0&&s.down)||(d<0&&s.up))return;step(d)},{passive:true});
  // keys
  document.addEventListener('keydown',e=>{if(overlay()||e.defaultPrevented)return;const tg=e.target;if(tg.closest&&tg.closest('input,textarea,select,[contenteditable],[role=tablist]'))return;
    const k=e.key,sl=slides[cur];let d=0;
    if(k==='ArrowDown'||k==='PageDown'||(k===' '&&!tg.closest('button,a')))d=1;else if(k==='ArrowUp'||k==='PageUp')d=-1;
    else if(k==='Home'){e.preventDefault();go(0);return}else if(k==='End'){e.preventDefault();go(slides.length-1);return}
    else if(k==='ArrowRight'||k==='ArrowLeft'){const hd=(k==='ArrowRight')!==rtl()?1:-1;if(hStep(sl,hd))e.preventDefault();return}
    if(!d)return;if(canScroll(sl,d)&&(k==='ArrowDown'||k==='ArrowUp'))return;e.preventDefault();step(d)});
  // in-page links (#contact, #work ...) open their section
  const slideOf=id=>{const el=id&&document.getElementById(id);return el?slides.findIndex(sl=>sl.contains(el)):-1};
  document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;const id=a.getAttribute('href').slice(1);const i=slideOf(id);if(i<0)return;e.preventDefault();
    document.getElementById('drawer')?.classList.remove('on');document.body.style.overflow='';go(i);
    const el=document.getElementById(id);if(el&&slides[i]!==el.parentElement)setTimeout(()=>el.scrollIntoView({block:'start'}),D+20)},true);
  // focus moving into another section (Tab) brings it on screen
  main.addEventListener('focusin',e=>{const i=slides.findIndex(sl=>sl.contains(e.target));if(i>=0&&i!==cur&&!anim)go(i)});
  // start: the section a link or a review state points to
  const startId=(location.hash.length>1&&document.getElementById(location.hash.slice(1)))?location.hash.slice(1):(has('formerror')||has('formok'))?'contact':(has('workloading')||has('workempty')||flags.some(f=>f.startsWith('f_')))?'work':has('owner')?'who':'';
  const si=slideOf(startId);if(si>0)cur=si;
  mark();document.addEventListener('vv:built',()=>{lock=Date.now()+700});
}
layout();
}

// ===== Dec 21: 3D tilt that follows the pointer on images and cards (mouse only) =====
{
if(matchMedia('(hover:hover) and (pointer:fine)').matches&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  document.querySelectorAll('.mhcard__img,.svrow__img,.wd-art__card,.unit__img,.mh-art img,.lfloor,.wdsite__art,.mh-about__img img,.v-case .reel').forEach(el=>{
    el.classList.add('tilt');
    el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
      el.style.setProperty('--rx',(-y*8).toFixed(2)+'deg');el.style.setProperty('--ry',(x*10).toFixed(2)+'deg')});
    el.addEventListener('pointerleave',()=>{el.style.setProperty('--rx','0deg');el.style.setProperty('--ry','0deg')})})}
}

// ===== Dec 21: a pendulum hung from the top centre swings across the screen; fully right shows page 1, fully left shows page 2; it rests 2 seconds at each end =====
{
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('[data-pnd]').forEach(sec=>{
  if(reduce)return;
  sec.classList.add('is-live');
  const p1=sec.querySelector('.pnd__pg--1'),p2=sec.querySelector('.pnd__pg--2'),arm=sec.querySelector('.pnd__arm'),
    cnt=sec.querySelector('.pnd__count b'),slide=sec.closest('.slide');
  const SWING=1600,HOLD=2000,CYCLE=2*(SWING+HOLD),PY=14;
  let t=0,last=0,hold=0,cur=0;
  const size=()=>sec.style.setProperty('--pnd-h',(slide?slide.clientHeight:innerHeight-(document.querySelector('.v-nav')?.offsetHeight||0))+'px');
  size();addEventListener('resize',size);
  const on=()=>!document.hidden&&(!slide||slide.classList.contains('on')||slide.classList.contains('in'));
  // where the swing is: +1 fully right, -1 fully left; it settles with a small wobble at each end
  const pos=ms=>{const c=ms%CYCLE;
    const rest=(x,to)=>to*(1-.045*Math.exp(-x/240)*(1-Math.cos(x/75)));
    if(c<HOLD)return rest(c+SWING*0,1)*(c<1?1:1);
    if(c<HOLD+SWING)return Math.cos(Math.PI*(c-HOLD)/SWING);
    if(c<2*HOLD+SWING)return rest(c-HOLD-SWING,-1);
    return -Math.cos(Math.PI*(c-2*HOLD-SWING)/SWING)};
  const page=i=>{if(i===cur)return;cur=i;if(cnt)cnt.textContent='0'+i};
  const set=(el,z,clip,op)=>{el.style.zIndex=z;el.style.clipPath=clip;el.style.opacity=op;el.style.pointerEvents=op<.5?'none':'';el.inert=op<.5};
  const draw=()=>{
    const W=sec.clientWidth,H=sec.clientHeight,L=arm.offsetHeight||H-90,e=pos(t);
    const A=Math.min(Math.atan((W/2)/L),1.1),th=A*e;
    arm.style.transform=`rotate(${(-th).toFixed(4)}rad)`;
    const k=Math.tan(th),xt=(W/2-k*PY).toFixed(1),xb=(W/2+k*(H-PY)).toFixed(1);
    const left=`polygon(-2px -2px,${xt}px -2px,${xb}px ${H+2}px,-2px ${H+2}px)`,right=`polygon(${xt}px -2px,${W+2}px -2px,${W+2}px ${H+2}px,${xb}px ${H+2}px)`;
    if(e>=0){set(p1,1,'none',1);set(p2,2,right,Math.min(1,Math.max(0,(.9-e)/.25)))}
    else{set(p2,1,'none',1);set(p1,2,left,Math.min(1,Math.max(0,(.9+e)/.25)))}
    page(e>=0?1:2)};
  const loop=now=>{requestAnimationFrame(loop);const dt=last?Math.min(64,now-last):0;last=now;
    if(Date.now()<hold||!on())return;t+=dt;draw()};
  draw();requestAnimationFrame(loop);
  // it stops while you point at, press or tab to anything on the page
  const stay=ms=>{hold=Math.max(hold,Date.now()+ms)};
  sec.querySelectorAll('.pnd__pg a,.pnd__pg button,.pnd__list li,.pnd__h,.pnd__fig').forEach(el=>{
    el.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')hold=Infinity});
    el.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')hold=Date.now()+400})});
  sec.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')stay(4000)},{passive:true});
  sec.addEventListener('focusin',()=>{hold=Infinity});
  sec.addEventListener('focusout',()=>{hold=Date.now()+400});
  document.querySelectorAll('.js-lang').forEach(b=>b.addEventListener('click',()=>setTimeout(draw,30)));
});
}
