#!/usr/bin/env python3
"""VIVIT v8 builder: lobby (index.html) + three division sites. Run from repo root."""
import re, json, html as H

M = json.load(open('assets/v/manifest.json'))['layerRegistration']
PART = lambda n: open(f'tools/parts/{n}.html').read()
WA = 'https://wa.me/201156802222'
V = '/assets/v/'

def a(s): return H.escape(s, quote=True)
def tx(tag, en, ar, cls='', attrs=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c} data-en="{a(en)}" data-ar="{a(ar)}" {attrs}>{ar}</{tag}>'
def sp(en, ar): return f'<span data-en="{a(en)}" data-ar="{a(ar)}">{ar}</span>'

CO_NAME = {'mkt': 'VIVIT-MARKETING', 'tech': 'VIVIT-TECHNOLOGY', 'hosp': 'VIVIT-HOSPITALITY'}
THEME = {'mkt': '#A71A25', 'tech': '#0B0F14', 'hosp': '#B8832E', 'lobby': '#2a0a0e'}
LOGO = {'mkt': 'vivit-logo.png', 'tech': 'vivit-tech-logo.png', 'hosp': 'vivit-hosp-logo.png'}
URL = {'mkt': '/vivit-marketing', 'tech': '/tech', 'hosp': '/hospitality'}

# ------------------------------------------------------------------ layers
def stage_layers(folder, names, cls='', canvas=(1920, 1080), mode='L', ats=None, base=()):
    W, Hh = canvas
    out = []
    for i, n in enumerate(names):
        key = f'{folder}/{n}-{mode}.png'
        r = M.get(key) or {'x':0,'y':0,'width':W,'height':Hh}
        st = f"left:{r['x']/W*100:.3f}%;top:{r['y']/Hh*100:.3f}%;width:{r['width']/W*100:.3f}%;height:{r['height']/Hh*100:.3f}%"
        at = f' data-at="{ats[i]}"' if ats and ats[i] is not None else ''
        c = 'ly base' if n in base else 'ly'
        out.append(f'<div class="{c}"{at} style="{st}"><img data-src="{V}{folder}/{n}-{mode}.webp" alt="" loading="lazy"></div>')
    return ''.join(out)

# ------------------------------------------------------------------ chrome
def head(co, title, desc, path):
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{a(desc)}">
<link rel="canonical" href="https://www.vivit-group.com{path}">
<meta name="theme-color" content="{THEME[co]}">
<meta property="og:title" content="{a(title)}"><meta property="og:description" content="{a(desc)}"><meta property="og:type" content="website">
<meta property="og:image" content="https://www.vivit-group.com{V}05-brand/{(co if co!='lobby' else 'mkt')}/identity/{(co if co!='lobby' else 'mkt')}-og.webp"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml"><link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/assets/fonts/montserrat-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/v8.css?v=8">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Vivit Group","url":"https://www.vivit-group.com/","email":"info@vivit-group.com","telephone":"+201156802222","sameAs":["https://www.instagram.com/vivit.marketing","https://www.behance.net/vivitgroup"],"address":{{"@type":"PostalAddress","streetAddress":"Westgate Business Hub, Westgate Mall CI-316","addressLocality":"First 6th of October","postalCode":"12511","addressCountry":"EG"}}}}</script>
</head><body data-co="{co}">
<div id="curtain" aria-hidden="true"><img src="/assets/img/vivit-mark.png" alt=""></div>'''

def nav(co, links):
    ls = ''.join(f'<a href="#{h}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</a>' for h, e, ar in links)
    sh = ls + f'<a href="#contact" data-en="Contact" data-ar="تواصل معانا">تواصل معانا</a>'
    return f'''<div class="prog" id="prog"></div>
<header class="nav"><div class="wrap">
<a class="logo" href="#top" aria-label="{CO_NAME[co]}"><img src="/assets/img/{LOGO[co]}" alt="{CO_NAME[co]}" height="40"></a>
<nav class="links">{ls}</nav>
<div class="right">
<a class="lobbybtn" href="/" data-go="lobby" aria-label="Lobby"><i><b></b><b></b><b></b></i>{sp('Lobby','اللوبي')}</a>
<button class="lang" id="lang" aria-label="Language">EN</button>
<a class="btn" href="#contact" style="padding:11px 16px">{sp("Let's talk","خلينا نتكلم")}</a>
<button class="burger" id="burger" aria-label="Menu"><i></i></button></div></div></header>
<div class="sheet" id="sheet">{sh}</div>'''

def rails(co):
    return (f'<div class="rail l" aria-hidden="true"><img src="{V}04-rhythm/{co}/rails/{co}-rail-01-wide.webp" alt="" loading="lazy"></div>'
            f'<div class="rail r" aria-hidden="true"><img src="{V}04-rhythm/{co}/rails/{co}-rail-03-wide.webp" alt="" loading="lazy"></div>')

def hero(co, h_en, h_ar, lede_en, lede_ar, chips, cta1, cta2, kick):
    b = f'{V}02-heroes/{co}/banners/{co}-banner-hero'
    ch = ''.join(f'<span data-en="{a(e)}" data-ar="{a(ar)}">{ar}</span>' for e, ar in chips)
    return f'''<section class="hero" id="top"><div class="hb"><picture>
<source media="(min-width:1500px)" srcset="{b}-xl.webp"><source media="(min-width:1000px)" srcset="{b}-laptop.webp"><source media="(min-width:700px)" srcset="{b}-tablet.webp">
<img src="{b}-mobile.webp" alt="" fetchpriority="high"></picture></div>
<div class="wrap"><div class="tx">
{tx('span', kick[0], kick[1], 'kick')}
<h1 class="h" data-en="{a(h_en)}" data-ar="{a(h_ar)}">{h_ar}</h1>
{tx('p', lede_en, lede_ar, 'lede')}
<div class="cta"><a class="btn" href="#contact">{sp(*cta1)}</a><a class="btn ghost" href="{cta2[2]}">{sp(cta2[0], cta2[1])}</a></div>
<div class="chips2">{ch}</div></div></div></section>'''

def marquee(words):
    seq = ''.join(f'<span>{w}</span><b>✦</b>' for w in words * 2)
    return f'<div class="mq" aria-hidden="true"><div>{seq}{seq}</div></div>'

def band(co, n):
    return f'<div class="band" aria-hidden="true" style="background-image:url({V}04-rhythm/{co}/dividers/{co}-divider-0{n}-L.webp)"></div>'

def inter(co, n, en, ar):
    b = f'{V}06-experience/{co}/interstitials/{co}-interstitial-0{n}'
    return f'''<section class="inter"><picture><source media="(max-width:760px)" srcset="{b}-P.webp"><img src="{b}-L.webp" alt="" loading="lazy"></picture>
<div class="wrap"><h2 class="h" data-en="{a(en)}" data-ar="{a(ar)}">{ar}</h2></div></section>'''

def pendulum(words, you, chips, title):
    wd = json.dumps(words, ensure_ascii=False)
    yd = json.dumps(you, ensure_ascii=False)
    bg = you[0].replace('.', '')
    cs = ''.join(f'<a href="{h}">{sp(e, ar)}</a>' for h, e, ar in chips)
    return f'''<section class="pend" id="wegot" data-words='{a(wd)}' data-you='{a(yd)}'><div class="pin">
<div class="ptt" data-en="{a(title[0])}" data-ar="{a(title[1])}">{title[1]}</div><div class="bgw" aria-hidden="true">{bg}</div>
<div class="pv"><div class="rope"><div class="tile"><b></b></div></div></div>
<div class="pchips">{cs}</div></div></section>'''

def seq_scene(idn, title, frames, caps, mode_bg, length=360):
    imgs = ''.join(f'<img data-src="{V}{f}" alt="" loading="lazy">' for f in frames)
    cp = ''.join(f'<b data-en="{a(e)}" data-ar="{a(ar)}">{ar}</b>' for e, ar in caps)
    dots = ''.join('<i></i>' for _ in frames)
    return f'''<section class="scene" id="{idn}" style="--len:{length}vh;--sbg:{mode_bg}"><div class="pin">
<div class="tt" data-en="{a(title[0])}" data-ar="{a(title[1])}">{title[1]}</div>
<div class="stg seq">{imgs}</div><div class="cp">{cp}</div><div class="dots">{dots}</div></div></section>'''

def layer_scene(idn, title, layers_html, caps, mode_bg, length=360):
    cp = ''.join(f'<b data-en="{a(e)}" data-ar="{a(ar)}">{ar}</b>' for e, ar in caps)
    return f'''<section class="scene" id="{idn}" style="--len:{length}vh;--sbg:{mode_bg}"><div class="pin">
<div class="tt" data-en="{a(title[0])}" data-ar="{a(title[1])}">{title[1]}</div>
<div class="stg layers">{layers_html}</div><div class="cp">{cp}</div></div></section>'''

def head_block(kick, h_en, h_ar, cls='m'):
    return f'<div class="head rv">{tx("span", kick[0], kick[1], "kick")}<h2 class="h {cls}" data-en="{a(h_en)}" data-ar="{a(h_ar)}">{h_ar}</h2></div>'

def faq(items):
    out = ''
    for qe, qa, ae, aa in items:
        out += f'<details class="rv"><summary data-en="{a(qe)}" data-ar="{a(qa)}">{qa}</summary><p data-en="{a(ae)}" data-ar="{a(aa)}">{aa}</p></details>'
    return f'<section class="sec" id="faq"><div class="wrap">{head_block(("FAQ","أسئلة"),"Questions, <em>answered.</em>","أسئلة، <em>وإجابات.</em>")}<div class="fl">{out}</div></div></section>'

def contact(co, h_en, h_ar, img, opts):
    o = ''.join(f'<option>{x}</option>' for x in opts)
    return f'''<section class="sec inv" id="contact"><div class="wrap cg"><div>
{tx("span","Let's start","يلا نبدأ","kick")}
<h2 class="h m" data-en="{a(h_en)}" data-ar="{a(h_ar)}">{h_ar}</h2>
<form id="cf" class="cf"><input name="n" required data-ph-en="Name" data-ph-ar="الاسم" placeholder="الاسم"><input name="c" data-ph-en="Company" data-ph-ar="الشركة" placeholder="الشركة"><select name="s">{o}</select>
<textarea name="m" rows="3" data-ph-en="What do you need?" data-ph-ar="محتاج إيه؟" placeholder="محتاج إيه؟"></textarea>
<button class="btn" type="submit">{sp("Send on WhatsApp","ابعت على واتساب")}</button></form>
<p class="addr">West Gate Mall, CI-316, 6th of October City · <a href="mailto:info@vivit-group.com">info@vivit-group.com</a> · <a href="{WA}" target="_blank" rel="noopener">+20 115 680 2222</a><br><a href="https://www.instagram.com/vivit.marketing" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.linkedin.com/company/vivit-mark" target="_blank" rel="noopener">LinkedIn</a> · <a href="https://www.behance.net/vivitgroup" target="_blank" rel="noopener">Behance</a></p></div>
<img class="rv" src="{img}" alt="" loading="lazy"></div></section>'''

def floors(here):
    items = [('hosp', '3', 'VIVIT HOSPITALITY', 'We manage the stay', 'بندير الإقامة'),
             ('tech', '2', 'VIVIT TECH', 'We build the system', 'بنبني السيستم'),
             ('mkt', '1', 'VIVIT MARKETING', 'We bring it to the world', 'بنوصّلك للعالم')]
    out = ''
    for co, n, nm, e, ar in items:
        cls = f'fb {co}' + (' here' if co == here else '')
        out += f'<a class="{cls}" href="{URL[co]}" data-go="{co}"><span class="num">{n}</span><span><b>{nm}</b>{sp(e, ar)}</span></a>'
    return f'''<section class="floors"><div class="wrap"><h2 class="h" data-en="Other floors" data-ar="أدوار تانية">أدوار تانية</h2>
<div class="flrs">{out}</div><p style="margin-top:22px"><a class="btn ghost" style="color:#fff;border-color:#fff" href="/" data-go="lobby">{sp("↑ Back to the lobby","↑ ارجع للّوبي")}</a></p></div></section>'''

def foot():
    return '''<footer class="foot"><div class="wrap"><span>© VIVIT Group · West Gate Mall, 6th of October City, Egypt</span><span><a href="/privacy">Privacy</a> · <a href="/terms">Terms</a> · <a href="/ar">العربية</a></span></div></footer>
<div class="stk" id="stk"><a class="btn" href="https://wa.me/201156802222" target="_blank" rel="noopener">WhatsApp</a><a class="btn ghost" href="#contact">'''+sp("Let's talk","خلينا نتكلم")+'''</a></div>'''

def tail(co):
    return f'''<div id="arrive" hidden aria-hidden="true"></div><script src="/assets/v8.js?v=8" defer></script></body></html>'''

def services_grid(items, co, pane=True):
    cards = ''
    for i, (img, e, ar, de, da) in enumerate(items, 1):
        cards += f'''<a class="svc rv" href="#contact" style="--d:{i*.05:.2f}s"><div class="si"><img src="{img}" alt="" loading="lazy"><em>{i:02d}</em></div><div class="sb"><h3 data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h3><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p><span class="go" data-en="Ask for this" data-ar="اطلبها">اطلبها</span></div></a>'''
    return f'<div class="spane on" style="display:grid">{cards}</div>'

def process(co, steps):
    li = ''
    for i, (no, e, ar, de, da) in enumerate(steps, 1):
        li += f'''<li class="rv" style="--d:{i*.07:.2f}s"><img src="{V}06-experience/{co}/process/{co}-process-0{i}-L.webp" alt="" loading="lazy"><div><span class="no">{no}</span><h3 data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h3><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p></div></li>'''
    return f'<ol class="proc" style="padding:0">{li}</ol>'

# ------------------------------------------------------------------ parsed content from approved parts
def parse_services():
    t = PART('services')
    cards = re.findall(r'<img src="([^"]+)" alt="" loading="lazy"><em>[^<]*</em></div><div class="sb"><h3 data-en="([^"]*)" data-ar="([^"]*)">[^<]*</h3><p data-en="([^"]*)" data-ar="([^"]*)">', t)
    return [(('/' + i if not i.startswith('/') else i), e, ar, de, da) for i, e, ar, de, da in cards]

def parse_trail():
    t = PART('tech')
    out = re.findall(r'<a class="rc" href="([^"]+)"[^>]*><div class="bro "><div class="bb"><i></i><i></i><i></i><u>([^<]*)</u></div><img src="([^"]+)" alt="[^"]*" loading="lazy"></div><div class="rt"><b>([^<]*)</b><span>([^<]*)</span>', t)
    return out

def parse_units():
    t = PART('hospitality')
    return re.findall(r'<a class="ab rv" href="([^"]+)"[^>]*><div class="sc"><b>([^<]*)</b><span>([^<]*)</span></div><h3>([^<]*)</h3><p>([^<]*)</p><em>([^<]*)</em>', t)

SVC = parse_services()          # 16 marketing services, 4 per stage
TRAIL = parse_trail()
UNITS = parse_units()
RES = PART('results')
res_cards = re.findall(r'<div class="rc2 rv"[^>]*><b>([^<]*)</b><h3>([^<]*)</h3><p data-en="([^"]*)" data-ar="([^"]*)">', RES)
res_nums = re.findall(r'<div class="n"><span data-count="(\d+)">0</span>\+</div><div class="l" data-en="([^"]*)" data-ar="([^"]*)">', RES)
res_tms = re.findall(r'<blockquote[^>]*><p data-en="([^"]*)" data-ar="([^"]*)">[^<]*</p><cite>([^<]*)</cite>', RES)
PROC = re.findall(r'<li class="rv"[^>]*><span class="no">([^<]*)</span><h3 data-en="([^"]*)" data-ar="([^"]*)">[^<]*</h3><p data-en="([^"]*)" data-ar="([^"]*)">', PART('process'))
FAQP = re.findall(r'<summary data-en="([^"]*)" data-ar="([^"]*)">[^<]*</summary><p data-en="([^"]*)" data-ar="([^"]*)">', PART('faq'))

def num_row(skip_last=False):
    n = ''.join(f'<div class="rv" style="--d:{i*.07:.2f}s"><div class="n"><span data-count="{c}">0</span>+</div><div class="l" data-en="{e}" data-ar="{ar}">{ar}</div></div>' for i, (c, e, ar) in enumerate(res_nums))
    return f'<div class="nrow">{n}</div>'

def res_card_html():
    c = ''.join(f'<div class="rc2 rv" style="--d:{i*.07:.2f}s"><b>{b}</b><h3>{t}</h3><p data-en="{e}" data-ar="{ar}">{ar}</p></div>' for i, (b, t, e, ar) in enumerate(res_cards))
    return f'<div class="rcg">{c}</div>'

def tms_html():
    c = ''.join(f'<blockquote class="rv" style="--d:{i*.07:.2f}s"><p data-en="{e}" data-ar="{ar}">{ar}</p><cite>{ci}</cite></blockquote>' for i, (e, ar, ci) in enumerate(res_tms))
    return f'<div class="tms">{c}</div>'

# ================================================================== LOBBY
def build_lobby():
    P = f'{V}01-gateway/elevator/panel/'
    h = head('lobby', 'VIVIT Group | Marketing, Technology & Hospitality — Egypt',
             'VIVIT Group — three floors, one group: VIVIT-MARKETING, VIVIT-TECHNOLOGY and VIVIT-HOSPITALITY. Take the elevator.', '/')
    wall = f'{V}01-gateway/elevator/doors/elev-doors-mkt-01'
    h += f'''<main class="lobby" id="top" aria-label="VIVIT lobby">
<div class="wall"><picture><source media="(max-aspect-ratio:1/1)" srcset="{wall}-P.webp"><img src="{wall}-L.webp" alt="" fetchpriority="high"></picture></div>
<div class="doorsfx" aria-hidden="true"></div>
<div class="top"><img src="/assets/img/vivit-logo.png" alt="VIVIT Group"><button class="lang" id="lang">EN</button></div>
<div class="sayz"><h1 class="h" data-en="Three floors. <em>One group.</em>" data-ar="تلات أدوار. <em>مجموعة واحدة.</em>">تلات أدوار. <em>مجموعة واحدة.</em></h1>
{tx('p','Marketing, technology and hospitality under one roof. Press a floor.','تسويق وتكنولوجيا وضيافة تحت سقف واحد. اضغط على الدور.')}
<div class="skip"><a id="cont" hidden href="#"><span data-en="Continue to" data-ar="كمّل على">كمّل على</span> <b></b></a>
<a href="{URL['mkt']}" data-go="mkt">Marketing</a><a href="{URL['tech']}" data-go="tech">Technology</a><a href="{URL['hosp']}" data-go="hosp">Hospitality</a></div></div>
<div class="panel" role="group" aria-label="Elevator floors">
<img class="pimg on" data-s="unlit" src="{P}elev-board-unlit-S.webp" alt="" fetchpriority="high">
<img class="pimg" data-s="hosp" src="{P}elev-board-hosp-lit-S.webp" alt=""><img class="pimg" data-s="tech" src="{P}elev-board-tech-lit-S.webp" alt=""><img class="pimg" data-s="mkt" src="{P}elev-board-mkt-lit-S.webp" alt="">
<div class="lcd" aria-live="polite"></div>
<button class="bt" data-co="hosp" aria-label="Floor 3 — VIVIT Hospitality"></button><button class="bt" data-co="tech" aria-label="Floor 2 — VIVIT Tech"></button><button class="bt" data-co="mkt" aria-label="Floor 1 — VIVIT Marketing"></button>
<div class="np" data-co="hosp"></div><div class="np" data-co="tech"></div><div class="np" data-co="mkt"></div></div>
<div class="hint" data-en="Press 1 · 2 · 3" data-ar="اضغط ١ · ٢ · ٣">اضغط ١ · ٢ · ٣</div>
<noscript><nav style="position:fixed;z-index:9;bottom:10px;left:10px;background:#fff;padding:10px"><a href="{URL['mkt']}">VIVIT Marketing</a> · <a href="{URL['tech']}">VIVIT Technology</a> · <a href="{URL['hosp']}">VIVIT Hospitality</a></nav></noscript>
</main>
<div class="sr"><h2>VIVIT Group</h2><p>VIVIT Group is an Egyptian group of three divisions: VIVIT-MARKETING (strategy, content, performance, production, SEO/GEO/AEO), VIVIT-TECHNOLOGY (websites, apps, ERP, chatbots, AI assistants) and VIVIT-HOSPITALITY (management of hotel units, apartments and villas). Office: West Gate Mall, 6th of October City, Egypt.</p>
<a href="{URL['mkt']}">VIVIT Marketing</a><a href="{URL['tech']}">VIVIT Technology</a><a href="{URL['hosp']}">VIVIT Hospitality</a></div>
<div id="arrive" hidden></div><script src="/assets/v8.js?v=8" defer></script></body></html>'''
    open('index.html', 'w').write(h)

# ================================================================== MARKETING
def build_mkt():
    co = 'mkt'
    h = head(co, 'VIVIT-MARKETING | Marketing agency in Egypt — strategy, content, performance',
             'VIVIT-MARKETING — strategy, content, performance marketing, production, PR and SEO/GEO/AEO for brands in Egypt and Saudi Arabia.', URL[co])
    h += nav(co, [('services', 'Services', 'خدماتنا'), ('work', 'Work', 'شغلنا'), ('results', 'Results', 'النتايج'), ('process', 'Process', 'طريقتنا'), ('faq', 'FAQ', 'أسئلة')])
    h += '<div id="arrive" hidden></div>' if False else ''
    h += rails(co) + '<main id="main">'
    h += hero(co, 'Marketing brings it <em>to the world.</em>', 'التسويق بيوصّلك <em>للعالم.</em>',
              'Strategy, content, performance and production — one team that turns your brand into the one people choose.',
              'استراتيجية ومحتوى وإعلانات وإنتاج — فريق واحد بيخلّي براندك هو اللي الناس بتختاره.',
              [('Strategy', 'استراتيجية'), ('Content', 'محتوى'), ('Performance', 'أداء'), ('Production', 'إنتاج')],
              ('Book an intro meeting', 'احجز اجتماع تعريفي'), ('See the work', 'شوف شغلنا', '#work'), ('Floor 1 · Marketing', 'الدور ١ · تسويق'))
    h += marquee(['STRATEGY', 'CONTENT', 'PERFORMANCE', 'PRODUCTION', 'PR', 'EVENTS', 'SEO · GEO · AEO'])
    sig = stage_layers('02-heroes/mkt/signal', ['mkt-signal-scene', 'mkt-signal-line', 'mkt-signal-chess', 'mkt-signal-film', 'mkt-signal-mic', 'mkt-signal-stage', 'mkt-signal-globe-neutral', 'mkt-signal-globe-complete'],
                       ats=[None, None, .1, .28, .46, .64, .8, .9], base=('mkt-signal-scene','mkt-signal-line'))
    h += layer_scene('signal', ('THE SIGNAL', 'الإشارة'), sig,
                     [('One line', 'خط واحد'), ('Strategy', 'استراتيجية'), ('Production', 'إنتاج'), ('PR & voice', 'علاقات عامة وصوت'), ('Events', 'فعاليات'), ('The world', 'العالم'), ('Reached.', 'وصلنا.')], '#F6F0E4', 340)
    h += inter(co, 1, 'One idea. <em>Out loud.</em>', 'فكرة واحدة. <em>بصوت عالي.</em>')
    h += pendulum([['Need a brand?', 'محتاج براند؟'], ['Need ads?', 'محتاج إعلانات؟'], ['Need a website?', 'محتاج موقع؟'], ['Need an app?', 'محتاج تطبيق؟'], ['Need SEO?', 'محتاج SEO؟'], ['Need content?', 'محتاج محتوى؟']],
                  ['We got you.', 'إحنا معاك.'], [('#services', 'Branding', 'براند'), ('#services', 'Ads', 'إعلانات'), ('/tech', 'Website', 'موقع'), ('/tech', 'App', 'تطبيق'), ('#services', 'SEO · GEO · AEO', 'SEO · GEO · AEO'), ('#services', 'Content', 'محتوى')],
                  ('WHAT DO YOU NEED?', 'محتاج إيه؟'))
    # services explorer
    stages = [('Think', 'فكّر', '#A71A25'), ('Make', 'اعمل', '#01204F'), ('Reach', 'وصّل', '#E3A93B'), ('On the ground', 'على الأرض', '#A71A25')]
    tabs = ''.join(f'<button class="stt{" on" if i==0 else ""}" data-st="{i}"><b>0{i+1}</b>{sp(e, ar)}<i>4</i></button>' for i, (e, ar, c) in enumerate(stages))
    panes = ''
    for i in range(4):
        cards = ''
        for j, (img, e, ar, de, da) in enumerate(SVC[i*4:(i+1)*4], 1):
            logo = 'branding' in e.lower() or 'identity' in e.lower()
            im = f'<img class="lg" src="/assets/img/vivit-mark.png" alt="VIVIT mark" loading="lazy">' if logo else f'<img src="{img}" alt="" loading="lazy">'
            cards += f'<a class="svc" href="#contact"><div class="si">{im}<em>0{i+1}.{j}</em></div><div class="sb"><h3 data-en="{e}" data-ar="{ar}">{ar}</h3><p data-en="{de}" data-ar="{da}">{da}</p><span class="go" data-en="Ask for this" data-ar="اطلبها">اطلبها</span></div></a>'
        panes += f'<div class="spane{" on" if i==0 else ""}" data-p="{i}">{cards}</div>'
    h += f'<section class="sec alt" id="services"><div class="wrap">{head_block(("16 services · 4 stages","١٦ خدمة · ٤ مراحل"),"From the first idea <em>to the last press mention.</em>","من أول فكرة <em>لآخر ظهور إعلامي.</em>")}<div class="stabs">{tabs}</div>{panes}</div></section>'
    h += band(co, 1)
    # poster wall
    rot = [-3, 2, -2, 3, -1, 2, -3, 1, 2, -2, 3, -1]
    pw = ''.join(f'<figure class="rv" style="--r:{rot[i-1]}deg;--d:{i*.04:.2f}s"><img src="{V}05-brand/mkt/posters/mkt-poster-{i:02d}.webp" alt="VIVIT poster {i}" loading="lazy"></figure>' for i in range(1, 13))
    h += f'<section class="sec" id="posters"><div class="wrap">{head_block(("From the feed","من الفيد"),"Posters that <em>stop the scroll.</em>","بوسترات <em>بتوقّف السكرول.</em>")}<div class="pwall">{pw}</div></div></section>'
    # results (flip board)
    rows = ['+335% TNG SALES', '29.7X SEAS ROAS', '1,666 LEADS', '309K VIEWS']
    h += f'<section class="sec dk" id="results"><div class="wrap">{head_block(("Results","النتايج"),"Numbers, <em>not promises.</em>","أرقام، <em>مش وعود.</em>")}<div class="flip rv" data-rows=\'{a(json.dumps(rows))}\' aria-hidden="true"></div><div style="margin-top:46px">{num_row()}{res_card_html()}{tms_html()}</div></div></section>'
    # work
    def wcard(k, n, e, ar, img, pg):
        return f'<div class="wc rv"><div class="bro"><div class="bb"><i></i><i></i><i></i><u>{pg}</u></div><img src="/assets/s/{img}.webp" alt="{n} website" loading="lazy"></div><div class="wt"><span class="ck">{k}</span><h3>{n}</h3><p data-en="{a(e)}" data-ar="{a(ar)}">{ar}</p></div></div>'
    h += f'<section class="sec alt" id="work"><div class="wrap">{head_block(("Selected work","شغل مختار"),"Accounts we <em>grow.</em>","حسابات <em>بنكبّرها.</em>")}<div class="cg3">' + \
         wcard('01 · BEAUTY', 'ROSE GOLD', 'Store, banners, posters, social.', 'متجر وبانرات وبوسترات وسوشيال.', 'rosegold-d1', 'rosegoldcosmeticsegy.com') + \
         wcard('02 · COSMETICS', 'TNG', '+335% sales in 3 months.', '+٣٣٥٪ مبيعات في ٣ شهور.', 'tng-d1', 'tng-cosmetics.com') + \
         wcard('03 · FABRICS', 'BIN SIDDIQ', 'Site + carousels in Saudi colloquial.', 'موقع وكاروسيل بلهجة سعودية.', 'binsiddiq-d1', 'bin-siddiq.com') + '</div></div></section>'
    h += inter(co, 2, 'Built to <em>be remembered.</em>', 'متعمل <em>عشان يتفتكر.</em>')
    h += f'<section class="sec" id="process"><div class="wrap">{head_block(("How we work","طريقتنا"),"Your first <em>90 days.</em>","أول <em>٩٠ يوم</em> معانا.")}'
    h += process(co, [(n, e, ar, de, da) for n, e, ar, de, da in PROC[:4]]) + '</div></section>'
    h += faq(FAQP)
    h += contact(co, 'Book an <em>intro meeting.</em>', 'احجز <em>اجتماع تعريفي.</em>', f'{V}06-experience/mkt/closing/mkt-closing-L.webp', ['Marketing', 'Technology', 'Hospitality', 'Not sure yet'])
    h += '</main>' + floors(co) + foot() + tail(co)
    h = h.replace('<main id="main">', '<main id="main">', 1)
    open('vivit-marketing.html', 'w').write(h)

# ================================================================== TECH
def build_tech():
    co = 'tech'
    h = head(co, 'VIVIT-TECHNOLOGY | Websites, apps, ERP & AI assistants in Egypt',
             'VIVIT-TECHNOLOGY — bilingual websites, mobile apps, ERP systems, chatbots and AI assistants built to work, not just to look good.', URL[co])
    h += nav(co, [('services', 'Systems', 'السيستمز'), ('platforms', 'Built', 'اللي بنيناه'), ('launch', 'Launch', 'الإطلاق'), ('process', 'Process', 'طريقتنا'), ('faq', 'FAQ', 'أسئلة')])
    h += rails(co) + '<main id="main">'
    h += hero(co, 'We build <em>the future.</em>', 'بنبني <em>المستقبل.</em>',
              'Websites, apps, ERP and AI assistants that work on day one — and keep working after launch.',
              'مواقع وتطبيقات وERP ومساعدين ذكاء اصطناعي بتشتغل من أول يوم — وبتفضل شغالة بعد الإطلاق.',
              [('Websites', 'مواقع'), ('Apps', 'تطبيقات'), ('ERP', 'ERP'), ('AI', 'ذكاء اصطناعي')],
              ('Start a project', 'ابدأ مشروع'), ('See what we built', 'شوف اللي بنيناه', '#platforms'), ('Floor 2 · Technology', 'الدور ٢ · تكنولوجيا'))
    h += marquee(['WEBSITES', 'APPS', 'ERP', 'CHATBOTS', 'AI ASSISTANTS', 'DASHBOARDS', 'HOSTING'])
    h += seq_scene('wire', ('WIREFRAME → LIVE', 'من الرسمة للإطلاق'), [f'02-heroes/tech/wire/tech-wire-state-0{i}-L.webp' for i in range(1, 6)],
                   [('Wireframe', 'رسمة أولية'), ('Layout', 'التصميم'), ('Content', 'المحتوى'), ('Data', 'الداتا'), ('LIVE', 'شغّال')], '#0B0F14', 320)
    lines = [{'k': 'cmd', 't': 'vivit new --client you'}, {'k': 'dim', 't': '› discovery · goals · users ........ done'}, {'k': 'cmd', 't': 'vivit build --site --app --ai'},
             {'k': 'ok', 't': '✓ bilingual website (AR/EN)'}, {'k': 'ok', 't': '✓ mobile app (iOS · Android)'}, {'k': 'ok', 't': '✓ ERP modules + dashboards'}, {'k': 'ok', 't': '✓ chatbot trained on your data'},
             {'k': 'cmd', 't': 'vivit launch --support 24/7'}, {'k': 'ok', 't': '● LIVE — and we stay on call.'}]
    h += f'''<section class="sec dk" id="pitch"><div class="wrap">{head_block(("The pitch","العرض"),"One command. <em>Whole product.</em>","أمر واحد. <em>منتج كامل.</em>")}
<div class="term rv" data-lines='{a(json.dumps(lines))}'><div class="tb"><i></i><i></i><i></i></div><div class="tbody"></div></div></div></section>'''
    items = [(f'{V}05-brand/tech/icons/tech-icon-section-01-browser.webp', 'Websites', 'مواقع', 'Fast bilingual sites and stores built to convert.', 'مواقع ومتاجر سريعة بلغتين، متبنية عشان تبيع.'),
             (f'{V}05-brand/tech/icons/tech-icon-section-02-phone.webp', 'Mobile apps', 'تطبيقات موبايل', 'iOS and Android apps your customers keep using.', 'تطبيقات iOS وأندرويد العملاء بيفضلوا يستخدموها.'),
             (f'{V}05-brand/tech/icons/tech-icon-section-03-chip.webp', 'ERP & automation', 'ERP وأتمتة', 'Systems that run orders, stock, staff and money.', 'سيستمز بتدير الأوردرات والمخزون والفريق والفلوس.'),
             (f'{V}05-brand/tech/icons/tech-icon-section-04-lock.webp', 'Security & hosting', 'أمان واستضافة', 'Secure hosting, backups and uptime you can count on.', 'استضافة آمنة ونسخ احتياطي وشغل مستمر.'),
             (f'{V}05-brand/tech/icons/tech-icon-section-05-chat.webp', 'Chatbots & AI', 'شات بوت وAI', 'Assistants that answer customers 24/7 in their language.', 'مساعدين بيردّوا على العملاء ٢٤/٧ بلغتهم.'),
             (f'{V}05-brand/tech/icons/tech-icon-section-06-chart.webp', 'Dashboards', 'لوحات بيانات', 'Your numbers, live, on one screen.', 'أرقامك لايف على شاشة واحدة.')]
    h += f'<section class="sec" id="services"><div class="wrap">{head_block(("What we build","اللي بنبنيه"),"Systems that <em>actually sell.</em>","سيستمز <em>بتبيع فعلاً.</em>")}{services_grid(items, co)}</div></section>'
    blocks = [('browser', 'Website', 'موقع'), ('phone', 'App', 'تطبيق'), ('chip', 'ERP', 'ERP'), ('chat', 'Chatbot', 'شات بوت'), ('gears', 'Automation', 'أتمتة'), ('chart', 'Dashboard', 'داشبورد')]
    bl = ''.join(f'<div class="blk" style="--d:{i*.12:.2f}s;--r:{(-6,5,-4,6,-5,4)[i]}deg;--r2:{(-1.5,1,-1,1.5,-1,1)[i]}deg"><img src="{V}03-worlds/tech/stack/tech-stack-{k}-L.webp" alt=""><b data-en="{e}" data-ar="{ar}">{ar}</b></div>' for i, (k, e, ar) in enumerate(blocks))
    h += f'<section class="sec alt" id="stack"><div class="wrap">{head_block(("The stack","الستاك"),"Block by block. <em>Built to last.</em>","حتة حتة. <em>متبني يدوم.</em>")}<div class="stackw">{bl}</div></div></section>'
    h += inter(co, 1, 'Ship it. <em>Then keep shipping.</em>', 'اطلقه. <em>وكمّل تطوّر.</em>')
    h += pendulum([['Need a website?', 'محتاج موقع؟'], ['Need an app?', 'محتاج تطبيق؟'], ['Need an ERP?', 'محتاج ERP؟'], ['Need a chatbot?', 'محتاج شات بوت؟'], ['Need an AI assistant?', 'محتاج مساعد AI؟'], ['Need a dashboard?', 'محتاج داشبورد؟']],
                  ['We got you.', 'إحنا معاك.'], [('#contact', 'Website', 'موقع'), ('#contact', 'App', 'تطبيق'), ('#contact', 'ERP', 'ERP'), ('#contact', 'Chatbot', 'شات بوت'), ('#contact', 'AI', 'AI')], ('WHAT DO YOU NEED?', 'محتاج إيه؟'))
    cc = f'<div class="stage bg" style="background:#0B0F14">' + stage_layers('03-worlds/tech/circuit-city', ['tech-circuit-city-background'], ) .replace('class="ly"', 'class="ly base"') if False else ''
    tr = ''.join(f'<a class="wc rv" href="{href}" target="_blank" rel="noopener" style="--d:{i*.06:.2f}s"><div class="bro"><div class="bb"><i></i><i></i><i></i><u>{dom}</u></div><img src="/{img}" alt="{a(nm)} screenshot" loading="lazy"></div><div class="wt"><h3>{nm}</h3><p>{sub}</p></div></a>' for i, (href, dom, img, nm, sub) in enumerate(TRAIL))
    h += f'<section class="sec" id="platforms"><div class="wrap">{head_block(("Built by us","اللي بنيناه"),"Platforms <em>in the wild.</em>","منصات <em>شغالة فعلاً.</em>")}<div class="cg3">{tr}</div></div></section>'
    ck = ['Domain + SSL', 'Speed & SEO check', 'Mobile + RTL test', 'Payments & forms', 'Backups on', 'Go live']
    ca = ['الدومين وSSL', 'فحص السرعة وSEO', 'اختبار الموبايل وRTL', 'الدفع والفورمز', 'النسخ الاحتياطي', 'إطلاق']
    cl = ''.join(f'<li data-en="{e}" data-ar="{ar}">{ar}</li>' for e, ar in zip(ck, ca))
    h += f'''<section class="sec dk" id="launch"><div class="wrap">{head_block(("Launch checklist","قايمة الإطلاق"),"Nothing ships <em>unchecked.</em>","مفيش حاجة بتطلع <em>من غير فحص.</em>")}
<div class="lchk"><ul>{cl}</ul><div class="rk"><img src="{V}03-worlds/tech/launch/tech-launch-rocket-L.webp" alt="" loading="lazy"></div></div></div></section>'''
    h += f'<section class="sec" id="process"><div class="wrap">{head_block(("How we build","طريقتنا"),"From idea <em>to live.</em>","من الفكرة <em>للإطلاق.</em>")}' + process(co, [
        ('Week 1', 'Discover', 'اكتشف', 'Goals, users, scope — a clear brief before a single line of code.', 'أهداف ومستخدمين ونطاق — بريف واضح قبل أول سطر كود.'),
        ('Weeks 2–3', 'Design', 'صمّم', 'Wireframes, UI and flows you approve first.', 'رسمات وتصميم وتدفقات بتوافق عليها الأول.'),
        ('Weeks 4–7', 'Build', 'ابني', 'Sprints with weekly demos. You see it grow.', 'سبرنتات وديمو أسبوعي. بتشوفه وهو بيكبر.'),
        ('Launch +', 'Launch & support', 'أطلق وادعم', 'Go live, monitor, fix, improve — we stay on call.', 'إطلاق ومراقبة وتحسين — وإحنا معاك.')]) + '</div></section>'
    h += faq([('What do you build?', 'بتبنوا إيه؟', 'Bilingual websites and stores, mobile apps, ERP systems, chatbots and AI assistants.', 'مواقع ومتاجر بلغتين وتطبيقات موبايل وسيستم ERP وشات بوت ومساعدين ذكاء اصطناعي.'),
              ('How long does a website take?', 'الموقع بياخد قد إيه؟', 'Most business sites go live in 3–6 weeks, depending on scope.', 'أغلب مواقع الشركات بتطلع في ٣–٦ أسابيع حسب النطاق.'),
              ('Do you support the system after launch?', 'بتدعموا السيستم بعد الإطلاق؟', 'Yes — hosting, monitoring, fixes and improvements are part of how we work.', 'أيوه — الاستضافة والمراقبة والإصلاح والتحسين جزء من شغلنا.'),
              ('Can you also market it?', 'ينفع تسوّقوه كمان؟', 'Yes. Floor 1 is VIVIT-MARKETING — same group, same team spirit.', 'أيوه. الدور الأول VIVIT-MARKETING — نفس المجموعة.')])
    h += contact(co, 'Start your <em>project.</em>', 'ابدأ <em>مشروعك.</em>', f'{V}06-experience/tech/closing/tech-closing-L.webp', ['Technology', 'Marketing', 'Hospitality', 'Not sure yet'])
    h += '</main>' + floors(co) + foot() + tail(co)
    open('tech.html', 'w').write(h)

# ================================================================== HOSPITALITY
UNIT_PHOTOS = [('entrance', 'Entrance', 'المدخل'), ('dining', 'Dining', 'السفرة'), ('livingwide', 'Living', 'الصالة'), ('balconywin', 'Nile view', 'إطلالة النيل'), ('bedroom', 'Bedroom', 'أوضة النوم'), ('hall', 'Hallway', 'الطرقة')]
def build_hosp():
    co = 'hosp'
    h = head(co, 'VIVIT-HOSPITALITY | Hotel unit, apartment & villa management in Egypt',
             'VIVIT-HOSPITALITY — we manage short-stay apartments and villas: guests, cleaning, pricing, reviews and reports. You enjoy the income.', URL[co])
    h += nav(co, [('stay', 'The stay', 'الإقامة'), ('handle', 'We handle', 'بنتولّى'), ('units', 'Units', 'وحدات'), ('process', 'Process', 'طريقتنا'), ('faq', 'FAQ', 'أسئلة')])
    h += rails(co) + '<main id="main">'
    h += hero(co, 'We manage the stay. <em>You enjoy the income.</em>', 'إحنا بنـدير الإقامة. <em>وإنت بتاخد العائد.</em>',
              'Guests, cleaning, pricing, reviews and reports for your apartments and villas — handled end to end.',
              'ضيوف ونضافة وتسعير وتقييمات وتقارير لشققك وفيلاتك — من الأول للآخر.',
              [('Guests', 'ضيوف'), ('Cleaning', 'نضافة'), ('Pricing', 'تسعير'), ('Reports', 'تقارير')],
              ('Manage my unit', 'دير وحدتي'), ('See the units', 'شوف الوحدات', '#units'), ('Floor 3 · Hospitality', 'الدور ٣ · ضيافة'))
    h += marquee(['WELCOME', 'KEYS', 'CLEAN', 'PRICING', 'REVIEWS', 'REPORTS', 'FIVE STARS'])
    h += seq_scene('door', ('THE KEY', 'المفتاح'), [f'02-heroes/hosp/door/hosp-door-state-0{i}-L.webp' for i in range(1, 9)],
                   [('Arrive', 'وصول'), ('The key', 'المفتاح'), ('Turns', 'بيلف'), ('Opens', 'بيفتح'), ('Welcome', 'أهلاً بيك')], '#F7F1E6', 340)
    # dollhouse with real unit photos behind the building openings
    DW, DH = 1920, 1080
    ops = [(277, 175), (987, 175), (277, 365), (987, 365), (277, 554), (987, 554)]
    rooms = ''
    for i, (x, y) in enumerate(ops):
        k, e, ar = UNIT_PHOTOS[i]
        rooms += f'<div class="rm" tabindex="0" role="button" data-big="{V}units/{k}-1600.webp" style="left:{x/DW*100:.3f}%;top:{y/DH*100:.3f}%;width:{652/DW*100:.3f}%;height:{169/DH*100:.3f}%"><img src="{V}units/{k}-800.webp" alt="{e}" loading="lazy"><span data-en="{e}" data-ar="{ar}">{ar}</span></div>'
    r = M['03-worlds/hosp/dollhouse/hosp-dollhouse-building-L.png']
    bd = f'<div class="bd"><img style="position:absolute;left:{r["x"]/DW*100:.3f}%;top:{r["y"]/DH*100:.3f}%;width:{r["width"]/DW*100:.3f}%;height:{r["height"]/DH*100:.3f}%" src="{V}03-worlds/hosp/dollhouse/hosp-dollhouse-building-L.webp" alt="" loading="lazy"></div>'
    h += f'<section class="sec" id="stay"><div class="wrap">{head_block(("Inside a managed stay","جوّه إقامة مُدارة"),"Every room, <em>looked after.</em>","كل أوضة، <em>في إيد أمينة.</em>")}<div class="dh rv">{rooms}{bd}</div><p class="lede" style="margin-inline:auto;text-align:center" data-en="Tap a room — real photos from a unit we operate." data-ar="اضغط على أوضة — صور حقيقية من وحدة بنديرها.">اضغط على أوضة — صور حقيقية من وحدة بنديرها.</p></div></section>'
    # key rack
    tags = [('01-bed', 'Beds & linens', 'سراير وفرش'), ('02-towels', 'Towels', 'مناشف'), ('03-clean', 'Cleaning', 'نضافة'), ('04-key', 'Key handover', 'تسليم المفتاح'), ('05-camera', 'Photos & listing', 'صور وإعلان'), ('06-pricing', 'Smart pricing', 'تسعير ذكي'), ('07-support', 'Guest support', 'دعم الضيوف'), ('08-report', 'Owner reports', 'تقارير المالك')]
    kr = '<div class="stage"><div class="krack" style="position:absolute;inset:0">'
    kr = '<div class="krack"><div class="stage">' + stage_layers('03-worlds/hosp/key-rack', ['hosp-key-rack-rack'] + [f'hosp-key-rack-tag-{t}' for t, _, _ in tags]).replace('<div class="ly" style="', '<div class="ly" style="', 1)
    kr = re.sub(r'(<div class=")ly(" style="[^"]*">)(<img data-src="[^"]*tag-)', lambda m: m.group(1) + 'ly tag' + m.group(2) + m.group(3), kr)
    kr = re.sub(r'class="ly tag"', lambda m: f'class="ly tag" ', kr)
    lst = ''.join(f'<li data-en="{e}" data-ar="{ar}">{ar}</li>' for _, e, ar in tags)
    h += f'<section class="sec alt" id="handle"><div class="wrap">{head_block(("What we handle","اللي بنتولّاه"),"Eight keys. <em>One hand.</em>","٨ مفاتيح. <em>إيد واحدة.</em>")}{kr}</div></div><ul style="max-width:900px;margin:30px auto 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;list-style:none;font-weight:800">{lst}</ul></div></section>'
    h += inter(co, 1, 'Five stars <em>start at the door.</em>', 'الخمس نجوم <em>بتبدأ من الباب.</em>')
    h += pendulum([['Need guests?', 'محتاج ضيوف؟'], ['Need clean units?', 'محتاج وحدات نضيفة؟'], ['Need pricing?', 'محتاج تسعير؟'], ['Need reviews?', 'محتاج تقييمات؟'], ['Need reports?', 'محتاج تقارير؟'], ['Need peace of mind?', 'محتاج راحة بال؟']],
                  ['We got you.', 'إحنا معاك.'], [('#contact', 'Guests', 'ضيوف'), ('#contact', 'Cleaning', 'نضافة'), ('#contact', 'Pricing', 'تسعير'), ('#contact', 'Reviews', 'تقييمات'), ('#contact', 'Reports', 'تقارير')], ('WHAT DO YOU NEED?', 'محتاج إيه؟'))
    items = [(f'{V}05-brand/hosp/icons/hosp-icon-section-0{i}-{n}.webp', e, ar, de, da) for i, n, e, ar, de, da in [
        (1, 'key', 'Unit management', 'إدارة الوحدات', 'Your unit run like a small hotel.', 'وحدتك متدارة زي فندق صغير.'),
        (2, 'bed', 'Housekeeping', 'نضافة وفرش', 'Fresh linens and spotless units every stay.', 'فرش نضيف ووحدة مترتبة مع كل إقامة.'),
        (3, 'door', 'Check-in & out', 'استقبال وتسليم', 'Smooth arrivals and departures, day or night.', 'وصول ومغادرة سلسين، نهار أو ليل.'),
        (4, 'suitcase', 'Bookings', 'حجوزات', 'Listings, calendars and pricing kept sharp.', 'إعلانات وتقويم وتسعير دايماً محدّثين.'),
        (5, 'bell', 'Guest experience', 'تجربة الضيف', 'Fast replies and reviews that sell your unit.', 'ردود سريعة وتقييمات بتبيع وحدتك.'),
        (6, 'house', 'Owner reports', 'تقارير المالك', 'Income, costs and occupancy — clear, monthly.', 'دخل ومصروفات وإشغال — واضحة كل شهر.')]]
    h += f'<section class="sec" id="services"><div class="wrap">{head_block(("Services","الخدمات"),"Hotel standards. <em>Home warmth.</em>","مستوى فندق. <em>ودفا بيت.</em>")}{services_grid(items, co)}</div></section>'
    # units
    uc = ''.join(f'<a class="ab rv" href="{href}" target="_blank" rel="noopener" style="--d:{i*.08:.2f}s"><div class="sc"><b>{sc}</b><span>{rv}</span></div><h3>{t}</h3><p>{d}</p><em>{em}</em><span class="go">Airbnb ↗</span></a>' for i, (href, sc, rv, t, d, em) in enumerate(UNITS))
    gal = ''.join(f'<img src="{V}units/{k}-800.webp" data-big="{V}units/{k}-1600.webp" alt="{e}" loading="lazy">' for k, e, ar in [('livingwide', 'Living room', ''), ('sofa', 'Lounge', ''), ('dining', 'Dining', ''), ('openplan', 'Open plan', ''), ('mirror', 'Entrance', ''), ('balcony', 'Balcony', ''), ('nile', 'Nile', ''), ('tvwall', 'TV wall', '')])
    hb = f'<div class="wc rv" style="margin-top:22px"><div class="wt"><span class="ck">HOOSBEE · SAAS</span><h3>HOOSBEE</h3><p data-en="A web app for managing short-stay apartments and expenses — built with 5K, marketed by VIVIT. Launching soon." data-ar="ويب آب لإدارة الشقق قصيرة الإقامة والمصروفات — بنته 5K وبيسوّقه VIVIT. الإطلاق قريباً.">ويب آب لإدارة الشقق قصيرة الإقامة والمصروفات — بنته 5K وبيسوّقه VIVIT. الإطلاق قريباً.</p></div></div>'
    h += f'<section class="sec alt" id="units"><div class="wrap">{head_block(("Units we operate","وحدات بندير فيها"),"Real units. <em>Real reviews.</em>","وحدات حقيقية. <em>تقييمات حقيقية.</em>")}<div class="cg3">{uc}</div><div class="ugal">{gal}</div>{hb}</div></section>'
    # service bell
    sb = stage_layers('03-worlds/hosp/service-bell', ['hosp-service-bell-bell', 'hosp-service-bell-review', 'hosp-service-bell-star'])
    h += f'<section class="sec" id="reviews"><div class="wrap">{head_block(("Guest love","حب الضيوف"),"Ring the bell. <em>Read the stars.</em>","رنّ الجرس. <em>واقرا النجوم.</em>")}<div class="stage">{sb}</div></div></section>'
    h += f'<section class="sec" id="process"><div class="wrap">{head_block(("How we start","طريقتنا"),"From your keys <em>to your income.</em>","من مفاتيحك <em>لعائدك.</em>")}' + process(co, [
        ('Day 1', 'Onboard', 'ابدأ', 'We visit, check the unit and agree the standards.', 'بنزور الوحدة ونتفق على المستوى.'),
        ('Week 1', 'Prepare & list', 'جهّز وانشر', 'Photos, listing, pricing and house rules ready.', 'صور وإعلان وتسعير وقواعد البيت جاهزين.'),
        ('Every stay', 'Host', 'استضيف', 'Guests, cleaning and support handled around the clock.', 'ضيوف ونضافة ودعم على مدار الساعة.'),
        ('Monthly', 'Report & grow', 'قرّر وكبّر', 'A clear report and what we will improve next.', 'تقرير واضح وإيه اللي هنحسّنه بعد كده.')]) + '</div></section>'
    h += faq([('What does VIVIT-HOSPITALITY manage?', 'VIVIT-HOSPITALITY بتدير إيه؟', 'Short-stay apartments, hotel units and villas — guests, cleaning, pricing, reviews and reports.', 'شقق إقامة قصيرة ووحدات فندقية وفيلات — ضيوف ونضافة وتسعير وتقييمات وتقارير.'),
              ('Where do you operate?', 'بتشتغلوا فين؟', 'Cairo and Giza today, including Nile-view and New Cairo units.', 'القاهرة والجيزة حالياً، منها وحدات على النيل وفي القاهرة الجديدة.'),
              ('Do I stay in control of my unit?', 'هفضل متحكم في وحدتي؟', 'Always. You get clear reports and approve what matters.', 'دايماً. بتاخد تقارير واضحة وبتوافق على المهم.'),
              ('What is HoosBee?', 'يعني إيه HoosBee؟', 'A web app to manage short-stay apartments and expenses — launching soon.', 'ويب آب لإدارة الشقق قصيرة الإقامة والمصروفات — الإطلاق قريباً.')])
    h += contact(co, 'Hand us <em>the keys.</em>', 'سلّمنا <em>المفاتيح.</em>', f'{V}06-experience/hosp/closing/hosp-closing-L.webp', ['Hospitality', 'Marketing', 'Technology', 'Not sure yet'])
    h += '<div class="lb" id="lb"><button aria-label="Close">×</button><img alt=""></div></main>' + floors(co) + foot() + tail(co)
    open('hospitality.html', 'w').write(h)

build_lobby(); build_mkt(); build_tech(); build_hosp()
print('built', len(SVC), 'services', len(TRAIL), 'trail', len(UNITS), 'units', len(res_cards), 'res', len(PROC), 'proc', len(FAQP), 'faq')
