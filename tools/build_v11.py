#!/usr/bin/env python3
"""VIVIT v11 builder — built from the approved UI Design Pack V1 (65 screens). Run from repo root: python3 tools/build_v11.py"""
import re, json, os, html as H

SZ = json.load(open('assets/p/sizes.json'))
hasv = lambda n: os.path.exists(f'assets/vid/{n}.mp4')
BX = json.load(open('tools/hosp24_boxes.json'))
PART = lambda n: open(f'tools/parts/{n}.html').read()
WA = 'https://wa.me/201156802222'
a = lambda s: H.escape(s, quote=True)
V = 'v=11'

def I(i, cls='', alt='', eager=False, extra=''):
    w, h = SZ[i]
    c = f' class="{cls}"' if cls else ''
    ld = 'eager" fetchpriority="high' if eager else 'lazy'
    return f'<img{c} src="/assets/p/{i}.webp" width="{w}" height="{h}" alt="{a(alt)}" loading="{ld}" decoding="async"{extra}>'

def tx(tag, en, ar, cls='', attrs=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c} data-en="{a(en)}" data-ar="{a(ar)}" {attrs}>{ar}</{tag}>'
def sp(en, ar): return f'<span data-en="{a(en)}" data-ar="{a(ar)}">{ar}</span>'
def hh(tag, cls, en, ar, attrs=''): return f'<{tag} class="h {cls}" data-en="{a(en)}" data-ar="{a(ar)}" {attrs}>{ar}</{tag}>'

CO = {'mkt': dict(name='VIVIT-MARKETING', logo='lockup-mkt.png', url='/vivit-marketing', theme='#A71A25', p='MKT', ar='تسويق'),
      'tech': dict(name='VIVIT-TECHNOLOGY', logo='lockup-tech.png', url='/tech', theme='#0B0F14', p='TECH', ar='تكنولوجيا'),
      'hosp': dict(name='VIVIT-HOSPITALITY', logo='lockup-hosp.png', url='/hospitality', theme='#B8832E', p='HOSP', ar='ضيافة'),
      'lobby': dict(name='VIVIT Group', logo='lockup-mkt.png', url='/', theme='#7A1420', p='LOBBY', ar=''),
      'plain': dict(name='VIVIT Group', logo='lockup-mkt.png', url='/', theme='#A71A25', p='MKT', ar='')}

def head(co, title, desc, url=None, noindex=False, og='MKT-01-16x9'):
    c = CO[co]; url = url or c['url']
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Vivit Group", "url": "https://www.vivit-group.com/", "email": "info@vivit-group.com", "telephone": "+201156802222",
          "sameAs": ["https://www.instagram.com/vivit.marketing", "https://www.behance.net/vivitgroup"],
          "address": {"@type": "PostalAddress", "streetAddress": "Westgate Business Hub, Westgate Mall CI-316", "addressLocality": "6th of October City", "addressCountry": "EG"}}
    rb = '<meta name="robots" content="noindex,follow">' if noindex else ''
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{a(title)}</title><meta name="description" content="{a(desc)}">{rb}
<link rel="canonical" href="https://www.vivit-group.com{url}"><meta name="theme-color" content="{c['theme']}">
<meta property="og:title" content="{a(title)}"><meta property="og:description" content="{a(desc)}"><meta property="og:type" content="website">
<meta property="og:image" content="https://www.vivit-group.com/assets/p/{og}.webp"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml"><link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/assets/fonts/cairo-arabic-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/v11.css?{V}">
<script type="application/ld+json">{json.dumps(ld)}</script></head><body data-co="{co}">
<div id="curtain" aria-hidden="true"><img src="/assets/img/vivit-mark.png" width="90" height="90" alt=""></div><div id="arrive" aria-hidden="true"></div>'''

LW = {'lockup-mkt.png': 254, 'lockup-tech.png': 248, 'lockup-hosp.png': 235}
FLOORS = [('hosp', 3, 'HOSPITALITY', 'ضيافة'), ('tech', 2, 'TECHNOLOGY', 'تكنولوجيا'), ('mkt', 1, 'MARKETING', 'تسويق')]

def nav(co, links, logo=None):
    ls = ''.join(f'<a href="{h}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</a>' for h, e, ar in links)
    lp = f'<a href="/" data-go="lobby"><span data-en="Lobby" data-ar="اللوبي">اللوبي</span><b>↑</b></a>' + ''.join(f'<a href="{CO[c]["url"]}" data-go="{c}"><span>{nm}</span><b>{n}</b></a>' for c, n, nm, _ in FLOORS)
    mn = ''.join(f'<a href="{h}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</a>' for h, e, ar in links)
    mf = f'<a href="/" data-go="lobby"><span data-en="Lobby" data-ar="اللوبي">اللوبي</span><b>↑</b></a>' + ''.join(f'<a href="{CO[c]["url"]}" data-go="{c}"><span>{nm}</span><b>{n}</b></a>' for c, n, nm, _ in FLOORS)
    lg = logo or CO[co]['logo']; nm = CO[co]['name']
    return f'''<div class="prog" id="prog"></div><header class="nav"><div class="nw">
<a class="logo" href="{CO[co]['url']}" aria-label="{nm}"><img src="/assets/img/{lg}" width="{LW[lg]}" height="40" alt="{nm}"></a>
<nav class="links" aria-label="Main">{ls}</nav>
<div class="ctl"><button class="lang" aria-label="Language">EN</button>
<div class="lmenu"><button class="lbtn" aria-expanded="false" aria-haspopup="true">{sp("Lobby ···","اللوبي ···")}</button><div class="lpop">{lp}</div></div>
<a class="btn sm talk" href="/contact">{sp("Let's talk","خلينا نتكلم")}</a>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button></div></div></header>
<div class="mnav" id="mnav"><h3 data-en="Menu" data-ar="القائمة">القائمة</h3>{mn}{mf}</div>'''

def stick(label=("Let's talk", "خلينا نتكلم"), href='/contact'):
    return f'<div class="stk"><a class="btn alt" href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a class="btn" href="{href}">{sp(*label)}</a></div><div class="lb" id="lb"><button aria-label="Close">×</button><img alt=""></div>'

def eyebrow(t): return f'<span class="eyebrow">{t}</span>'
def head_block(eb, en, ar, cls=''):
    return f'<div class="head rv {cls}">{eyebrow(eb)}{hh("h2","h2",en,ar)}</div>'

def hero(co, kick, h_en, h_ar, lede, chips, cta1, cta2):
    p = CO[co]['p']
    ch = ''.join(f'<span data-en="{a(e)}" data-ar="{a(ar)}">{ar}</span>' for e, ar in chips)
    return f'''<main id="top"><section class="hero"><div class="tx">{tx('span', kick[0], kick[1], 'kick')}<h1 class="h h1" data-en="{a(h_en)}" data-ar="{a(h_ar)}">{h_ar}</h1>
{tx('p', lede[0], lede[1])}<div class="cta"><a class="btn" href="/contact">{sp(*cta1)}</a><a class="btn alt" href="{cta2[2]}">{sp(cta2[0], cta2[1])}</a></div><div class="chips">{ch}</div></div>
<div class="pic">{I(p + '-01-16x9', '', '', True)}</div></section>'''

def strip_stm(co, big, lede):
    p = CO[co]['p']
    lines = ''.join(f'<span>{l}</span>' for l in big)
    return f'''<div class="strip" aria-hidden="true">{I(p + '-10', '', '')}</div>
<section class="sec"><div class="wrap stm"><div class="big rv" aria-label="{a(' '.join(big))}">{lines}</div>{tx('p', lede[0], lede[1], 'rv')}</div></section>'''

def services(co, items, chips, img, first=8, h=('What we do', 'Services that <em>move the needle.</em>', 'خدمات <em>بتفرّق.</em>')):
    ch = ''.join(f'<button class="fchip{" on" if k == 0 else ""}" data-f="{f}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</button>' for k, (f, e, ar) in enumerate(chips))
    cards = ''
    for k, (i, st, e, ar, de, da) in enumerate(items):
        more = ' data-more="1" hidden' if k >= first else ''
        cards += f'<a class="sc rv" href="/contact" data-st="{st}" data-name="{a(e)}"{more}><div class="im">{img(i)}<em class="no">{i}</em></div><div class="bd"><h3 data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h3><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p></div></a>'
    mb = f'<div class="more"><button class="btn alt" id="moresv" data-en="All {len(items)} services" data-ar="كل الخدمات ({len(items)})">كل الخدمات ({len(items)})</button></div>' if len(items) > first else ''
    return f'<section class="sec" id="services"><div class="wrap">{head_block(h[0], h[1], h[2])}<div class="frow">{ch}</div><div class="sgrid">{cards}</div>{mb}</div></section>'

def stats(items):
    c = ''.join(f'<div class="stat"><div class="n" data-count="{n}" data-dec="{d}" data-pre="{pre}" data-suf="{suf}">{pre}{n}{suf}</div><div class="l" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</div></div>' if isinstance(n, (int, float)) else
                f'<div class="stat"><div class="n">{n}</div><div class="l" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</div></div>' for (n, d, pre, suf, e, ar) in items)
    return f'<div class="stats rv">{c}</div>'

def flap(rows):
    out = ''
    for r, t in enumerate(rows):
        t = t.upper().center(13)[:13]
        out += '<div class="row">' + ''.join(f'<i style="--d:{(r*13+c)*.02:.2f}s">{a(ch) if ch != " " else "&nbsp;"}</i>' for c, ch in enumerate(t)) + '</div>'
    return f'<div class="flap rv" role="img" aria-label="{a(" · ".join(r.strip() for r in rows))}">{out}</div>'

RES = PART('results')
TMS = re.findall(r'<blockquote[^>]*><p data-en="([^"]*)" data-ar="([^"]*)">[^<]*</p><cite>([^<]*)</cite>', RES)
TRAIL = re.findall(r'<a class="rc" href="([^"]+)"[^>]*><div class="bro "><div class="bb"><i></i><i></i><i></i><u>([^<]*)</u></div><img src="([^"]+)" alt="[^"]*" loading="lazy"></div><div class="rt"><b>([^<]*)</b><span>([^<]*)</span>', PART('tech'))
UNITS = re.findall(r'<a class="ab rv" href="([^"]+)"[^>]*><div class="sc"><b>([^<]*)</b><span>([^<]*)</span></div><h3>([^<]*)</h3><p>([^<]*)</p><em>([^<]*)</em>', PART('hospitality'))

def tms_html():
    if not TMS: return ''
    c = ''.join(f'<blockquote class="rv" style="--d:{i*.07:.2f}s"><p data-en="{e}" data-ar="{ar}">{ar}</p><cite>{ci.replace("New Home Benz", "NHB")}</cite></blockquote>' for i, (e, ar, ci) in enumerate(TMS))
    return f'<div class="tms">{c}</div>'

def work(items, img):
    c = ''.join(f'<div class="wt rv" style="--d:{k*.06:.2f}s">{img(i)}<div class="bd"><h3 data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h3><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p></div></div>' for k, (i, e, ar, de, da) in enumerate(items))
    return f'<div class="wtl">{c}</div>'

def process(steps, ids):
    li = ''.join(f'<li class="rv" style="--d:{k*.07:.2f}s">{I(ids[k], "", "")}<div class="tb"><span class="st">STEP 0{k+1}</span><h3 data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h3><span class="tm" data-en="{a(tm)}" data-ar="{a(tm_ar)}">{tm_ar}</span><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p></div></li>' for k, (tm, tm_ar, e, ar, de, da) in enumerate(steps))
    return f'<ol class="proc">{li}</ol>'

def closing(co, en, ar, pic_id, sub=None):
    p = CO[co]['p']
    return f'<section class="close"><div class="cp">{hh("h2","",en,ar)}</div><div class="ci">{I(pic_id, "", "")}</div></section>'

def faq_contact(co, faq_items, h_en, h_ar, opts, pic):
    fl = ''.join(f'<details class="rv"><summary data-en="{a(qe)}" data-ar="{a(qa)}">{qa}</summary><p data-en="{a(ae)}" data-ar="{a(aa)}">{aa}</p></details>' for qe, qa, ae, aa in faq_items)
    o = ''.join(f'<option value="{a(e)}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</option>' for e, ar in opts)
    return f'''<section class="sec" id="contact"><div class="wrap fc"><div>{head_block("FAQ & Contact", "Questions, <em>answered.</em>", "أسئلة، <em>وإجابات.</em>")}<div class="fl">{fl}</div><div class="fimg rv">{I(pic, "", "")}</div></div>
<div class="form rv">{hh("h3","h3","Let's talk","خلينا نتكلم")}<form id="cf" class="cf"><input name="n" required autocomplete="name" data-ph-en="Name" data-ph-ar="الاسم" placeholder="الاسم"><input name="c" autocomplete="organization" data-ph-en="Company" data-ph-ar="الشركة" placeholder="الشركة">
<select name="s" aria-label="Service">{o}</select><textarea name="m" rows="4" data-ph-en="What do you need?" data-ph-ar="محتاج إيه؟" placeholder="محتاج إيه؟"></textarea><button class="btn" type="submit">{sp("Send on WhatsApp","ابعت على واتساب")}</button></form>
<p class="addr">West Gate Mall, CI-316, 6th of October City<br><a href="mailto:info@vivit-group.com">info@vivit-group.com</a> · <a href="{WA}" target="_blank" rel="noopener">+20 115 680 2222</a></p></div></div></section>'''

def floors(here):
    items = ''.join(f'<a class="fb{" here" if c == here else ""}" href="{CO[c]["url"]}" data-go="{c}"><span>{nm}<small data-en="{ar_en[c]}" data-ar="{ar}">{ar}</small></span><span class="num">{n}</span></a>' for c, n, nm, ar in FLOORS for ar_en in [{'hosp': 'Hospitality', 'tech': 'Technology', 'mkt': 'Marketing'}])
    return f'''<section class="floors"><div class="wrap">{eyebrow("VIVIT GROUP")}{hh('h2','h2','Other floors','أدوار تانية')}<div class="flrs">{items}</div>
<p class="back"><a class="btn alt" href="/" data-go="lobby">{sp("↑ Back to the lobby","↑ ارجع للّوبي")}</a></p>
<div class="foot"><span>© VIVIT Group · {sp("All rights reserved","جميع الحقوق محفوظة")}</span><span><a href="/privacy">{sp("Privacy","الخصوصية")}</a> · <a href="/contact">{sp("Contact","تواصل")}</a></span></div></div></section>'''

def tail(): return f'</main><script src="/assets/v11.js?{V}" defer></script></body></html>'

NAVL = lambda extra: [('#top', 'Home', 'الرئيسية'), ('#services', 'Services', 'خدماتنا'), extra, ('/about', 'About the group', 'عن المجموعة'), ('/contact', 'Contact', 'تواصل')]

# ================================================================== LOBBY
def build_lobby():
    h = head('lobby', 'VIVIT Group | Marketing, Technology & Hospitality — Egypt', 'VIVIT Group — three floors, one group: VIVIT-MARKETING, VIVIT-TECHNOLOGY and VIVIT-HOSPITALITY. Take the elevator.', og='LOBBY-01-16x9')
    names = {'hosp': 'HOSPITALITY', 'tech': 'TECHNOLOGY', 'mkt': 'MARKETING'}
    bts = ''.join(f'<button class="bt" data-co="{c}" aria-label="Floor {n} — {names[c]}"><span>{names[c]}</span></button>' for c, n in (('hosp', 3), ('tech', 2), ('mkt', 1)))
    ride = all(hasv(f'VID-0{k}-16x9') and hasv(f'VID-0{k}-9x16') for k in (3, 4, 5))
    intro = f'<div id="intro"><video src="/assets/vid/VID-02.mp4" poster="/assets/p/LOBBY-01-9x16.webp" muted playsinline preload="auto"></video><button class="skipi" data-en="Skip ›" data-ar="‹ تخطّي">‹ تخطّي</button></div>' if hasv('VID-02') else ''
    h += f'''<main class="lobby" id="top"{' data-ride="1"' if ride else ''}><picture class="wall"><source media="(max-width:760px)" srcset="/assets/p/LOBBY-01-9x16.webp"><img src="/assets/p/LOBBY-01-16x9.webp" width="1600" height="900" alt="" fetchpriority="high"></picture>
<div class="top"><img src="/assets/img/lockup-mkt.png" width="254" height="40" alt="VIVIT Group"><button class="lang">EN</button></div>
<div class="say">{hh('h1','h','Three floors. <em>One group.</em>','تلات أدوار. <em>مجموعة واحدة.</em>')}{tx('p','Marketing, technology and hospitality under one roof. Press a floor.','تسويق وتكنولوجيا وضيافة تحت سقف واحد. اضغط على الدور.')}
<div class="skip"><a id="cont" hidden href="#"><span data-en="Continue to" data-ar="كمّل على">كمّل على</span> <b></b></a><a href="/hospitality" data-go="hosp">Hospitality</a><a href="/tech" data-go="tech">Technology</a><a href="/vivit-marketing" data-go="mkt">Marketing</a></div></div>
<div class="panel" role="group" aria-label="Elevator floors">{I('LOBBY-02','on','',True,' data-s="off"')}{I('LOBBY-03','','',False,' data-s="hosp"')}{I('LOBBY-04','','',False,' data-s="tech"')}{I('LOBBY-05','','',False,' data-s="mkt"')}
<div class="lcd" aria-live="polite">طالع؟</div>{bts}</div>
<div class="hint" data-en="Press 1, 2 or 3" data-ar="اضغط ١ أو ٢ أو ٣">اضغط ١ أو ٢ أو ٣</div><div id="ride"></div>{intro}</main>
<div class="sr"><h2>VIVIT Group</h2><p>VIVIT Group is an Egyptian group of three divisions: VIVIT-MARKETING (strategy, content, performance, production, SEO/GEO/AEO), VIVIT-TECHNOLOGY (websites, apps, ERP, chatbots, AI assistants) and VIVIT-HOSPITALITY (management of hotel units, apartments and villas). Office: West Gate Mall, 6th of October City, Egypt.</p><a href="/vivit-marketing">VIVIT Marketing</a><a href="/tech">VIVIT Technology</a><a href="/hospitality">VIVIT Hospitality</a><a href="/about">About</a><a href="/contact">Contact</a></div>
<script src="/assets/v11.js?{V}" defer></script></body></html>'''
    open('index.html', 'w').write(h)

# ================================================================== MARKETING
SERV = [
 ('01', 'strat', 'Marketing strategy', 'استراتيجية تسويق', 'Who to win, where, and why you.', 'قبل التنفيذ، نحدد اتجاه البراند.'),
 ('02', 'strat', 'Marketing plan', 'خطة تسويق', 'Channels, budget and a calendar you can follow.', 'أولويات واضحة وخطة للتنفيذ.'),
 ('03', 'content', 'Content strategy', 'استراتيجية محتوى', 'The voice and pillars your brand keeps.', 'رسالة مناسبة للناس اللي بتكلمهم.'),
 ('04', 'content', 'Content plan', 'خطة محتوى', 'Every post planned, written and scheduled.', 'أفكار وجداول جاهزة للنشر.'),
 ('05', 'perf', 'Performance ads', 'إعلانات أداء', 'Meta, Google, TikTok — measured on sales.', 'إعلانات بأهداف قابلة للقياس.'),
 ('06', 'prod', 'Videography', 'إنتاج فيديو', 'Reels and films shot and edited in-house.', 'من الفكرة للتصوير والمونتاج.'),
 ('07', 'content', 'PR & media', 'علاقات عامة', 'Press coverage and the right voices.', 'نوصّل رسالتك للمكان المناسب.'),
 ('08', 'prod', 'Events', 'فعاليات', 'Launches and events people remember.', 'تجارب تجمع الناس بالبراند.'),
 ('09', 'prod', 'Media production', 'إنتاج إعلامي', 'TV, digital and outdoor production.', 'إنتاج تلفزيوني ورقمي وإعلانات طرق.'),
 ('10', 'prod', 'Activations', 'أكتفيشنز', 'Clubs, gatherings and live brand moments.', 'نوادي وتجمعات ولحظات براند حيّة.'),
 ('11', 'prod', 'Booths', 'بوثات', 'Booth design and build, start to finish.', 'تصميم وتنفيذ بوثات من الأول للآخر.'),
 ('12', 'perf', 'SEO', 'SEO', 'Be found on Google when it counts.', 'تظهر على جوجل وقت ما يهم.'),
 ('13', 'perf', 'GEO', 'GEO', 'Show up inside AI answers.', 'تظهر جوه إجابات الذكاء الاصطناعي.'),
 ('14', 'perf', 'AEO', 'AEO', 'Be the answer search engines quote.', 'تبقى الإجابة اللي محركات البحث بتقتبسها.'),
 ('15', 'perf', 'ChatGPT ads', 'إعلانات ChatGPT', 'Early ads where people ask AI.', 'إعلانات بدري في المكان اللي الناس بتسأل فيه الـAI.'),
 ('16', 'strat', 'Branding', 'هوية بصرية', 'Logo, colors and a system that scales.', 'لوجو وألوان وسيستم يكبر معاك.')]

def build_mkt():
    co = 'mkt'
    h = head(co, 'VIVIT-MARKETING | Marketing agency in Egypt — strategy, content, performance',
             'VIVIT-MARKETING — strategy, content, performance marketing, production, PR and SEO/GEO/AEO for brands in Egypt and Saudi Arabia.')
    h += nav(co, NAVL(('#work', 'Work', 'شغلنا')))
    h += hero(co, ('Floor 1 · Marketing', 'الدور ١ · تسويق'), 'Marketing brings it <em>to the world.</em>', 'التسويق بيوصّلك <em>للعالم.</em>',
              ('Strategy, content, performance and production — one team that turns your brand into the one people choose.', 'استراتيجية ومحتوى وإعلانات وإنتاج — فريق واحد بيخلّي براندك هو اللي الناس بتختاره.'),
              [('Strategy', 'استراتيجية'), ('Content', 'محتوى'), ('Performance', 'أداء'), ('Production', 'إنتاج')], ('Book an intro meeting', 'احجز اجتماع تعريفي'), ('See our work', 'شوف شغلنا', '#work'))
    h += strip_stm(co, ['MARKETING', 'BRINGS IT', 'TO THE WORLD.'], ('Strategy, content, performance and production — one team that turns your brand into the one people choose.', 'استراتيجية ومحتوى وإعلانات وإنتاج — فريق واحد بيخلّي براندك هو اللي الناس بتختاره.'))
    # newspaper
    if hasv('VID-01'): npm = f'<video src="/assets/vid/VID-01.mp4" poster="/assets/p/MKT-22.webp" muted loop playsinline preload="none" data-play aria-label="Are you VIVIT?"></video>'
    else: npm = f'{I("MKT-22", "", "Woman reading a blank newspaper")}<div class="paper" aria-hidden="true">ARE YOU<br>VIVIT?</div>'
    h += f'''<section class="np"><div class="wrap"><div class="vfr rv">{npm}</div><div class="rv">{hh('h2','big','Are you <i>VIVIT?</i>','إنت <i>VIVIT؟</i>')}{tx('p','Strategy. Marketing. Growth. One team under one roof.','استراتيجية. تسويق. نمو. فريق واحد تحت سقف واحد.')}</div></div></section>'''
    chips = [('all', 'All', 'الكل'), ('strat', 'Strategy', 'استراتيجية'), ('content', 'Content', 'محتوى'), ('perf', 'Performance', 'أداء'), ('prod', 'Production', 'إنتاج وتنفيذ')]
    h += services(co, SERV, chips, lambda i: I('MKT-33-' + i, '', ''), 8, ('What we do', 'Our <em>services.</em>', 'خدماتنا'))
    st = stats([(29.7, 1, '', 'x', 'SEAS — return on ad spend', 'SEAS — العائد على إنفاق إعلانات'), (335, 0, '+', '%', 'TNG — sales in 3 months', 'TNG — مبيعات في ٣ شهور'), ('309K', 0, '', '', 'views on one reel (Moru)', 'مشاهدة على ريل واحد (Moru)'), (1666, 0, '', '', 'leads generated', 'عميل محتمل')])
    st = st.replace('data-count="1666" data-dec="0" data-pre="" data-suf="">1666', 'data-count="1666" data-dec="0" data-pre="" data-suf="">1,666')
    h += f'<section class="sec alt" id="results"><div class="wrap">{head_block("Results", "Numbers, <em>not promises.</em>", "أرقام، <em>مش وعود.</em>")}<div class="res">{st}{flap(["RESULTS", "SALES +335%", "ROAS 29.7X", "LEADS 1666", "VIEWS 309K"])}</div>{tms_html()}</div></section>'
    wk = [('MKT-31-01', 'Cosmetics', 'العناية والجمال', 'TNG — +335% sales in 3 months.', 'TNG — +٣٣٥٪ مبيعات في ٣ شهور.'), ('MKT-31-02', 'Fabrics', 'الأقمشة', 'Bin Siddiq — carousels in Saudi colloquial.', 'بن صديق — كاروسيل بلهجة سعودية.'),
          ('MKT-31-03', 'Retail', 'التجزئة', 'Stores that sell online and on foot.', 'متاجر بتبيع أونلاين وعلى الأرض.'), ('MKT-31-04', 'Social content', 'المحتوى الاجتماعي', 'Content that gets saved and shared.', 'محتوى بيتحفظ وبيتشير.'),
          ('MKT-31-05', 'Performance', 'الأداء', 'SEAS — 29.7x return on ad spend.', 'SEAS — عائد ٢٩٫٧ ضعف على الإعلان.'), ('MKT-31-06', 'Campaigns', 'الحملات', 'Launch campaigns, start to finish.', 'حملات إطلاق من الأول للآخر.')]
    h += f'<section class="sec" id="work"><div class="wrap">{head_block("Selected work", "Selected <em>work.</em>", "شغل <em>مختار.</em>")}' + work(wk, lambda i: I(i, '', '')) + '</div></section>'
    wd = json.dumps([('Branding', 'براندينج'), ('Ads', 'إعلانات'), ('A website', 'موقع'), ('An app', 'تطبيق'), ('SEO', 'SEO'), ('Content', 'محتوى')], ensure_ascii=False)
    yd = json.dumps(['We got you.', 'إحنا معاك.'], ensure_ascii=False)
    pc = [('/vivit-marketing#services', 'Content', 'محتوى'), ('/vivit-marketing#services', 'SEO', 'SEO'), ('/tech', 'App', 'تطبيق'), ('/tech', 'Website', 'موقع'), ('/vivit-marketing#services', 'Ads', 'إعلانات'), ('/vivit-marketing#services', 'Identity', 'هوية')]
    pcs = ''.join(f'<a href="{h_}">{sp(e, ar)}</a>' for h_, e, ar in pc)
    h += f'''<section class="pend" id="wegot" data-words='{a(wd)}' data-you='{a(yd)}'><div class="pt">{tx('span', 'What do you need?', 'محتاج إيه؟', 'kick')}</div><div class="bgw" aria-hidden="true">WE GOT YOU</div>
<div class="pv">{I('MKT-29-cut', '', '')}<div class="sg"></div></div><div class="pchips">{pcs}</div></section>'''
    h += f'<section class="sec" id="process"><div class="wrap">{head_block("How we work", "How we <em>work.</em>", "إزاي <em>بنشتغل.</em>")}' + process([
        ('Days 1–15', 'يوم ١–١٥', 'Discover', 'اكتشف', 'Audit, goals and audience — a clear brief.', 'فحص وأهداف وجمهور — بريف واضح.'), ('Days 16–45', 'يوم ١٦–٤٥', 'Build', 'ابني', 'Strategy, identity and the first content system.', 'استراتيجية وهوية وأول سيستم محتوى.'),
        ('Days 46–75', 'يوم ٤٦–٧٥', 'Launch', 'أطلق', 'Content and ads go live and get measured.', 'المحتوى والإعلانات بتنزل وبتتقاس.'), ('Days 76–90', 'يوم ٧٦–٩٠', 'Optimize', 'حسّن', 'Double down on what works, cut what does not.', 'نكبّر اللي شغال ونشيل اللي مش شغال.')],
        ['MKT-16', 'MKT-17', 'MKT-18', 'MKT-19']) + '</div></section>'
    h += closing(co, 'Marketing brings it <em>to the world.</em>', 'التسويق <em>بيوصّلك للعالم.</em>', 'MKT-14-16x9')
    h += faq_contact(co, [('What does VIVIT-MARKETING do?', 'VIVIT-MARKETING بتعمل إيه؟', 'Strategy, content, performance marketing, production, PR, events and SEO/GEO/AEO — end to end.', 'استراتيجية ومحتوى وإعلانات أداء وإنتاج وعلاقات عامة وفعاليات وSEO/GEO/AEO — من الأول للآخر.'),
              ('Do you work outside Egypt?', 'بتشتغلوا برة مصر؟', 'Yes — Egypt and Saudi Arabia today, with copy in each market’s dialect.', 'أيوه — مصر والسعودية حالياً، وبنكتب بلهجة كل سوق.'),
              ('How do we start?', 'نبدأ إزاي؟', 'A short intro meeting, then a clear plan for your first 90 days.', 'اجتماع تعريفي قصير وبعدها خطة واضحة لأول ٩٠ يوم.'),
              ('Can you also build the website?', 'ينفع تبنوا الموقع كمان؟', 'Yes. Floor 2 is VIVIT-TECHNOLOGY — same group, same team spirit.', 'أيوه. الدور التاني VIVIT-TECHNOLOGY — نفس المجموعة.')],
        '', '', [('Marketing', 'تسويق'), ('Technology', 'تكنولوجيا'), ('Hospitality', 'ضيافة'), ('Not sure yet', 'لسه مش متأكد')], 'MKT-15-16x9')
    h += floors(co) + stick() + tail()
    open('vivit-marketing.html', 'w').write(h)

# ================================================================== TECH
def build_tech():
    co = 'tech'
    h = head(co, 'VIVIT-TECHNOLOGY | Websites, apps, ERP & AI assistants in Egypt',
             'VIVIT-TECHNOLOGY — bilingual websites, mobile apps, ERP systems, chatbots and AI assistants built to work, not just to look good.')
    h += nav(co, NAVL(('#platforms', 'Built by us', 'شغلنا')))
    h += hero(co, ('Floor 2 · Technology', 'الدور ٢ · تكنولوجيا'), 'We build <em>the future.</em>', 'بنبني <em>المستقبل.</em>',
              ('Websites, apps, ERP and AI assistants that work on day one — and keep working after launch.', 'مواقع وتطبيقات وERP ومساعدين ذكاء اصطناعي بتشتغل من أول يوم — وبتفضل شغالة بعد الإطلاق.'),
              [('Websites', 'مواقع'), ('Apps', 'تطبيقات'), ('ERP', 'ERP'), ('AI', 'ذكاء اصطناعي')], ('Start a project', 'ابدأ مشروع'), ('See what we built', 'شوف اللي بنيناه', '#platforms'))
    h += strip_stm(co, ['WE BUILD', 'THE FUTURE.'], ('Websites, apps, ERP and AI assistants that work on day one — and keep working after launch.', 'مواقع وتطبيقات وERP ومساعدين ذكاء اصطناعي بتشتغل من أول يوم — وبتفضل شغالة بعد الإطلاق.'))
    sv = [('01', 'web', 'Websites', 'مواقع', 'Fast, clear, ready for your customers.', 'واجهة سريعة وواضحة لعملائك.'), ('02', 'app', 'Mobile apps', 'تطبيقات', 'Easy to use on the phone.', 'تجربة موبايل سهلة الاستخدام.'),
          ('03', 'erp', 'ERP systems', 'أنظمة ERP', 'Operations and data in one place.', 'العمليات والبيانات في مكان واحد.'), ('04', 'web', 'Security', 'أمان', 'Protection that fits your product.', 'حماية تناسب احتياج المنتج.'),
          ('05', 'web', 'Hosting', 'استضافة', 'Secure hosting and support after launch.', 'تشغيل ومتابعة بعد الإطلاق.'), ('06', 'ai', 'Automation', 'أتمتة', 'Repeated tasks run themselves.', 'خلّي المهام المتكررة تشتغل لوحدها.'),
          ('07', 'erp', 'Dashboards', 'لوحات بيانات', 'Your numbers, live, on one screen.', 'تابع مؤشرات شغلك بوضوح.'), ('08', 'ai', 'Chatbots & AI', 'شات بوت', 'Assistants that know your business.', 'مساعد يعرف بيانات مشروعك.')]
    timg = {'01': 'TECH-34-01', '02': 'TECH-34-02', '03': 'TECH-34-03', '04': 'TECH-34-04', '05': 'TECH-03', '06': 'TECH-27-05', '07': 'TECH-34-06', '08': 'TECH-34-05'}
    chips = [('all', 'All', 'الكل'), ('web', 'Websites', 'مواقع'), ('app', 'Apps', 'تطبيقات'), ('erp', 'ERP', 'ERP'), ('ai', 'AI', 'ذكاء اصطناعي')]
    h += services(co, sv, chips, lambda i: I(timg[i], '', ''), 8, ('What we do', 'Our <em>services.</em>', 'خدماتنا'))
    wcap = [('Wireframe', 'رسمة أولية'), ('Layout', 'التصميم'), ('Content', 'المحتوى'), ('Data', 'الداتا'), ('LIVE', 'شغّال')]
    wf = ''.join(f'<figure style="--d:{k*.18:.2f}s">{I(f"TECH-{22+k}", "", "")}<figcaption data-en="{e}" data-ar="{ar}">{ar}</figcaption></figure>' for k, (e, ar) in enumerate(wcap))
    h += f'<section class="sec alt" id="wire"><div class="wrap">{head_block("Wireframe → live", "From wireframe <em>to launch.</em>", "من الرسمة <em>للإطلاق.</em>")}<div class="wf rv">{wf}</div></div></section>'
    lines = [{'k': 'cmd', 't': 'vivit new --client you'}, {'k': 'dim', 't': '› discovery · goals · users ........ done'}, {'k': 'cmd', 't': 'vivit build --site --app --ai'}, {'k': 'ok', 't': '✓ bilingual website (AR/EN)'}, {'k': 'ok', 't': '✓ mobile app (iOS · Android)'},
             {'k': 'ok', 't': '✓ ERP modules + dashboards'}, {'k': 'ok', 't': '✓ chatbot trained on your data'}, {'k': 'cmd', 't': 'vivit launch --support 24/7'}, {'k': 'ok', 't': '● LIVE — and we stay on call.'}]
    h += f'<section class="sec" id="pitch"><div class="wrap">{head_block("The pitch", "One command. <em>A whole product.</em>", "أمر واحد. <em>منتج كامل.</em>")}<div class="crt rv"><div class="term" data-lines=\'{a(json.dumps(lines))}\'><div class="tbody"></div></div></div></div></section>'
    st = stats([('24/7', 0, '', '', 'support after launch', 'دعم بعد الإطلاق'), ('3–6', 0, '', '', 'weeks, typical website timeline', 'أسابيع، مدة معتادة للموقع'), ('1', 0, '', '', 'team, start to finish', 'فريق واحد من الأول للآخر'), ('6', 0, '', '', 'system types we build', 'أنواع أنظمة بنبنيها')])
    h += f'<section class="sec alt" id="results"><div class="wrap">{head_block("Results", "How we <em>deliver.</em>", "إزاي <em>بنسلّم.</em>")}<div class="res">{st}<div class="rv" style="border-radius:2px;overflow:hidden;border:1px solid var(--line)">{I("TECH-31", "", "")}</div></div></div></section>'
    wk = [('TECH-29', 'Management systems', 'أنظمة إدارة', 'Orders, stock and teams in one system.', 'أوردرات ومخزون وفريق في سيستم واحد.'), ('TECH-30', 'Apps', 'تطبيقات', 'iOS and Android that people keep using.', 'تطبيقات iOS وأندرويد بيفضلوا يستخدموها.'),
          ('TECH-28', 'Websites', 'مواقع', 'Bilingual, fast and built to convert.', 'بلغتين، سريعة ومتبنية عشان تبيع.'), ('TECH-27-06', 'AI experiences', 'تجارب ذكاء اصطناعي', 'Assistants trained on your data.', 'مساعدين متدربين على بياناتك.'),
          ('TECH-31', 'Automation', 'أتمتة', 'Repeated work, running itself.', 'شغل متكرر بيشتغل لوحده.'), ('TECH-24', 'Dashboards', 'لوحات بيانات', 'Live numbers on one screen.', 'أرقام لايف على شاشة واحدة.')]
    h += f'<section class="sec" id="work"><div class="wrap">{head_block("Selected work", "What we <em>make.</em>", "اللي <em>بنعمله.</em>")}' + work(wk, lambda i: I(i, '', '')) + '</div></section>'
    tr = ''.join(f'<a class="shot rv" href="{href}" target="_blank" rel="noopener" style="--d:{i*.06:.2f}s"><div class="bb"><i></i><i></i><i></i><u>{dom}</u></div><img src="/{img}" width="800" height="500" alt="{a(nm)} screenshot" loading="lazy" decoding="async"><div class="bd"><h3>{nm}</h3><p>{sub}</p></div></a>' for i, (href, dom, img, nm, sub) in enumerate(TRAIL))
    h += f'<section class="sec alt" id="platforms"><div class="wrap">{head_block("Built by us", "Platforms <em>in the wild.</em>", "منصات <em>شغالة فعلاً.</em>")}<div class="shots">{tr}</div></div></section>'
    ck = [('Domain + SSL', 'الدومين وSSL'), ('Speed & SEO check', 'فحص السرعة وSEO'), ('Mobile + RTL test', 'اختبار الموبايل وRTL'), ('Payments & forms', 'الدفع والفورمز'), ('Backups on', 'النسخ الاحتياطي'), ('Go live', 'إطلاق')]
    cl = ''.join(f'<li data-en="{e}" data-ar="{ar}">{ar}</li>' for e, ar in ck)
    rk = ''.join(f'<figure class="rv" style="--d:{k*.1:.2f}s">{I(f"TECH-32-0{k+1}", "", "")}<figcaption data-en="{e}" data-ar="{ar}">{ar}</figcaption></figure>' for k, (e, ar) in enumerate([('Before launch', 'قبل الإطلاق'), ('Ignition', 'الإشعال'), ('Lift-off', 'انطلاق')]))
    h += f'<section class="sec" id="launch"><div class="wrap">{head_block("Launch checklist", "Launch <em>checklist.</em>", "قائمة <em>الإطلاق.</em>")}<div class="lg"><div class="cl rv">{I("TECH-33", "", "")}</div><ul>{cl}</ul></div><div class="rks">{rk}</div></div></section>'
    stc = [('TECH-27-01', 'Loading', 'بنحمّل', 'A calm loader — never a blank screen.', 'لودر هادي، مش شاشة فاضية.'), ('TECH-34-04', 'Something missing', 'في حاجة ناقصة', 'Clear messages that say how to fix it.', 'رسالة واضحة بتقول تصلّحها إزاي.'), ('TECH-27-02', 'No connection', 'مفيش نت', 'Works offline where it can, recovers when it is back.', 'بتشتغل أوفلاين لو أمكن وبترجع لما النت يرجع.')]
    sc = ''.join(f'<div class="stc rv" style="--d:{k*.08:.2f}s">{I(i, "", "")}<div><b data-en="{e}" data-ar="{ar}">{ar}</b><p data-en="{de}" data-ar="{da}">{da}</p></div></div>' for k, (i, e, ar, de, da) in enumerate(stc))
    h += f'<section class="sec alt" id="states"><div class="wrap">{head_block("Interface states", "Even the errors <em>are designed.</em>", "حتى الأخطاء <em>متصممة.</em>")}<div class="sts">{sc}</div></div></section>'
    h += f'<section class="sec" id="process"><div class="wrap">{head_block("How we work", "How we <em>build.</em>", "إزاي <em>بنبني.</em>")}' + process([
        ('Week 1', 'أسبوع ١', 'Discover', 'اكتشف', 'Goals, users, scope — a clear brief before a line of code.', 'أهداف ومستخدمين ونطاق — بريف واضح قبل أول سطر كود.'), ('Weeks 2–3', 'أسبوع ٢–٣', 'Design', 'صمّم', 'Wireframes, UI and flows you approve first.', 'رسمات وتصميم وتدفقات بتوافق عليها الأول.'),
        ('Weeks 4–7', 'أسبوع ٤–٧', 'Build', 'ابني', 'Sprints with weekly demos. You see it grow.', 'سبرنتات وديمو أسبوعي. بتشوفه وهو بيكبر.'), ('Launch +', 'الإطلاق وبعده', 'Launch & support', 'أطلق وادعم', 'Go live, monitor, fix, improve — we stay on call.', 'إطلاق ومراقبة وتحسين — وإحنا معاك.')],
        ['TECH-16', 'TECH-17', 'TECH-18', 'TECH-19']) + '</div></section>'
    h += closing(co, 'We build <em>the future.</em>', 'بنبني <em>المستقبل.</em>', 'TECH-14-16x9')
    h += faq_contact(co, [('What do you build?', 'بتبنوا إيه؟', 'Bilingual websites and stores, mobile apps, ERP systems, chatbots and AI assistants.', 'مواقع ومتاجر بلغتين وتطبيقات موبايل وسيستم ERP وشات بوت ومساعدين ذكاء اصطناعي.'),
              ('How long does a website take?', 'الموقع بياخد قد إيه؟', 'Most business sites go live in 3–6 weeks, depending on scope.', 'أغلب مواقع الشركات بتطلع في ٣–٦ أسابيع حسب النطاق.'),
              ('Do you support the system after launch?', 'بتدعموا السيستم بعد الإطلاق؟', 'Yes — hosting, monitoring, fixes and improvements are part of how we work.', 'أيوه — الاستضافة والمراقبة والإصلاح والتحسين جزء من شغلنا.'),
              ('Can you also market it?', 'ينفع تسوّقوه كمان؟', 'Yes. Floor 1 is VIVIT-MARKETING — same group, same team spirit.', 'أيوه. الدور الأول VIVIT-MARKETING — نفس المجموعة.')],
        '', '', [('Technology', 'تكنولوجيا'), ('Marketing', 'تسويق'), ('Hospitality', 'ضيافة'), ('Not sure yet', 'لسه مش متأكد')], 'TECH-15-16x9')
    h += floors(co) + stick() + tail()
    open('tech.html', 'w').write(h)

# ================================================================== HOSPITALITY
def build_hosp():
    co = 'hosp'
    h = head(co, 'VIVIT-HOSPITALITY | Hotel unit, apartment & villa management in Egypt',
             'VIVIT-HOSPITALITY — we manage short-stay apartments and villas: guests, cleaning, pricing, reviews and reports. You enjoy the income.')
    h += nav(co, NAVL(('#units', 'Units', 'وحداتنا')))
    h += hero(co, ('Floor 3 · Hospitality', 'الدور ٣ · ضيافة'), 'We manage the stay. <em>You enjoy the income.</em>', 'إحنا بنـدير الإقامة. <em>وإنت بتاخد العائد.</em>',
              ('Guests, cleaning, pricing, reviews and reports for your apartments and villas — handled end to end.', 'ضيوف ونضافة وتسعير وتقييمات وتقارير لشققك وفيلاتك — من الأول للآخر.'),
              [('Guests', 'ضيوف'), ('Cleaning', 'نضافة'), ('Pricing', 'تسعير'), ('Reports', 'تقارير')], ('Manage my unit', 'دير وحدتي'), ('See our work', 'شوف شغلنا', '#units'))
    h += strip_stm(co, ['WE MANAGE', 'THE STAY.'], ('Guests, cleaning, pricing, reviews and reports for your apartments and villas — handled end to end.', 'ضيوف ونضافة وتسعير وتقييمات وتقارير لشققك وفيلاتك — من الأول للآخر.'))
    sv = [('01', 'guest', 'Unit management', 'إدارة الوحدات', 'Your unit run like a small hotel.', 'وحدتك متدارة زي فندق صغير.'), ('02', 'clean', 'Housekeeping & setup', 'نضافة وتجهيز', 'The unit is ready before every stay.', 'الوحدة جاهزة قبل كل إقامة.'),
          ('03', 'guest', 'Guest check-in', 'دخول الضيوف', 'Clear, easy arrivals for every guest.', 'استقبال واضح وسهل للضيف.'), ('04', 'price', 'Bookings', 'حجوزات', 'Listings, calendars and arrivals kept sharp.', 'إعلانات وتقويم ومواعيد وصول منظمة.'),
          ('05', 'guest', 'Guest experience', 'تجربة الضيوف', 'We follow up on what guests need.', 'بنتابع احتياجات الضيوف طول الإقامة.'), ('06', 'guest', 'Key handover', 'تسليم المفتاح', 'A clear handover and a documented return.', 'تسليم واضح واستلام موثّق.'),
          ('07', 'price', 'Photos & listing', 'صور وإعلان', 'Photos and a listing that show the unit well.', 'صور وإعلان بيوضحوا الوحدة.'), ('08', 'report', 'Owner reports', 'تقارير المالك', 'Income, costs and occupancy — clear, monthly.', 'دخل ومصروفات وإشغال — واضحة كل شهر.')]
    himg = {'01': 'HOSP-28-06', '02': 'HOSP-28-02', '03': 'HOSP-28-03', '04': 'HOSP-28-04', '05': 'HOSP-28-05', '06': 'HOSP-28-01', '07': 'HOSP-25-tag-05', '08': 'HOSP-25-tag-08'}
    chips = [('all', 'All', 'الكل'), ('guest', 'Guests', 'ضيوف'), ('clean', 'Cleaning', 'نضافة'), ('price', 'Pricing', 'تسعير'), ('report', 'Reports', 'تقارير')]
    h += services(co, sv, chips, lambda i: I(himg[i], '', ''), 8, ('What we do', 'Our <em>services.</em>', 'خدماتنا'))
    fr = ''.join(I(f'HOSP-22-0{k}', '', '') for k in range(1, 9))
    door_media = f'<div class="door rv">{I("HOSP-22-03","","")}<video src="/assets/vid/VID-09.mp4" muted loop playsinline preload="none" data-play style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></video></div>' if hasv('VID-09') else f'<div class="door rv" data-step="650" data-loop="0">{fr}</div>'
    h += f'<section class="sec alt" id="door"><div class="wrap">{head_block("The key", "Hand us the key. <em>We open the door.</em>", "سلّمنا المفتاح. <em>واحنا نفتح الباب.</em>")}{door_media}</div></section>'
    boxes = [(x0 - 2, y0 - 2, x1 - x0 + 4, y1 - y0 + 4) for x0, y0, x1, y1 in BX['boxes']]
    ph = [('entrance', 'Entrance', 'المدخل'), ('dining', 'Dining', 'السفرة'), ('livingwide', 'Living', 'الصالة'), ('balconywin', 'Nile view', 'إطلالة النيل'), ('bedroom', 'Bedroom', 'أوضة النوم'), ('hall', 'Hallway', 'الطرقة')]
    rooms = ''.join(f'<div class="rm" data-big="/assets/v/units/{k}-1600.webp" style="left:{x/16:.3f}%;top:{y/9:.3f}%;width:{w/16:.3f}%;height:{hh_/9:.3f}%"><img src="/assets/v/units/{k}-800.webp" alt="{e}" loading="lazy" decoding="async"><span data-en="{e}" data-ar="{ar}">{ar}</span></div>' for (x, y, w, hh_), (k, e, ar) in zip(boxes, ph))
    h += f'<section class="sec" id="stay"><div class="wrap">{head_block("Inside a managed stay", "Every room, <em>looked after.</em>", "كل أوضة، <em>في إيد أمينة.</em>")}<div class="dh rv">{rooms}{I("HOSP-24", "b", "")}</div>{tx("p", "Tap a room — real photos from a unit we operate.", "اضغط على أوضة — صور حقيقية من وحدة بنديرها.", "cap")}</div></section>'
    tg = [('01', 'Beds & linens', 'سراير وفرش'), ('02', 'Towels', 'مناشف'), ('03', 'Cleaning', 'نضافة'), ('04', 'Key handover', 'تسليم المفتاح'), ('05', 'Photos & listing', 'صور وإعلان'), ('06', 'Smart pricing', 'تسعير ذكي'), ('07', 'Guest support', 'دعم الضيوف'), ('08', 'Owner reports', 'تقارير المالك')]
    tgs = ''.join(f'<div class="tg rv" style="--d:{k*.05:.2f}s">{I("HOSP-25-tag-"+i, "", e)}<b data-en="{e}" data-ar="{ar}">{ar}</b></div>' for k, (i, e, ar) in enumerate(tg))
    h += f'<section class="sec alt" id="handle"><div class="wrap">{head_block("What we handle", "Eight keys. <em>One hand.</em>", "٨ مفاتيح. <em>إيد واحدة.</em>")}<div class="keys"><div class="rack rv">{I("HOSP-25-rack", "", "")}</div><div class="tags">{tgs}</div></div></div></section>'
    photos = ['livingwide', 'nile', 'bedroom']
    uc = ''.join(f'<a class="unit rv" href="{href}" target="_blank" rel="noopener" style="--d:{i*.08:.2f}s"><img src="/assets/v/units/{photos[i%3]}-800.webp" width="800" height="600" alt="" loading="lazy" decoding="async"><div class="bd"><div class="scr">{sc}<span>{rv}</span></div><h3>{t}</h3><p>{d}</p></div></a>' for i, (href, sc, rv, t, d, em) in enumerate(UNITS))
    soon = f'<div class="soon rv"><img src="/assets/img/lockup-hosp.png" width="235" height="40" alt="VIVIT-HOSPITALITY">{tx("h3", "<em>HoosBee</em> — launching soon", "<em>HoosBee</em> — قريباً", "h3")}{tx("p", "A web app to manage short-stay apartments and expenses — built with 5K, marketed by VIVIT.", "ويب آب لإدارة الشقق قصيرة الإقامة والمصروفات — بنته 5K وبيسوّقه VIVIT.")}</div>'
    gal = ''.join(f'<img src="/assets/v/units/{k}-800.webp" data-big="/assets/v/units/{k}-1600.webp" width="800" height="600" alt="{e}" loading="lazy" decoding="async">' for k, e in [('sofa', 'Lounge'), ('openplan', 'Open plan'), ('mirror', 'Entrance'), ('balcony', 'Balcony')])
    h += f'<section class="sec" id="units"><div class="wrap">{head_block("Units", "Real units. <em>Real reviews.</em>", "وحدات حقيقية. <em>تقييمات حقيقية.</em>")}<div class="uni"><div class="units">{uc}</div>{soon}</div><div class="ugal">{gal}</div></div></section>'
    st = stats([('24/7', 0, '', '', 'guest support', 'دعم الضيوف'), (len(UNITS), 0, '', '', 'units on show', 'وحدات معروضة'), ('1', 0, '', '', 'team', 'فريق'), ('Monthly', 0, '', '', 'owner report', 'تقرير للمالك')])
    h += f'<section class="sec alt" id="results"><div class="wrap">{head_block("Results", "Reviews <em>that sell.</em>", "تقييمات <em>بتبيع.</em>")}<div class="res">{st}<div class="rv rbell">{I("HOSP-26", "", "")}</div></div></div></section>'
    wk = [('HOSP-28-03', 'Reception', 'الاستقبال', 'A smooth arrival for every guest.', 'وصول سلس لكل ضيف.'), ('HOSP-28-02', 'Stay setup', 'تجهيز الإقامة', 'Fresh linens, every stay.', 'فرش نضيف مع كل إقامة.'), ('HOSP-20', 'Unit management', 'إدارة الوحدات', 'Run like a small hotel.', 'متدارة زي فندق صغير.'),
          ('HOSP-28-01', 'Handover', 'تسليم واستلام', 'Clear, documented.', 'واضح وموثّق.'), ('HOSP-26', 'Guest service', 'خدمة الضيوف', 'Fast replies, five-star stays.', 'ردود سريعة وإقامة بخمس نجوم.'), ('HOSP-27', 'Bookings', 'حجوزات', 'Calendars and arrivals, organised.', 'تقويم ومواعيد وصول منظمة.')]
    h += f'<section class="sec" id="work"><div class="wrap">{head_block("Selected work", "Selected <em>work.</em>", "شغل <em>مختار.</em>")}' + work(wk, lambda i: I(i, '', '')) + '</div></section>'
    h += f'<section class="sec alt" id="process"><div class="wrap">{head_block("How we start", "How we <em>start.</em>", "إزاي <em>بنشتغل.</em>")}' + process([
        ('Day 1', 'يوم ١', 'Start', 'ابدأ', 'We visit, check the unit and agree the standards.', 'بنزور الوحدة ونتفق على المستوى.'), ('Week 1', 'أسبوع ١', 'Prepare & list', 'جهّز وانشر', 'Photos, listing, pricing and house rules ready.', 'صور وإعلان وتسعير وقواعد البيت جاهزين.'),
        ('Every stay', 'كل إقامة', 'Host', 'استضيف', 'Guests, cleaning and support around the clock.', 'ضيوف ونضافة ودعم على مدار الساعة.'), ('Monthly', 'كل شهر', 'Decide & grow', 'قرّر وكبّر', 'A clear report and what we improve next.', 'تقرير واضح وإيه اللي هنحسّنه بعد كده.')],
        ['HOSP-16', 'HOSP-17', 'HOSP-18', 'HOSP-19']) + '</div></section>'
    h += closing(co, 'We manage the stay. <em>You enjoy the income.</em>', 'نُدير الإقامة. <em>وإنت بتاخد العائد.</em>', 'HOSP-14-16x9')
    h += faq_contact(co, [('What does VIVIT-HOSPITALITY manage?', 'VIVIT-HOSPITALITY بتدير إيه؟', 'Short-stay apartments, hotel units and villas — guests, cleaning, pricing, reviews and reports.', 'شقق إقامة قصيرة ووحدات فندقية وفيلات — ضيوف ونضافة وتسعير وتقييمات وتقارير.'),
              ('Where do you operate?', 'بتشتغلوا فين؟', 'Cairo and Giza today, including Nile-view and New Cairo units.', 'القاهرة والجيزة حالياً، منها وحدات على النيل وفي القاهرة الجديدة.'),
              ('Do I stay in control of my unit?', 'هفضل متحكم في وحدتي؟', 'Always. You get clear reports and approve what matters.', 'دايماً. بتاخد تقارير واضحة وبتوافق على المهم.'),
              ('What is HoosBee?', 'يعني إيه HoosBee؟', 'A web app to manage short-stay apartments and expenses — launching soon.', 'ويب آب لإدارة الشقق قصيرة الإقامة والمصروفات — الإطلاق قريباً.')],
        '', '', [('Hospitality', 'ضيافة'), ('Marketing', 'تسويق'), ('Technology', 'تكنولوجيا'), ('Not sure yet', 'لسه مش متأكد')], 'HOSP-20')
    h += floors(co) + stick() + tail()
    open('hospitality.html', 'w').write(h)

# ================================================================== SHARED PAGES
GL = [('/', 'Home', 'الرئيسية'), ('/about#services', 'Group services', 'خدمات المجموعة'), ('/vivit-marketing#work', 'Our work', 'شغلنا'), ('/about', 'About the group', 'عن المجموعة'), ('/contact', 'Contact', 'تواصل')]

def plain_head(title, desc, url, noindex=False, co='plain'):
    return head(co, title, desc, url, noindex) + nav(co, GL, 'lockup-mkt.png')

def build_about():
    h = plain_head('About VIVIT Group | Marketing, Technology & Hospitality', 'VIVIT Group — Vision, Innovation, Value, Impact, Trust. Three divisions under one roof in Egypt.', '/about')
    h += f'''<main id="top"><section class="pg"><div class="wrap abt"><div class="rv">{I("LOBBY-01-16x9", "", "VIVIT Group lobby")}</div><div class="rv">{eyebrow("ABOUT VIVIT")}
<div class="vv" style="margin-top:14px" aria-label="VIVIT = Vision Innovation Value Impact Trust"><span>VIVIT =</span><span>Vision</span><span>Innovation</span><span class="y">Value</span><span>Impact</span><span>Trust</span></div>
{tx("p", "Three divisions under one roof — marketing, technology and hospitality — with one standard: do the work properly.", "تلات أقسام تحت سقف واحد — تسويق وتكنولوجيا وضيافة — ومعيار واحد: الشغل يتعمل صح.", "", "style='margin-top:18px;max-width:30em;color:var(--mut);font-size:19px'")}</div></div>
<div class="wrap"><div class="three">
<a class="tc rv" href="/vivit-marketing" data-go="mkt"><b>MARKETING</b>{sp("Strategy, content, performance, production","استراتيجية ومحتوى وأداء وإنتاج")}</a>
<a class="tc rv" href="/tech" data-go="tech"><b>TECHNOLOGY</b>{sp("Websites, apps, ERP and AI","مواقع وتطبيقات وERP وذكاء اصطناعي")}</a>
<a class="tc rv" href="/hospitality" data-go="hosp"><b>HOSPITALITY</b>{sp("Management of units, apartments and villas","إدارة وحدات وشقق وفيلات")}</a></div></div></section>
<section class="gs" id="services"><div class="wrap">{eyebrow("GROUP SERVICES")}{hh("h2","h2","Group <em>services.</em>","خدمات <em>المجموعة.</em>")}<div class="gsg">'''
    cols = [('', 'MARKETING', 'MKT-01-16x9', ['Strategy', 'Marketing plan', 'Content strategy', 'Content plan', 'Performance ads', 'Video production'], ['استراتيجية', 'خطة تسويق', 'استراتيجية محتوى', 'خطة محتوى', 'إعلانات أداء', 'إنتاج فيديو']),
            ('t', 'TECHNOLOGY', 'TECH-01-16x9', ['Websites', 'Apps', 'ERP systems', 'Security', 'Chatbots', 'Dashboards'], ['مواقع', 'تطبيقات', 'أنظمة ERP', 'أمان', 'شات بوت', 'لوحات بيانات']),
            ('h', 'HOSPITALITY', 'HOSP-01-16x9', ['Unit management', 'Housekeeping & setup', 'Guest check-in', 'Bookings', 'Guest experience', 'Key handover'], ['إدارة الوحدات', 'نضافة وتجهيز', 'دخول الضيوف', 'حجوزات', 'تجربة الضيوف', 'تسليم المفتاح'])]
    for c, nm, im, en, ar in cols:
        li = ''.join(f'<li data-en="{a(e)}" data-ar="{a(r)}">{r}</li>' for e, r in zip(en, ar))
        h += f'<div class="gc {c} rv">{I(im, "", "")}<div class="bd"><h3>{nm}</h3><ul>{li}</ul></div></div>'
    h += '</div></div></section>' + floors('mkt').replace(' here', '') + stick() + tail()
    os.makedirs('about', exist_ok=True); open('about/index.html', 'w').write(h)

def build_contact():
    h = plain_head('Contact VIVIT Group | West Gate Mall, 6th of October City', 'Talk to VIVIT Group — marketing, technology and hospitality. West Gate Mall CI-316, 6th of October City, Egypt.', '/contact')
    o = ''.join(f'<option value="{a(e)}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</option>' for e, ar in [('Marketing', 'تسويق'), ('Technology', 'تكنولوجيا'), ('Hospitality', 'ضيافة'), ('Not sure yet', 'لسه مش متأكد')])
    h += f'''<main id="top"><section class="pg"><div class="wrap cts"><div class="rv">{eyebrow("CONTACT")}{hh("h1","h1","Let's <em>talk.</em>","تواصل <em>معانا.</em>")}<div class="pic" style="margin-top:24px">{I("MKT-14-16x9", "", "")}</div></div>
<div class="rv"><div class="form">{hh("h3","h3","Let's talk","خلينا نتكلم")}<form id="cf" class="cf"><input name="n" required autocomplete="name" data-ph-en="Name" data-ph-ar="الاسم" placeholder="الاسم"><input name="c" autocomplete="organization" data-ph-en="Company" data-ph-ar="الشركة" placeholder="الشركة">
<select name="s" aria-label="Service">{o}</select><textarea name="m" rows="4" data-ph-en="What do you need?" data-ph-ar="محتاج إيه؟" placeholder="محتاج إيه؟"></textarea><button class="btn" type="submit">{sp("Send on WhatsApp","ابعت على واتساب")}</button></form></div>
<div class="addrc"><span>West Gate Mall, CI-316, 6th of October City, Egypt</span><span><a href="https://maps.google.com/?q=Westgate+Mall+6th+of+October+City" target="_blank" rel="noopener">{sp("Open in Google Maps","افتح على خرائط جوجل")}</a></span>
<span><a href="tel:+201156802222" dir="ltr">+20 115 680 2222</a> · <a href="mailto:info@vivit-group.com">info@vivit-group.com</a></span></div></div></div></section>'''
    h += floors('mkt').replace(' here', '') + stick() + tail()
    os.makedirs('contact', exist_ok=True); open('contact/index.html', 'w').write(h)

def build_404():
    h = head('lobby', 'الصفحة مش موجودة | VIVIT Group', 'Page not found', '/404', True, 'LOBBY-01-16x9')
    h = h.replace('<body data-co="lobby">', '<body data-co="lobby" style="padding-bottom:0">')
    h += f'''<main class="nf">{I("LOBBY-01-16x9", "", "", True)}<div><b>404</b>{hh("h1","","This floor does not exist","الدور ده مش موجود")}<a class="btn" href="/" data-go="lobby">{sp("Back to the lobby","ارجع للّوبي")}</a></div></main>
<script src="/assets/v11.js?{V}" defer></script></body></html>'''
    open('404.html', 'w').write(h)

def build_thanks():
    h = head('hosp', 'Thank you | VIVIT Group', 'We received your message.', '/thanks', True, 'HOSP-26') + nav('hosp', NAVL(('/hospitality#units', 'Units', 'وحداتنا')), 'lockup-hosp.png')
    h += f'''<main id="top"><section class="pg"><div class="wrap ty"><div class="rv">{hh("h1","h1","We got it. <em>We will reply soon.</em>","وصلتنا. <em>هنرد عليك قريب.</em>")}{tx("p","Thanks for reaching out — a VIVIT team member will get back to you.","شكراً إنك كلمتنا — حد من فريق VIVIT هيرد عليك.","","style='margin-top:14px;color:var(--mut);font-size:19px'")}
<p style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="/" data-go="lobby">{sp("Back to the lobby","ارجع للّوبي")}</a><a class="btn alt" href="javascript:history.back()">{sp("Keep browsing","كمّل تصفح")}</a></p></div><div class="rv">{I("HOSP-26", "", "")}</div></div></section>'''
    h += floors('hosp').replace(' here', '') + stick() + tail()
    os.makedirs('thanks', exist_ok=True); open('thanks/index.html', 'w').write(h)

def build_privacy():
    h = plain_head('Privacy Policy | VIVIT Group', 'How VIVIT Group collects, uses and protects your personal information.', '/privacy')
    S = [('Information we collect', 'البيانات اللي بنجمعها', 'We may collect: personal details such as name, email, phone number and business information you provide through forms or inquiries; usage data such as IP address, browser type and time spent on our website; and cookies and similar technologies that improve user experience and marketing performance.',
          'ممكن نجمع: بيانات شخصية زي الاسم والإيميل ورقم التليفون وبيانات الشركة اللي بتكتبها في الفورمز أو الاستفسارات؛ وبيانات الاستخدام زي عنوان الـIP ونوع المتصفح ومدة التصفح؛ وملفات الكوكيز وتقنيات مشابهة لتحسين التجربة وأداء التسويق.'),
         ('How we use your information', 'استخدام البيانات', 'We use your data to respond to inquiries and provide requested services, improve our website, marketing and customer experience, send newsletters or promotions only if you opt in, and analyse performance with anonymised analytics tools.',
          'بنستخدم بياناتك عشان نرد على استفساراتك ونقدّم الخدمات المطلوبة، ونحسّن الموقع والتسويق وتجربة العميل، ونبعت نشرات أو عروض بس لو وافقت، ونحلل الأداء بأدوات تحليل مجهولة الهوية.'),
         ('Data protection', 'حماية البيانات', 'We apply strong security measures against unauthorised access, alteration or disclosure. Your data is stored securely and is never sold to third parties.', 'بنطبق إجراءات أمان قوية ضد الوصول أو التعديل أو الإفصاح غير المصرّح به. بياناتك متخزنة بأمان وعمرها ما بتتباع لأي طرف تالت.'),
         ('Third-party services', 'خدمات الأطراف التالتة', 'We may use trusted tools (such as Google Analytics, Meta Ads or email marketing platforms) that process data on our behalf under strict privacy standards.', 'ممكن نستخدم أدوات موثوقة (زي Google Analytics وMeta Ads ومنصات الإيميل) بتعالج البيانات نيابةً عننا وفق معايير خصوصية صارمة.'),
         ('Your rights', 'حقوقك', 'You can request access to or deletion of your personal data and opt out of marketing communications at any time. Contact us at info@vivit-group.com for any privacy-related concern.', 'تقدر تطلب الاطلاع على بياناتك أو حذفها، وتلغي الاشتراك في الرسائل التسويقية في أي وقت. كلمنا على info@vivit-group.com لأي استفسار عن الخصوصية.')]
    toc = ''.join(f'<a href="#s{k}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</a>' for k, (e, ar, _, _) in enumerate(S))
    art = ''.join(f'<h2 id="s{k}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h2><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p>' for k, (e, ar, de, da) in enumerate(S))
    h += f'<main id="top"><section class="pg"><div class="wrap">{hh("h1","h1","Privacy <em>policy.</em>","سياسة <em>الخصوصية.</em>")}{tx("p","Last updated: January 2026","آخر تحديث: يناير ٢٠٢٦","","style=\'margin:10px 0 30px;color:var(--mut)\'")}<div class="doc"><nav class="toc" aria-label="Contents"><b data-en="Contents" data-ar="المحتويات">المحتويات</b>{toc}</nav><article>{art}</article></div></div></section>'
    h += floors('mkt').replace(' here', '') + stick() + tail()
    os.makedirs('privacy', exist_ok=True); open('privacy/index.html', 'w').write(h)

build_lobby(); build_mkt(); build_tech(); build_hosp(); build_about(); build_contact(); build_404(); build_thanks(); build_privacy()
print('ok', len(TMS), len(TRAIL), len(UNITS))
