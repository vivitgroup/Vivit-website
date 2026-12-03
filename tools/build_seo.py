#!/usr/bin/env python3
"""Generate static SEO/GEO/AEO pages from tools/seo-source.txt.
Run from repo root:  python3 tools/build_seo.py
EN -> /<path>/index.html (also served at /en/<path> via vercel rewrite); AR -> /ar/<path>/index.html"""
import re,json,html,os,shutil,collections
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE='https://www.vivit-group.com'
t=open(os.path.join(R,'tools/seo-source.txt'),encoding='utf-8').read()
org=json.loads(re.search(r'Organization JSON-LD.*?```json\n(.*?)```',t,re.S).group(1))
pages=collections.OrderedDict()
for m in re.finditer(r'^## (/\S*)\n(.*?)(?=^## /|\Z)',t[t.index('\n## /'):],re.S|re.M):
    path,blk=m.group(1),m.group(2); langs={}
    for lm in re.finditer(r'### (EN|AR)\n(.*?)(?=### (?:EN|AR)\n|\Z)',blk,re.S):
        b=lm.group(2); g=lambda k:(re.search(r'- '+k+r': (.*)',b) or [None,None])[1]
        body=(re.search(r'- Body text:\n(.*)',b,re.S) or [None,''])[1].strip()
        faq=re.findall(r'  - Q: (.*)\n    A: (.*)',b)
        ld=[json.loads(x) for x in re.findall(r'```json\n(.*?)```',b,re.S)]
        langs[lm.group(1).lower()]=dict(title=g('Title'),desc=g('Description'),h1=g('H1'),body=body,faq=faq,ld=ld)
    pages[path]=langs
E_=html.escape
def url(path,l):
    if l=='ar': return SITE+'/ar'+('' if path=='/' else path)
    return SITE+('/' if path=='/' else path)
def clean(body,h1,title):
    b=body
    i=b.find(h1) if h1 else -1
    if h1:
        first=b.find(h1); i=b.find(h1,first+len(h1)); i=i if i>0 else first
    if i>0: b=b[i:]
    j=b.find('Marketing brings it to the world.')
    if j<0:
        j=b.find('Marketing brings it to the world')
    if j>0: b=b[:j]
    b=re.sub(r'\b(English العربية|English|العربية)\b','',b)
    return re.sub(r'\s+',' ',b).strip()
def paras(b,h1):
    b=b.replace(h1,'',1).strip() if h1 else b
    s=re.split(r'(?<=[.!?؟])\s+',b); out=[];cur=''
    for x in s:
        cur=(cur+' '+x).strip()
        if len(cur)>260: out.append(cur);cur=''
    if cur: out.append(cur)
    return out
def crumbs(path,l):
    segs=[s for s in path.split('/') if s]
    home='الرئيسية' if l=='ar' else 'Home'
    out=[(home,url('/',l))]; p=''
    for s in segs[:-1]:
        p+='/'+s; out.append((s.replace('-',' ').title(),url(p,l)))
    return out
groups=collections.defaultdict(list)
for p in pages: groups[p.split('/')[1] if p!='/' else ''].append(p)
def tmpl(path,l,d):
    other='ar' if l=='en' else 'en'
    h1=d['h1'] or d['title']; desc=d['desc'] or ''
    if path=='/' and l=='en': h1='We turn ideas into real growth.'; desc=desc or org['description']
    canon=url(path,l)
    hre=[]
    for k in pages[path]: hre.append(f'<link rel="alternate" hreflang="{k}" href="{url(path,k)}">')
    hre.append(f'<link rel="alternate" hreflang="x-default" href="{url(path,"en") if "en" in pages[path] else canon}">')
    ld=[org]; seen=set()
    for x in d['ld']:
        k=json.dumps(x,sort_keys=True)
        if k in seen: continue
        seen.add(k); ld.append(x)
    if d['faq'] and not any(x.get('@type')=='FAQPage' for x in ld):
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in d['faq']]})
    if not any(x.get('@type')=='BreadcrumbList' for x in ld) and path!='/':
        cs=crumbs(path,l)+[(h1,canon)]
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(cs)]})
    ldh=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)
    cs=crumbs(path,l)
    bc=' / '.join(f'<a href="{u.replace(SITE,"") or "/"}">{E_(n)}</a>' for n,u in cs)
    body=''.join(f'<p>{E_(x)}</p>' for x in paras(clean(d['body'],h1,d['title']),h1))
    faq=''
    if d['faq']:
        faq='<section class="seo-faq"><h2>'+('أسئلة شائعة' if l=='ar' else 'FAQ')+'</h2>'+''.join(f'<details><summary>{E_(q)}</summary><p>{E_(a)}</p></details>' for q,a in d['faq'])+'</section>'
    sec=path.split('/')[1] if path!='/' else ''
    sib=[p for p in groups[sec] if p!=path and l in pages[p]][:8] if sec else []
    rel=''
    if sib:
        rel='<nav class="seo-rel"><h2>'+('صفحات ذات صلة' if l=='ar' else 'Related')+'</h2>'+''.join(f'<a href="{url(p,l).replace(SITE,"")}">{E_(pages[p][l]["h1"] or pages[p][l]["title"])}</a>' for p in sib)+'</nav>'
    sw=f'<a class="btn ol dk" href="{url(path,other).replace(SITE,"") or "/"}" hreflang="{other}">{"English" if other=="en" else "العربية"}</a>' if other in pages[path] else ''
    dr='rtl' if l=='ar' else 'ltr'
    return f'''<!doctype html>
<html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E_(d['title'])}</title><meta name="description" content="{E_(desc)}">
<link rel="canonical" href="{canon}">{''.join(hre)}
<meta property="og:title" content="{E_(d['title'])}"><meta property="og:description" content="{E_(desc)}"><meta property="og:url" content="{canon}"><meta property="og:type" content="article"><meta property="og:image" content="{SITE}/assets/k/hero-news.webp">
<meta name="theme-color" content="#A71A25"><link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css">{ldh}</head>
<body class="seo"><header class="nav"><div class="wrap bar"><a class="logo" href="/"><svg><use href="/assets/img/sprite.svg#vmark"/></svg><span>VIVIT<b>-GROUP</b></span></a><div class="right">{sw}<a class="btn sm" href="/#contact" style="display:inline-flex">{"تواصل معانا" if l=="ar" else "Contact"}</a></div></div></header>
<main class="sec cream seo-main"><div class="wrap"><nav class="seo-bc">{bc}</nav><article><h1>{E_(h1)}</h1><p class="lead">{E_(desc)}</p><div class="seo-body">{body}</div>{faq}{rel}</article></div></main>
<footer class="foot"><div class="wrap"><div class="mag"><span>VIVIT GROUP</span><span>{org['telephone']}</span><span>{org['email']}</span></div></div></footer></body></html>'''
# clean previous output
for d_ in os.listdir(R):
    p_=os.path.join(R,d_)
    if os.path.isdir(p_) and d_ not in('assets','tools','.git','ar') and d_ in {k.split('/')[1] for k in pages if k!='/'}: shutil.rmtree(p_)
shutil.rmtree(os.path.join(R,'ar'),ignore_errors=True)
count=0;urls={'en':[],'ar':[]}
for path,langs in pages.items():
    for l,d in langs.items():
        if path=='/' and l=='en': continue
        out=os.path.join(R,'ar' if l=='ar' else '', path.strip('/'),'index.html')
        os.makedirs(os.path.dirname(out),exist_ok=True)
        open(out,'w',encoding='utf-8').write(tmpl(path,l,d)); count+=1
        urls[l].append((path,url(path,l)))
def sm(name,items):
    x='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    for p,u in items:
        x+=f'<url><loc>{u}</loc>'
        for k in pages[p]: x+=f'<xhtml:link rel="alternate" hreflang="{k}" href="{url(p,k)}"/>'
        x+='</url>\n'
    open(os.path.join(R,name),'w').write(x+'</urlset>\n')
core=[(p,u) for p,u in urls['en'] if p.split('/')[1:2]==[] or p.split('/')[1] in('about','contact','company-facts','careers','evidence','editorial-policy','cookies','privacy','terms')]
cont=[(p,u) for p,u in urls['en'] if p.split('/')[1:2] and p.split('/')[1] in('guides','insights','compare')]
used={p for p,_ in core+cont}
sol=[(p,u) for p,u in urls['en'] if p not in used and p.split('/')[1:2] and p.split('/')[1] in('ai','marketing','technology','solutions','services','media','software')]
used|={p for p,_ in sol}
exp=[(p,u) for p,u in urls['en'] if p not in used]
sm('sitemap-core.xml',core+[('/',SITE+'/')]);sm('sitemap-content.xml',cont);sm('sitemap-solutions.xml',sol);sm('sitemap-expansion.xml',exp);sm('sitemap-ar.xml',urls['ar'])
names=['core','content','solutions','expansion','ar']
open(os.path.join(R,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<sitemap><loc>{SITE}/sitemap-{n}.xml</loc></sitemap>\n' for n in names)+'</sitemapindex>\n')
open(os.path.join(R,'robots.txt'),'w').write('User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /admin/\nDisallow: /dashboard\nDisallow: /login\nDisallow: /api/\n\nSitemap: '+SITE+'/sitemap.xml\n')
# llms.txt
L=['# Vivit Group','> '+org['description'],'',f"Contact: {org['email']} · {org['telephone']} · {org['address']['streetAddress']}, {org['address']['addressLocality']}, Egypt",'']
for sec,ttl in [('guides','Guides'),('compare','Comparisons'),('insights','Insights'),('industries','Industries')]:
    L.append(f'## {ttl}')
    for p in groups.get(sec,[]):
        if 'en' in pages[p]: L.append(f"- [{pages[p]['en']['h1'] or pages[p]['en']['title']}]({url(p,'en')}): {pages[p]['en']['desc'] or ''}")
    L.append('')
open(os.path.join(R,'llms.txt'),'w',encoding='utf-8').write('\n'.join(L))
print('pages',count,{k:len(v) for k,v in urls.items()},'core',len(core),'content',len(cont),'sol',len(sol),'exp',len(exp))
