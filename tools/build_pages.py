#!/usr/bin/env python3
"""Compose index.html, tech.html, hospitality.html, work.html from tools/parts/*.html. Run from repo root."""
import re,os
P=lambda n: open(f'tools/parts/{n}.html').read()
def T(en,ar): return f'data-en="{en}" data-ar="{ar}">{ar}'
head=P('_head'); foot=P('foot'); tail=open('tools/parts/_tail.html').read()

NAV=[('/#services','Marketing','تسويق'),('/tech','Technology','تكنولوجيا'),('/hospitality','Hospitality','ضيافة'),('/our-work','Work','شغلنا'),('/#results','Results','النتايج'),('/#process','Process','طريقتنا')]
links=''.join(f'<a href="{h}" data-en="{e}" data-ar="{a}">{a}</a>' for h,e,a in NAV)
sheet=links+'<a href="/#contact" data-en="Contact" data-ar="تواصل معانا">تواصل معانا</a>'
head=re.sub(r'<nav class="links">.*?</nav>',f'<nav class="links">{links}</nav>',head,flags=re.S)
head=re.sub(r'<div class="sheet" id="sheet">.*?</div>',f'<div class="sheet" id="sheet">{sheet}</div>',head,flags=re.S)
head=head.replace('href="#top"','href="/"').replace('href="#contact"','href="/#contact"')
foot=foot.replace('href="#top"','href="/"')
foot=re.sub(r'href="#(divisions|services|tech|hospitality|work|process|contact|feed|results)"',lambda m:{'tech':'href="/tech"','hospitality':'href="/hospitality"','work':'href="/our-work"'}.get(m.group(1),f'href="/#{m.group(1)}"'),foot)

def page(path,title,desc,body):
    h=head
    h=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',h,flags=re.S)
    h=re.sub(r'(<meta name="description" content=")[^"]*',r'\g<1>'+desc,h)
    url='https://www.vivit-group.com'+path
    h=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{url}">',h)
    h=re.sub(r'<link rel="alternate" hreflang="en" href="[^"]*"><link rel="alternate" hreflang="ar" href="[^"]*"><link rel="alternate" hreflang="x-default" href="[^"]*">',
             f'<link rel="alternate" hreflang="en" href="{url}"><link rel="alternate" hreflang="ar" href="https://www.vivit-group.com/ar{path if path!="/" else ""}"><link rel="alternate" hreflang="x-default" href="{url}">',h)
    if path!='/': h=re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>','',h,flags=re.S)
    return h+'<main id="top">'+body+'</main>'+foot+tail

# ---------- helpers
def band(cls,words,icons=()):
    seq=''.join(f'<span>{w}</span><img src="assets/k/o{(i%5)+1}.webp" alt="">' for i,w in enumerate(words*2))
    return f'<div class="band {cls}" aria-hidden="true"><div class="bt">{seq}{seq}</div></div>'
def scene(idn,cls,length,bg,video,poster,caps,extra='',tag=''):
    c=''.join(f'<div class="cap" data-at="{a}"><b {T(e,ar)}</b></div>' for a,e,ar in caps)
    return f'''<section class="scene {cls}" id="{idn}" style="--len:{length}vh;--bg:{bg}"><div class="pin2"><div class="sv-v"><video muted playsinline preload="auto" poster="{poster}" data-scrub="{video}"></video></div>{tag}<div class="caps">{c}</div>{extra}</div></section>'''
def sub(p,a,b): 
    assert a in p,a[:40]; return p.replace(a,b)

# ---------- HOME
div=P('divisions'); div=sub(div,'href="#tech"','href="/tech"'); div=sub(div,'href="#hospitality"','href="/hospitality"')
tree=scene('tree','tree',220,'#E10F0E','assets/v/tree-s.mp4','assets/v/tree.jpg',
 [(0,'Roots','جذور'),(.3,'Strategy grows','الاستراتيجية بتكبر'),(.62,'Content blooms','المحتوى بيزهر'),(.85,'Your brand, special.','براندك، مميز.')],
 tag='<div class="stag">THINK · MAKE · REACH</div>')
wg=f'''<section class="wgs" id="wegot"><div class="wrap"><div class="head rv"><span class="kick m" {T("What do you need?","محتاج إيه؟")}</span>
<h2 {T("Need branding? Graphics? SEO? <em>We got you.</em>","محتاج براند؟ جرافيك؟ SEO؟ <em>إحنا معاك.</em>")}</h2></div></div>
<div class="tri">{''.join(f'<div class="tv rv" style="--d:{i*.1}s"><video muted loop playsinline preload="none" data-src="assets/v/wegot.mp4" data-t="{t}" poster="assets/v/wegot.jpg"></video></div>' for i,t in enumerate([0,4,8]))}</div>
<div class="wrap"><div class="chips rv">{''.join(f'<a class="chip" href="{h}" {T(e,a)}</a>' for h,e,a in [('/#services','Branding','براند'),('/#services','Graphics','جرافيك'),('/#services','SEO · GEO · AEO','SEO · GEO · AEO'),('/tech','Website','موقع'),('/tech','App','تطبيق'),('/#services','Ads','إعلانات'),('/hospitality','Hospitality','ضيافة')])}</div></div></section>'''
res=P('results')
lamps=scene('lamps','lamps',200,'#FFFFF4','assets/v/lamps-s.mp4','assets/v/lamps.jpg',
 [(0,'The slow way','الطريق البطيء'),(.45,'Under the right light…','تحت الإضاءة الصح…'),(.75,'Better choice. Faster reach.','الاختيار الأحسن. وصول أسرع.')],
 extra='<div class="kpi" data-at="0.8"><b>29.7x</b><span data-en="ROAS in 12 days · SEAS Egypt" data-ar="عائد إعلاني في ١٢ يوم · SEAS Egypt">عائد إعلاني في ١٢ يوم · SEAS Egypt</span></div>')
def card(k,n,line_en,line_ar,u,img,pg):
    return f'<a class="wc rv" href="{u}"><div class="bro"><div class="bb"><i></i><i></i><i></i><u>{pg}</u></div><img src="assets/s/{img}.webp" alt="{n} website" loading="lazy"></div><div class="wt"><span class="ck">{k}</span><h3>{n}</h3><p {T(line_en,line_ar)}</p></div></a>'
wk=f'''<section class="sec cream" id="work"><div class="wrap"><div class="head rv"><span class="kick r" {T("Selected work","شغل مختار")}</span><h2 {T("Accounts we <em>grow.</em>","حسابات <em>بنكبّرها.</em>")}</h2></div>
<div class="wcg">{card('01 · BEAUTY','ROSE GOLD','Store, banners, posters, social.','متجر وبانرات وبوسترات وسوشيال.','/our-work#rose','rosegold-d1','rosegoldcosmeticsegy.com')}{card('02 · COSMETICS','TNG','+335% sales in 3 months.','+٣٣٥٪ مبيعات في ٣ شهور.','/our-work#tng','tng-d1','tng-cosmetics.com')}{card('03 · FABRICS','BIN SIDDIQ','Site + carousels in Saudi colloquial.','موقع وكاروسيل بلهجة سعودية.','/our-work#bin','binsiddiq-d1','bin-siddiq.com')}</div>
<p class="more rv"><a class="btn rd" href="/our-work"><span {T("All accounts →","كل الحسابات ←")}</span></a></p></div></section>'''
poster_ids=['03','07','01','09','05','11']
rot=[-4,3,-2,4,-3,2]
pc=''.join(f'<img class="rv pp" style="--r:{rot[i]}deg;--d:{i*.06}s" src="assets/k/poster-{n}.webp" alt="VIVIT poster {n}" loading="lazy">' for i,n in enumerate(poster_ids))
feed=f'''<section class="sec cream feedc" id="feed"><div class="wrap"><div class="head rv"><span class="kick r" {T("From the feed","من الفيد")}</span><h2 {T("Posters that <em>stop the scroll.</em>","بوسترات <em>بتوقّف السكرول.</em>")}</h2></div>
<div class="pcol">{pc}<img class="stk k1" src="assets/k/o2.webp" alt=""><img class="stk k2" src="assets/k/o4.webp" alt=""><img class="stk k3" src="assets/k/o1.webp" alt=""></div>
<p class="more rv"><a class="btn rd" dir="ltr" href="https://www.instagram.com/vivit.marketing" target="_blank" rel="noopener"><span>@vivit.marketing</span><i>↗</i></a> <a class="btn ol dk" href="https://www.behance.net/vivitgroup" target="_blank" rel="noopener"><span>Behance</span><i>↗</i></a></p></div></section>'''
myth=P('myth')
lift=f'''<section class="scene elev" id="lift" style="--len:300vh;--bg:#101010"><div class="pin2"><div class="sv-v"><video muted playsinline preload="auto" poster="assets/v/elevator.jpg" data-scrub="assets/v/elevator-s.mp4"></video></div>
<div class="caps"><div class="cap" data-at="0"><b {T("Going up?","طالع؟")}</b></div><div class="cap" data-at="0.3"><b {T("Welcome.","أهلاً.")}</b></div><div class="cap" data-at="0.5"><b {T("VIVIT?","VIVIT؟")}</b></div></div>
<div class="fp" aria-label="Floors"><span class="fh" {T("Choose your floor","اختار الدور")}</span>
<a class="fb" href="/hospitality"><i>3</i><b>HOSPITALITY</b><em {T("Apartments · HoosBee","شقق · HoosBee")}</em></a>
<a class="fb" href="/tech"><i>2</i><b>TECHNOLOGY</b><em {T("Websites · Apps · AI","مواقع · تطبيقات · AI")}</em></a>
<a class="fb" href="/#services"><i>1</i><b>MARKETING</b><em {T("16 services","١٦ خدمة")}</em></a></div></div></section>'''
home=''.join([P('hero'),P('strip'),div,tree,P('services'),band('b-red',['STRATEGY','CONTENT','GROWTH']),wg,res,lamps,wk,band('b-ink',['ARE YOU VIVIT?','WE GOT YOU','BETTER CHOICE']),feed,myth,lift,P('process'),P('faq'),P('contact')])
open('index.html','w').write(page('/','VIVIT Group | تسويق وتكنولوجيا وضيافة في مصر — Marketing, Technology &amp; Hospitality','VIVIT Group — Strategy. Marketing. Growth. استراتيجية وتسويق ونمو حقيقي لبراند حضرتك.',home))

# ---------- TECH
tt=P('tech')
caps=[('01','Websites','مواقع','React · Next.js · WordPress','tech-01'),('02','Mobile apps','تطبيقات موبايل','iOS · Android','tech-03'),('03','AI assistants','مساعدين ذكاء اصطناعي','Sales &amp; support · 24/7','tech-06'),('04','ERP systems','سيستم ERP','Inventory · POS · reporting','tech-12'),('05','Chatbots','شات بوت','WhatsApp · Messenger · Web','tech-13'),('06','Automation','أتمتة ولوحات تحكم','Dashboards · integrations','tech-05')]
cg=''.join(f'<div class="capc rv" style="--d:{i*.06}s"><img src="assets/k/{im}.webp" alt="{e}" loading="lazy"><span class="no">{n}</span><h3 {T(e,a)}</h3><p>{s}</p></div>' for i,(n,e,a,s,im) in enumerate(caps))
tech_extra=f'<section class="sec ink capsec"><div class="wrap"><div class="head rv"><span class="kick b" {T("What we build","بنبني إيه")}</span><h2 {T("Six things, <em>one house.</em>","ست حاجات، <em>بيت واحد.</em>")}</h2></div><div class="capg">{cg}</div></div></section>'
nxt=lambda href,floor,en,ar:f'<section class="nextfloor"><a href="{href}"><span class="nf" {T(en,ar)}</span><b>{floor}</b><i>↑</i></a></section>'
techpage=tt+band('b-sky',['TECHNOLOGY','BUILDS','THE FUTURE'])+tech_extra+nxt('/hospitality','HOSPITALITY','Next floor','الدور اللي فوق')+P('contact')
open('tech.html','w').write(page('/tech','VIVIT-TECHNOLOGY | Websites, Apps, AI & ERP — Egypt','VIVIT Tech House: websites, mobile apps, AI assistants, ERP systems and chatbots. Live platforms for brands across Egypt.',techpage))

# ---------- HOSPITALITY
hp=P('hospitality')
gal=''.join(f'<img class="rv" src="assets/k/hosp-{n}.webp" alt="VIVIT Hospitality visual {n}" loading="lazy" style="--d:{i*.06}s">' for i,n in enumerate(['01','03','04','05','06','10']))
hextra=f'<section class="sec cream"><div class="wrap"><div class="head rv"><span class="kick r" {T("The experience","التجربة")}</span><h2 {T("Hospitality <em>welcomes the world.</em>","الضيافة <em>بتفتح الباب للعالم.</em>")}</h2></div><div class="hgrid">{gal}</div></div></section>'
hpage=hp+band('b-gold',['HOSPITALITY','WELCOMES','THE WORLD'])+hextra+nxt('/#services','MARKETING','Back to the lobby','ارجع للّوبي')+P('contact')
open('hospitality.html','w').write(page('/hospitality','VIVIT-HOSPITALITY | Apartment & villa management — Egypt','VIVIT Hospitality manages hotel units, apartments and villas, and builds HoosBee, a web app for short-stay management.',hpage))

# ---------- WORK
wkp=P('work'); 
ids=['rose','tng','bin']
spreads=re.findall(r'<article class="case.*?</article>',wkp,re.S)
for i,s in enumerate(spreads):
    key={0:'rose',2:'tng',3:'bin'}.get(i)
    if key: spreads[i]=s.replace('<article class="case',f'<article id="{key}" class="case',1)
wk_all=re.sub(r'(<section[^>]*id="work".*?</div></div>)\s*<article.*</article>',lambda m:m.group(1)+''.join(spreads),wkp,flags=re.S)
wpage=wk_all+band('b-red',['ROSE GOLD','TNG','BIN SIDDIQ','PUFF','NHB'])+P('reels')+P('contact')
open('our-work.html','w').write(page('/our-work','VIVIT | Selected work — Rose Gold, TNG, Bin Siddiq, PUFF, NHB','Selected VIVIT work: e-commerce sites, campaigns, reels and brand design for brands across Egypt and Saudi Arabia.',wpage))
print('built')
