// Dec 22: page changes and scrolling carry no effects (the user asked for plain moves); the lobby intro and the pendulum stay
const NOFX=true;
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
// Dec 24: WhatsApp is always one tap away. A round WhatsApp button (the real WhatsApp mark, Simple Icons CC0) sits in the corner of every page;
// on phones, floor pages also get a bar with WhatsApp and the meeting form once you scroll (hidden while the form is on screen), and the round button steps aside for it.
{const WA='<svg class="wa-ic" aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>';
 const wa=document.querySelector('a[href^="https://wa.me/"]'),href=wa?wa.getAttribute('href'):'https://wa.me/201102036975',ct=document.getElementById('contact');
 const fab=document.createElement('a');fab.className='wafab';fab.href=href;fab.target='_blank';fab.rel='noopener';fab.setAttribute('aria-label','كلّمنا على واتساب');fab.setAttribute('data-en-aria-label','Chat with us on WhatsApp');fab.innerHTML=WA;document.body.append(fab);
 if(wa&&ct&&!document.body.classList.contains('is-landing')){
  const bar=document.createElement('div');bar.className='mbar';bar.setAttribute('role','region');bar.setAttribute('aria-label','تواصل سريع');bar.setAttribute('data-en-aria-label','Quick contact');
  bar.innerHTML=`<a class="mbar__wa" href="${href}" target="_blank" rel="noopener">${WA}<span data-en="WhatsApp">واتساب</span></a><a class="mbar__go" href="#contact"><span data-en="Book a meeting">احجز meeting</span></a>`;
  document.body.append(bar);
  let past=false,formIn=false;const upd=()=>{const on=past&&!formIn;bar.classList.toggle('on',on);document.documentElement.classList.toggle('mbar-on',on)};
  addEventListener('scroll',()=>{const p=scrollY>innerHeight*.6;if(p!==past){past=p;upd()}},{passive:true});
  new IntersectionObserver(es=>{formIn=es[0].isIntersecting;upd()},{threshold:.15}).observe(ct);
 }}
// Dec 24 (4): the contact section is an elevator call panel. WhatsApp rows carry the real WhatsApp mark, and the form opens with the floor it is sent from
{const ct=document.getElementById('contact');
 if(ct){const WA2=document.querySelector('.wafab svg');
  ct.querySelectorAll('.contact__aside .v-list li').forEach(li=>{const a=li.querySelector('a[href^="https://wa.me/"]'),ic=li.querySelector(':scope>svg');if(a&&ic&&WA2){const n=WA2.cloneNode(true);n.setAttribute('class','v-ic wa-ic');ic.replaceWith(n)}});
  const f=ct.querySelector('form#form'),fl=(document.querySelector('.v-nav .floorlcd b')||document.querySelector('.cab__lcd b'));
  if(f&&fl){const h=document.createElement('div');h.className='form__bar';h.setAttribute('aria-hidden','true');h.innerHTML=`<b class="form__lcd" dir="ltr">${fl.textContent.trim()}</b><span data-en="Your request goes to this floor">طلبك هيوصل للدور ده</span>`;f.prepend(h)}}}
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
  const restart=()=>{g.classList.remove('play');void g.offsetWidth;if(!NOFX&&!matchMedia('(prefers-reduced-motion: reduce)').matches)g.classList.add('play')};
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
  if(NOFX||reduce||!doors)return;
  e.preventDefault();const to=FN[(a.getAttribute('href')||'').split(/[?#]/)[0]]||'';show(here+(to?' ▸ '+to:''));doors.classList.add('on');void doors.offsetWidth;doors.classList.add('closing');
  try{sessionStorage.setItem('vv-arrive','1')}catch(_){}
  setTimeout(()=>{location.href=a.getAttribute('href')},340);
}));
// arrival: doors open on the new floor
let arrive=false;try{arrive=sessionStorage.getItem('vv-arrive')==='1';sessionStorage.removeItem('vv-arrive')}catch(_){}
if(doors&&!NOFX&&!reduce&&(arrive||has('arrive'))){show(here);doors.classList.add('on','shut');requestAnimationFrame(()=>requestAnimationFrame(()=>{doors.classList.remove('shut');doors.classList.add('opening');setTimeout(()=>doors.classList.remove('on','opening'),520)}))}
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
  if(NOFX||vt||reduce||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button!==0)return;
  e.preventDefault();const sw=document.createElement('div');sw.className='swipe';document.body.append(sw);void sw.offsetWidth;sw.classList.add('in');
  try{sessionStorage.setItem('vv-swipe','1')}catch(_){}
  setTimeout(()=>{location.href=a.href},460)});
addEventListener('pageswap',e=>{try{if(sessionStorage.getItem('vv-arrive')==='1')e.viewTransition?.skipTransition()}catch(_){}});
let sw0=false;try{sw0=sessionStorage.getItem('vv-swipe')==='1';sessionStorage.removeItem('vv-swipe')}catch(_){}
if(sw0&&!NOFX&&!reduce){const sw=document.createElement('div');sw.className='swipe cover';document.body.append(sw);requestAnimationFrame(()=>requestAnimationFrame(()=>{sw.classList.add('out');setTimeout(()=>sw.remove(),500)}))}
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
  if(NOFX||SCREEN||reduce||p.dist<20){p.sec.classList.add('static');return}
  p.sec.style.height=(p.st.offsetHeight+p.dist)+'px'});
const bands=[...document.querySelectorAll('.band img')];
const tick=()=>{pins.forEach(p=>{if(p.sec.classList.contains('static'))return;const k=Math.min(1,Math.max(0,(p.top-p.sec.getBoundingClientRect().top)/p.dist));
    p.tr.style.transform=`translate3d(${(rtl()?1:-1)*k*p.dist}px,0,0)`;p.bar&&p.bar.style.setProperty('--p',k)});
  if(!NOFX&&!reduce&&!SCREEN)bands.forEach(im=>{const r=im.parentElement.getBoundingClientRect();if(r.bottom<0||r.top>VH)return;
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
  let inView=false;const run=()=>{sh.classList.remove('play');void sh.offsetWidth;if(inView&&!NOFX&&!reduce&&!SCREEN)sh.classList.add('play')};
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
  const set=(el,z,clip,op)=>{el.style.zIndex=z;el.style.clipPath=clip;el.style.opacity=op};
  const draw=()=>{
    // the full-page swing: the pivot hangs above the screen, so the rod crosses the whole page and each end shows one page whole
    const W=sec.clientWidth,H=sec.clientHeight,P=H*1.6,s=Math.cos(t/10000*2*Math.PI),e=Math.sign(s)*Math.pow(Math.abs(s),.55);
    const A=Math.atan((W/2+60)/P),th=A*e;
    arm.style.transform=`rotate(${(-th).toFixed(4)}rad)`;
    const k=Math.tan(th),x0=(W/2+k*P).toFixed(1),xb=(W/2+k*(P+H)).toFixed(1);
    set(p1,1,`polygon(-2px -2px,${x0}px -2px,${xb}px ${H+2}px,-2px ${H+2}px)`,1);
    set(p2,1,`polygon(${x0}px -2px,${W+2}px -2px,${W+2}px ${H+2}px,${xb}px ${H+2}px)`,1);
    if(e>.6)page(1);else if(e<-.6)page(2)};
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

// Dec 21 (3): the lobby elevator opens empty. Then one floor at a time builds its logo and name right where they
// sit on its card, and the built shape turns into the real logo and name in the same place:
// Tech as Matrix rain of 0s and 1s on a dark card, Marketing from flying Instagram, TikTok, Facebook and WhatsApp
// marks (Simple Icons paths, CC0), Hospitality laid brick by brick.
(()=>{
  const box=document.querySelector('.landing .cab__in');if(!box)return;
  const fls=[...box.querySelectorAll('.lfloor')];
  if(!fls.length||typeof Path2D==='undefined'||typeof DOMMatrix==='undefined'||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  const cv=document.createElement('canvas'),ctx=cv.getContext&&cv.getContext('2d');if(!ctx)return;
  cv.className='lfx';cv.setAttribute('aria-hidden','true');
  const R=document.documentElement,EN=R.lang==='en';R.classList.add('lb-build');
  const skip=document.createElement('button');skip.type='button';skip.className='lfx-skip';skip.textContent=EN?'Skip':'تخطّي';
  let done=false;
  const showAll=()=>{if(done)return;done=true;fls.forEach(f=>f.classList.add('is-on','is-built'));R.classList.add('lb-done');cv.remove();skip.remove()};
  skip.addEventListener('click',showAll);setTimeout(showAll,14000);
  box.append(cv,skip);
  const rnd=(a,b)=>a+Math.random()*(b-a),cl=v=>v<0?0:v>1?1:v,oc=t=>1-Math.pow(1-t,3),
    ob=t=>{const c=1.4;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
  const C=p=>{const q=new Path2D();q.addPath(new Path2D(p),new DOMMatrix([1,0,0,1,-12,-12]));return q};
  const SOC=[['#E4405F',C('M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077')],['#111111',C('M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z')],['#0866FF',C('M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z')],['#25D366',C('M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z')]];
  let W=0,H=0,dpr=1,small=false,B=null;
  // the card's own logo and name, drawn where they sit, so the pixels say where each piece lands
  function compose(fl){
    const c=document.createElement('canvas');c.width=W;c.height=H;const o=c.getContext('2d',{willReadFrequently:true});
    const i=fl.querySelector('.lfloor__logo'),im=i&&i.querySelector('img'),b=fl.querySelector('.lfloor__t b');
    if(i){const r=i.getBoundingClientRect(),cx=r.left-B.left+r.width/2,cy=r.top-B.top+r.height/2,lw=Math.max(3,r.width*.07);
      o.lineWidth=lw;o.strokeStyle=getComputedStyle(i).borderTopColor;o.beginPath();o.arc(cx,cy,r.width/2-lw/2,0,7);o.stroke();
      const cim=fl._cim;if(im&&cim&&cim.naturalWidth){const m=im.getBoundingClientRect(),z=Math.min(m.width/cim.naturalWidth,m.height/cim.naturalHeight),dw=cim.naturalWidth*z,dh=cim.naturalHeight*z;
        o.drawImage(cim,m.left-B.left+(m.width-dw)/2,m.top-B.top+(m.height-dh)/2,dw,dh)}}
    if(b){const st=getComputedStyle(b),rg=document.createRange();rg.selectNodeContents(b);const r=rg.getBoundingClientRect(),fs=parseFloat(st.fontSize);
      o.font=`${st.fontWeight} ${st.fontSize} ${st.fontFamily}`;o.fillStyle='#111';o.strokeStyle='#111';o.textAlign='left';if('letterSpacing' in o)o.letterSpacing=st.letterSpacing;
      const m=o.measureText(b.textContent),a=m.fontBoundingBoxAscent||fs*.8,d=m.fontBoundingBoxDescent||fs*.2,y=r.top-B.top+(r.height-(a+d))/2+a;
      o.lineWidth=fs*.05;o.lineJoin='round';o.fillText(b.textContent,r.left-B.left,y);o.strokeText(b.textContent,r.left-B.left,y)}
    // the line under the name and the floor number box, so the whole card builds, not only the name
    const sm=fl.querySelector('.lfloor__t small'),nb=fl.querySelector('.lfloor__n');
    if(sm&&getComputedStyle(sm).display!=='none'){const st=getComputedStyle(sm),rg=document.createRange();rg.selectNodeContents(sm);const r=rg.getBoundingClientRect(),fs=parseFloat(st.fontSize);
      if(r.width){o.save();o.font=`700 ${st.fontSize} ${st.fontFamily}`;o.direction=st.direction||'rtl';o.textAlign=o.direction==='rtl'?'right':'left';o.fillStyle='#111';o.strokeStyle='#111';o.lineWidth=fs*.14;o.lineJoin='round';
        const m=o.measureText(sm.textContent),a=m.fontBoundingBoxAscent||fs*.8,d=m.fontBoundingBoxDescent||fs*.2,y=r.top-B.top+(r.height-(a+d))/2+a,x=o.direction==='rtl'?r.right-B.left:r.left-B.left;
        o.fillText(sm.textContent.trim(),x,y);o.strokeText(sm.textContent.trim(),x,y);o.restore()}}
    if(nb&&getComputedStyle(nb).display!=='none'){const r=nb.getBoundingClientRect(),st=getComputedStyle(nb),x=r.left-B.left,y=r.top-B.top;
      if(r.width){o.save();o.fillStyle='#111';o.beginPath();if(o.roundRect)o.roundRect(x,y,r.width,r.height,parseFloat(st.borderTopLeftRadius)||8);else o.rect(x,y,r.width,r.height);o.fill();
        o.globalCompositeOperation='destination-out';o.font=`800 ${st.fontSize} ${st.fontFamily}`;o.textAlign='center';o.textBaseline='middle';
        if('letterSpacing' in o)o.letterSpacing=st.letterSpacing;o.lineWidth=parseFloat(st.fontSize)*.08;o.fillText(nb.textContent.trim(),x+r.width/2,y+r.height/2+1);o.strokeText(nb.textContent.trim(),x+r.width/2,y+r.height/2+1);o.restore()}}
    try{return o.getImageData(0,0,W,H).data}catch(e){if(fl._cim){fl._cim=null;return compose(fl)}throw e}}
  const A=(d,x,y)=>{x|=0;y|=0;return x<0||y<0||x>=W||y>=H?0:d[(y*W+x)*4+3]};
  function make(fl,kind){
    const r=fl.getBoundingClientRect(),F={fl,kind,r:{x:r.left-B.left,y:r.top-B.top,w:r.width,h:r.height,rad:parseFloat(getComputedStyle(fl).borderTopLeftRadius)||14}},d=compose(fl),q=F.r;
    if(kind==='tech'){
      const cw=small?4:5,ch=cw*1.15,c0=Math.floor(q.x/cw),c1=Math.ceil((q.x+q.w)/cw),r0=Math.floor(q.y/ch),r1=Math.ceil((q.y+q.h)/ch),cs=[],lock=[];
      for(let c=c0;c<c1;c++){const g={};cs.push({c,x:c*cw+cw/2,d:rnd(0,450),v:q.h/rnd(650,900),g,l:(8+Math.random()*9)|0})}
      cs.forEach((o,k)=>{for(let rr=r0;rr<r1;rr++){o.g[rr]=Math.random()<.5?'0':'1';if(A(d,o.x,rr*ch+ch/2)>100)lock.push({k,x:o.x,y:rr*ch+ch/2,g:Math.random()<.5?'0':'1'})}});
      let end=0;cs.forEach(o=>end=Math.max(end,o.d+(q.h+o.l*ch)/o.v));
      Object.assign(F,{cw,ch,cs,lock,end:Math.min(end,1900)});
    }else if(kind==='marketing'){
      const st=small?4:5,P=[],cx=q.x+q.w/2,cy=q.y+q.h/2;
      for(let y=q.y;y<q.y+q.h;y+=st)for(let x=q.x;x<q.x+q.w;x+=st)if(A(d,x,y)>100){const a=rnd(0,6.283),rr=rnd(.45,.9)*Math.max(W,H)*.5;
        P.push({tx:x,ty:y,sx:cx+Math.cos(a)*rr,sy:cy+Math.sin(a)*rr,bx:rnd(-80,80),by:rnd(-80,80),r0:rnd(-2.4,2.4),
          d:((x-q.x)/q.w)*600+rnd(0,500),dur:rnd(560,820),i:Math.random()*4|0})}
      let end=0;P.forEach(p=>end=Math.max(end,p.d+p.dur));Object.assign(F,{P,u:st*1.12,end});
    }else{
      const bw=small?5:6,bh=3,P=[];let row=0,minR=1e9,maxR=-1;
      for(let y=Math.floor(q.y);y<q.y+q.h;y+=bh,row++){const off=row%2?bw/2:0;
        for(let x=q.x-off;x<q.x+q.w;x+=bw){const m=y+bh/2,n=(A(d,x+bw*.25,m)>90)+(A(d,x+bw*.5,m)>90)+(A(d,x+bw*.75,m)>90);
          if(n>=2){P.push({x,y,row,c:['#B8832E','#C9974C','#A8742A','#D3A65A'][Math.random()*4|0]});minR=Math.min(minR,row);maxR=Math.max(maxR,row)}}}
      const nr=Math.max(1,maxR-minR+1),rg=Math.max(12,1150/nr);
      P.forEach(p=>{p.d=(maxR-p.row)*rg+((p.x-q.x)/q.w)*200;p.dur=320});
      let end=0;P.forEach(p=>end=Math.max(end,p.d+p.dur));Object.assign(F,{P,bw,bh,end});
    }
    return F}
  function rr(g,q){g.beginPath();if(g.roundRect)g.roundRect(q.x,q.y,q.w,q.h,q.rad);else g.rect(q.x,q.y,q.w,q.h)}
  function dTech(F,n,a){const g=ctx,q=F.r;g.setTransform(dpr,0,0,dpr,0,0);
    g.globalAlpha=a*cl(n/220)*.97;g.fillStyle='#07131d';rr(g,q);g.fill();g.save();rr(g,q);g.clip();
    g.font=`800 ${F.cw*1.35}px ui-monospace,Menlo,Consolas,monospace`;g.textAlign='center';g.textBaseline='middle';
    if(n<F.end+300)for(const o of F.cs){const hy=q.y+(n-o.d)*o.v;const hr=Math.floor(hy/F.ch);
      for(let k=0;k<o.l;k++){const r=hr-k,ch=o.g[r];if(ch===undefined)continue;if(Math.random()<.04)o.g[r]=ch==='0'?'1':'0';
        g.globalAlpha=a*(k?(1-k/o.l)*.5:.9);g.fillStyle=k?'#38BDF8':'#E6FAFF';g.fillText(o.g[r],o.x,r*F.ch+F.ch/2)}}
    for(const L of F.lock){const o=F.cs[L.k],hy=q.y+(n-o.d)*o.v;if(hy<L.y)continue;if(Math.random()<.01)L.g=L.g==='0'?'1':'0';
      g.globalAlpha=a;g.fillStyle=(hy-L.y)/o.v<110?'#FFFFFF':'#7DD3FC';g.fillText(L.g,L.x,L.y)}
    g.restore();g.globalAlpha=1}
  function dMkt(F,n,a){const g=ctx;for(const p of F.P){const q=(n-p.d)/p.dur;if(q<=0)continue;const t=cl(q),e=oc(t),u=1-e;
      const x=u*u*p.sx+2*u*e*(p.tx+p.bx)+e*e*p.tx,y=u*u*p.sy+2*u*e*(p.ty+p.by)+e*e*p.ty,s=F.u*(q<1?3.6-2.6*ob(t):1),r=p.r0*(1-e),k=s/24;
      const S=SOC[p.i];g.globalAlpha=a*cl(q*3);g.fillStyle=S[0];
      g.setTransform(dpr*k*Math.cos(r),dpr*k*Math.sin(r),-dpr*k*Math.sin(r),dpr*k*Math.cos(r),dpr*x,dpr*y);g.fill(S[1])}
    g.globalAlpha=1;g.setTransform(dpr,0,0,dpr,0,0)}
  function dHosp(F,n,a){const g=ctx;g.setTransform(dpr,0,0,dpr,0,0);
    for(const p of F.P){const q=(n-p.d)/p.dur;if(q<=0)continue;const t=cl(q),e=ob(t),y=p.y-22*(1-e);
      g.globalAlpha=a*cl(q*4);g.fillStyle=p.c;g.fillRect(p.x+.5,y+.5,F.bw-1,F.bh-1);
      g.fillStyle='rgba(255,255,255,.3)';g.fillRect(p.x+.5,y+.5,F.bw-1,.8)}
    g.globalAlpha=1}
  const DRAW={tech:dTech,marketing:dMkt,hospitality:dHosp},HOLD=300,MORPH=520;
  async function go(){
    const load=f=>{const im=f.querySelector('img');if(!im)return 0;const c=new Image();c.crossOrigin='anonymous';
      return new Promise(r=>{c.onload=()=>{f._cim=c;r()};c.onerror=()=>r();c.src=im.currentSrc||im.src})};
    try{await Promise.race([Promise.all([document.fonts?document.fonts.ready:0,...fls.map(load)]),new Promise(r=>setTimeout(r,1500))])}catch(e){}
    if(done)return;
    B=box.getBoundingClientRect();W=Math.ceil(B.width);H=Math.ceil(B.height);small=W<640;dpr=Math.min(2,devicePixelRatio||1);
    cv.width=W*dpr;cv.height=H*dpr;
    let Fs;try{Fs=fls.map(f=>make(f,f.dataset.floor))}catch(e){if(/lbwait/.test(location.search))document.title='LBERR '+e;return showAll()}
    let T=Math.max(performance.now()+60,1150)+(/[?&]lbwait=(\d+)/.test(location.search)?+RegExp.$1:0);
    Fs.forEach(F=>{F.t0=T;F.tm=T+F.end+HOLD;T=F.tm+MORPH*.6});
    const w0=innerWidth;addEventListener('resize',()=>{if(Math.abs(innerWidth-w0)>40)showAll()});
    const tick=t=>{if(done)return;ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,cv.width,cv.height);
      for(const F of Fs){if(t<F.t0)continue;if(!F.on){F.on=true;F.fl.classList.add('is-on')}
        const mp=(t-F.tm)/MORPH;if(mp>=1)continue;
        if(mp>=0&&!F.built){F.built=true;F.fl.classList.add('is-built')}
        DRAW[F.kind](F,t-F.t0,mp<0?1:1-cl(mp))}
      const last=Fs[Fs.length-1];if(t>=last.tm)R.classList.add('lb-done');
      if(t<last.tm+MORPH)requestAnimationFrame(tick);else{Fs.forEach(F=>F.fl.classList.add('is-on','is-built'));done=true;R.classList.add('lb-done');cv.remove();skip.remove()}};
    requestAnimationFrame(tick)}
  go()})();
