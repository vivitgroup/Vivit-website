#!/usr/bin/env python3
"""VIVIT v10 builder — photoreal pages from the Photoreal Kit (assets/p). Run from repo root."""
import re, json, html as H

import os
SZ = json.load(open('assets/p/sizes.json'))
hasv = lambda n: os.path.exists(f'assets/vid/{n}.mp4')
BX = json.load(open('tools/hosp24_boxes.json'))
PART = lambda n: open(f'tools/parts/{n}.html').read()
WA = 'https://wa.me/201156802222'
a = lambda s: H.escape(s, quote=True)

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

CO = {'mkt': dict(name='VIVIT-MARKETING', logo='vivit-logo.png', url='/vivit-marketing', theme='#A71A25', p='MKT'),
      'tech': dict(name='VIVIT-TECHNOLOGY', logo='vivit-tech-logo.png', url='/tech', theme='#0B0F14', p='TECH'),
      'hosp': dict(name='VIVIT-HOSPITALITY', logo='vivit-hosp-logo.png', url='/hospitality', theme='#B8832E', p='HOSP'),
      'lobby': dict(name='VIVIT Group', logo='vivit-logo.png', url='/', theme='#7A1420', p='LOBBY')}

def head(co, title, desc):
    c = CO[co]
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Vivit Group", "url": "https://www.vivit-group.com/", "email": "info@vivit-group.com", "telephone": "+201156802222",
          "sameAs": ["https://www.instagram.com/vivit.marketing", "https://www.behance.net/vivitgroup"],
          "address": {"@type": "PostalAddress", "streetAddress": "Westgate Business Hub, Westgate Mall CI-316", "addressLocality": "6th of October City", "addressCountry": "EG"}}
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{a(title)}</title><meta name="description" content="{a(desc)}">
<link rel="canonical" href="https://www.vivit-group.com{c['url']}"><meta name="theme-color" content="{c['theme']}">
<meta property="og:title" content="{a(title)}"><meta property="og:description" content="{a(desc)}"><meta property="og:type" content="website">
<meta property="og:image" content="https://www.vivit-group.com/assets/p/{c['p']}-21.webp"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml"><link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/assets/fonts/montserrat-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/v10.css?v=10">
<script type="application/ld+json">{json.dumps(ld)}</script></head><body data-co="{co}">
<div id="curtain" aria-hidden="true"><img src="/assets/img/vivit-mark.png" width="90" height="90" alt=""></div><div id="arrive" aria-hidden="true"></div>'''

def nav(co, links):
    ls = ''.join(f'<a href="#{h}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</a>' for h, e, ar in links)
    return f'''<div class="prog" id="prog"></div><header class="nav"><div class="wrap">
<a class="logo" href="#top" aria-label="{CO[co]['name']}"><img src="/assets/img/{CO[co]['logo']}" height="36" alt="{CO[co]['name']}"></a>
<nav class="links">{ls}</nav>
<div class="right"><a class="lobbybtn" href="/" data-go="lobby"><i><b></b><b></b><b></b></i>{sp('Lobby','اللوبي')}</a><button class="lang" aria-label="Language">EN</button>
<a class="btn talk" href="#contact" style="padding:9px 14px">{sp("Let's talk","خلينا نتكلم")}</a></div></div></header>'''

def hero(co, n, h_en, h_ar, lede_en, lede_ar, chips, cta1, cta2, kick):
    p = CO[co]['p']
    ch = ''.join(f'<span data-en="{a(e)}" data-ar="{a(ar)}">{ar}</span>' for e, ar in chips)
    return f'''<main id="top"><section class="hero"><picture>
<source media="(orientation:portrait) and (max-width:600px)" srcset="/assets/p/{p}-02-9x16.webp"><source media="(orientation:portrait)" srcset="/assets/p/{p}-02-4x5.webp">
<source media="(min-width:1700px)" srcset="/assets/p/{p}-01-21x9.webp"><img src="/assets/p/{p}-01-16x9.webp" width="1600" height="900" alt="" fetchpriority="high" decoding="async"></picture>
<div class="wrap"><div class="tx">{tx('span', kick[0], kick[1], 'kick')}<h1 class="h h1" style="margin-top:16px" data-en="{a(h_en)}" data-ar="{a(h_ar)}">{h_ar}</h1>
{tx('p', lede_en, lede_ar)}<div class="cta"><a class="btn" href="#contact">{sp(*cta1)}</a><a class="btn alt" href="{cta2[2]}">{sp(cta2[0], cta2[1])}</a></div>
<div class="chips">{ch}</div></div></div></section>'''

def strip(co, i):
    p = CO[co]['p']; sid = f'{p}-1{i}'
    im = I(sid, alt='')
    return f'<div class="strip" aria-hidden="true"><div>{im*4}</div></div>'

def full(co, i, en, ar, extra=''):
    p = CO[co]['p']
    mob = f'<source media="(max-width:700px)" srcset="/assets/p/{p}-{i}-9x16.webp">'
    return f'''<section class="full"><picture>{mob}<img src="/assets/p/{p}-{i}-16x9.webp" width="1600" height="900" alt="" loading="lazy" decoding="async"></picture>
<div class="wrap">{hh('h2','h2',en,ar)}{extra}</div></section>'''

def head_block(kick, en, ar):
    return f'<div class="head rv">{tx("span", kick[0], kick[1], "kick")}{hh("h2","h2",en,ar)}</div>'

def faq(items, ids=None):
    out = ''.join(f'<details class="rv"><summary data-en="{a(qe)}" data-ar="{a(qa)}">{qa}</summary><p data-en="{a(ae)}" data-ar="{a(aa)}">{aa}</p></details>' for qe, qa, ae, aa in items)
    return f'<section class="sec" id="faq"><div class="wrap">{head_block(("FAQ","أسئلة"),"Questions, <em>answered.</em>","أسئلة، <em>وإجابات.</em>")}<div class="fl">{out}</div></div></section>'

def pendvideo(chips):
    cs = ''.join(f'<a href="{h}">{sp(e, ar)}</a>' for h, e, ar in chips)
    return f'''<section class="pend vid" id="wegot"><div class="pt">{tx('span','What do you need?','محتاج إيه؟','kick')}</div><video src="/assets/vid/VID-06.mp4" poster="/assets/p/MKT-29.webp" muted loop playsinline preload="none" data-play aria-label="We got you"></video><div class="pchips">{cs}</div></section>'''

def pendulum(words, chips):
    if hasv('VID-06'): return pendvideo(chips)
    wd = json.dumps(words, ensure_ascii=False); yd = json.dumps(['We got you.', 'إحنا معاك.'], ensure_ascii=False)
    cs = ''.join(f'<a href="{h}">{sp(e, ar)}</a>' for h, e, ar in chips)
    return f'''<section class="pend" id="wegot" data-words='{a(wd)}' data-you='{a(yd)}'><div class="pt">{tx('span','What do you need?','محتاج إيه؟','kick')}</div><div class="bgw" aria-hidden="true">WE GOT YOU</div>
<div class="pv">{I('MKT-29-cut','','')}<div class="sg"></div></div><div class="pchips">{cs}</div></section>'''

def vid(n, still, alt='', cls=''):
    """video if the rendered clip exists, otherwise the still (so the page is complete either way)"""
    if hasv(n): return f'<video{" class=%s" % cls if cls else ""} src="/assets/vid/{n}.mp4" poster="/assets/p/{still}.webp" muted loop playsinline preload="none" data-play aria-label="{a(alt)}"></video>'
    return I(still, cls, alt)

def contact(co, h_en, h_ar, opts):
    o = ''.join(f'<option value="{a(v)}" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</option>' for v, e, ar in opts)
    p = CO[co]['p']
    return f'''<section class="sec a" id="contact"><div class="wrap cg"><div>{tx("span","Let's start","يلا نبدأ","kick")}{hh("h2","h2",h_en,h_ar)}
<form id="cf" class="cf"><input name="n" required data-ph-en="Name" data-ph-ar="الاسم" placeholder="الاسم"><input name="c" data-ph-en="Company" data-ph-ar="الشركة" placeholder="الشركة"><select name="s">{o}</select>
<textarea name="m" rows="3" data-ph-en="What do you need?" data-ph-ar="محتاج إيه؟" placeholder="محتاج إيه؟"></textarea><button class="btn alt" type="submit">{sp("Send on WhatsApp","ابعت على واتساب")}</button></form>
<p class="addr">West Gate Mall, CI-316, 6th of October City<br><a href="mailto:info@vivit-group.com">info@vivit-group.com</a> · <a href="{WA}" target="_blank" rel="noopener">+20 115 680 2222</a><br>
<a href="https://www.instagram.com/vivit.marketing" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.linkedin.com/company/vivit-mark" target="_blank" rel="noopener">LinkedIn</a> · <a href="https://www.behance.net/vivitgroup" target="_blank" rel="noopener">Behance</a></p></div>
<div class="rv">{vid('VID-10-'+p, p+'-20')}</div></div></section>'''

def floors(here):
    items = [('hosp', '3', 'VIVIT HOSPITALITY', 'We manage the stay', 'بنـدير الإقامة'), ('tech', '2', 'VIVIT TECH', 'We build the system', 'بنبني السيستم'), ('mkt', '1', 'VIVIT MARKETING', 'We bring it to the world', 'بنوصّلك للعالم')]
    out = ''.join(f'<a class="fb {co}{" here" if co == here else ""}" href="{CO[co]["url"]}" data-go="{co}"><span class="num">{n}</span><span><b>{nm}</b>{sp(e, ar)}</span></a>' for co, n, nm, e, ar in items)
    return f'''<section class="floors"><div class="wrap">{hh('h2','h2','Other floors','أدوار تانية')}<div class="flrs">{out}</div>
<p style="margin-top:22px"><a class="btn alt" href="/" data-go="lobby">{sp("↑ Back to the lobby","↑ ارجع للّوبي")}</a></p></div></section>
<footer class="foot"><div class="wrap"><span>© VIVIT Group · West Gate Mall, 6th of October City, Egypt</span><span><a href="/privacy">Privacy</a> · <a href="/terms">Terms</a></span></div></footer>
<div class="stk"><a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a class="btn alt" href="#contact">{sp("Let's talk","خلينا نتكلم")}</a></div><div class="lb" id="lb"><button aria-label="Close">×</button><img alt=""></div>'''

def tail(): return '</main><script src="/assets/v10.js?v=10" defer></script></body></html>'

def process(p, steps, ids):
    li = ''.join(f'<li class="card rv" style="--d:{k*.07:.2f}s">{I(ids[k],"",f"")}<div class="tb"><span class="no">{no}</span><h3 data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h3><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p></div></li>' for k, (no, e, ar, de, da) in enumerate(steps))
    return f'<ol class="proc" style="padding:0">{li}</ol>'

# ---------- real content parsed from approved parts ----------
RES = PART('results')
TMS = re.findall(r'<blockquote[^>]*><p data-en="([^"]*)" data-ar="([^"]*)">[^<]*</p><cite>([^<]*)</cite>', RES)
TRAIL = re.findall(r'<a class="rc" href="([^"]+)"[^>]*><div class="bro "><div class="bb"><i></i><i></i><i></i><u>([^<]*)</u></div><img src="([^"]+)" alt="[^"]*" loading="lazy"></div><div class="rt"><b>([^<]*)</b><span>([^<]*)</span>', PART('tech'))
UNITS = re.findall(r'<a class="ab rv" href="([^"]+)"[^>]*><div class="sc"><b>([^<]*)</b><span>([^<]*)</span></div><h3>([^<]*)</h3><p>([^<]*)</p><em>([^<]*)</em>', PART('hospitality'))

def tms_html():
    c = ''.join(f'<blockquote class="card rv" style="--d:{i*.07:.2f}s"><p data-en="{e}" data-ar="{ar}">{ar}</p><cite>{ci}</cite></blockquote>' for i, (e, ar, ci) in enumerate(TMS))
    return f'<div class="tms">{c}</div>'

def stats(items):
    c = ''.join(f'<div class="stat rv" style="--d:{i*.08:.2f}s"><div class="n" data-count="{n}" data-dec="{d}" data-pre="{pre}" data-suf="{suf}">{pre}0{suf}</div><div class="l" data-en="{a(e)}" data-ar="{a(ar)}">{ar}</div></div>' for i, (n, d, pre, suf, e, ar) in enumerate(items))
    return f'<div class="stats">{c}</div>'

# ================================================================== LOBBY
def build_lobby():
    h = head('lobby', 'VIVIT Group | Marketing, Technology & Hospitality — Egypt', 'VIVIT Group — three floors, one group: VIVIT-MARKETING, VIVIT-TECHNOLOGY and VIVIT-HOSPITALITY. Take the elevator.')
    names = {'hosp': 'HOSPITALITY', 'tech': 'TECHNOLOGY', 'mkt': 'MARKETING'}
    bts = ''.join(f'<button class="bt" data-co="{c}" aria-label="Floor {n} — {names[c]}"><span>{names[c]}</span></button>' for c, n in (('hosp', 3), ('tech', 2), ('mkt', 1)))
    ride = all(hasv(f'VID-0{k}-16x9') and hasv(f'VID-0{k}-9x16') for k in (3, 4, 5))
    intro = f'<div id="intro"><video src="/assets/vid/VID-02.mp4" poster="/assets/p/LOBBY-01-9x16.webp" muted playsinline preload="auto"></video><button class="skipi" data-en="Skip ›" data-ar="‹ تخطّي">‹ تخطّي</button></div>' if hasv('VID-02') else ''
    h += f'''<main class="lobby" id="top"{' data-ride="1"' if ride else ''}><picture class="wall"><source media="(max-width:760px)" srcset="/assets/p/LOBBY-01-9x16.webp"><img src="/assets/p/LOBBY-01-16x9.webp" width="1600" height="900" alt="" fetchpriority="high"></picture>
<div class="top"><img src="/assets/img/vivit-logo.png" height="44" alt="VIVIT Group"><button class="lang">EN</button></div>
<div class="say">{hh('h1','h','Three floors. <em>One group.</em>','تلات أدوار. <em>مجموعة واحدة.</em>')}{tx('p','Marketing, technology and hospitality under one roof. Press a floor.','تسويق وتكنولوجيا وضيافة تحت سقف واحد. اضغط على الدور.')}
<div class="skip"><a id="cont" hidden href="#"><span data-en="Continue to" data-ar="كمّل على">كمّل على</span> <b></b></a><a href="/vivit-marketing" data-go="mkt">Marketing</a><a href="/tech" data-go="tech">Technology</a><a href="/hospitality" data-go="hosp">Hospitality</a></div></div>
<div class="panel" role="group" aria-label="Elevator floors">{I('LOBBY-02','on','',True,' data-s="off"')}{I('LOBBY-03','','',False,' data-s="hosp"')}{I('LOBBY-04','','',False,' data-s="tech"')}{I('LOBBY-05','','',False,' data-s="mkt"')}
<div class="lcd" aria-live="polite">طالع؟</div>{bts}</div>
<div class="hint" data-en="Press 1, 2 or 3" data-ar="اضغط ١ أو ٢ أو ٣">اضغط ١ أو ٢ أو ٣</div><div id="ride"></div>{intro}</main>
<div class="sr"><h2>VIVIT Group</h2><p>VIVIT Group is an Egyptian group of three divisions: VIVIT-MARKETING (strategy, content, performance, production, SEO/GEO/AEO), VIVIT-TECHNOLOGY (websites, apps, ERP, chatbots, AI assistants) and VIVIT-HOSPITALITY (management of hotel units, apartments and villas). Office: West Gate Mall, 6th of October City, Egypt.</p><a href="/vivit-marketing">VIVIT Marketing</a><a href="/tech">VIVIT Technology</a><a href="/hospitality">VIVIT Hospitality</a></div>
<script src="/assets/v10.js?v=10" defer></script></body></html>'''
    open('index.html', 'w').write(h)

# ================================================================== MARKETING
SERV = [  # (id, stage, en, ar, desc_en, desc_ar)
 ('01', 'think', 'Marketing strategy', 'استراتيجية تسويق', 'Who to win, where, and why you.', 'تكسب مين، فين، وليه إنت.'),
 ('02', 'think', 'Marketing plan', 'خطة تسويق', 'Channels, budget and a calendar you can follow.', 'قنوات وميزانية وتقويم تمشي عليه.'),
 ('03', 'think', 'Content strategy', 'استراتيجية محتوى', 'The voice and pillars your brand keeps.', 'صوت براندك وأعمدة المحتوى.'),
 ('04', 'think', 'Content plan', 'خطة محتوى', 'Every post planned, written and scheduled.', 'كل بوست متخطط ومكتوب ومجدول.'),
 ('05', 'reach', 'Performance ads', 'إعلانات أداء', 'Meta, Google, TikTok — measured on sales.', 'ميتا وجوجل وتيك توك — بتتقاس بالمبيعات.'),
 ('06', 'make', 'Videography', 'تصوير فيديو', 'Reels and films shot and edited in-house.', 'ريلز وأفلام تصوير ومونتاج جوه الشركة.'),
 ('07', 'reach', 'PR & media', 'علاقات عامة وإعلام', 'Press coverage and the right voices.', 'تغطية صحفية وأصوات مؤثرة.'),
 ('08', 'ground', 'Events', 'فعاليات', 'Launches and events people remember.', 'إطلاقات وفعاليات الناس بتفتكرها.'),
 ('09', 'make', 'Media production', 'إنتاج إعلامي', 'TV, digital and outdoor production.', 'إنتاج تلفزيوني ورقمي وإعلانات طرق.'),
 ('10', 'ground', 'Activations', 'أكتفيشنز', 'Clubs, gatherings and live brand moments.', 'نوادي وتجمعات ولحظات براند حيّة.'),
 ('11', 'ground', 'Booths', 'بوثات', 'Booth design and build, start to finish.', 'تصميم وتنفيذ بوثات من الأول للآخر.'),
 ('12', 'reach', 'SEO', 'SEO', 'Be found on Google when it counts.', 'تظهر على جوجل وقت ما يهم.'),
 ('13', 'reach', 'GEO', 'GEO', 'Show up inside AI answers.', 'تظهر جوه إجابات الذكاء الاصطناعي.'),
 ('14', 'reach', 'AEO', 'AEO', 'Be the answer search engines quote.', 'تبقى الإجابة اللي محركات البحث بتقتبسها.'),
 ('15', 'reach', 'ChatGPT ads', 'إعلانات ChatGPT', 'Early ads where people ask AI.', 'إعلانات بدري في المكان اللي الناس بتسأل فيه الـAI.'),
 ('16', 'make', 'Branding', 'هوية بصرية', 'Logo, colors and a system that scales.', 'لوجو وألوان وسيستم يكبر معاك.')]

def board(rows):
    """split-flap results board: letters flip onto the real blank board photo (>=760px); stat counters below that"""
    cells = ''
    for r, t in enumerate(rows):
        t = t.upper().ljust(13)[:13]
        for c, ch in enumerate(t):
            cells += f'<i style="--d:{(r*13+c)*.022:.2f}s">{a(ch) if ch != " " else "&nbsp;"}</i>'
    return f'<div class="rboard rv"><picture>{I("MKT-32","","")}</picture><div class="fl13" aria-hidden="true">{cells}</div></div>'

def build_mkt():
    co = 'mkt'
    h = head(co, 'VIVIT-MARKETING | Marketing agency in Egypt — strategy, content, performance',
             'VIVIT-MARKETING — strategy, content, performance marketing, production, PR and SEO/GEO/AEO for brands in Egypt and Saudi Arabia.')
    h += nav(co, [('services', 'Services', 'خدماتنا'), ('work', 'Work', 'شغلنا'), ('results', 'Results', 'النتايج'), ('process', 'Process', 'طريقتنا'), ('faq', 'FAQ', 'أسئلة')])
    h += hero(co, 1, 'Marketing brings it <em>to the world.</em>', 'التسويق بيوصّلك <em>للعالم.</em>',
              'Strategy, content, performance and production — one team that turns your brand into the one people choose.',
              'استراتيجية ومحتوى وإعلانات وإنتاج — فريق واحد بيخلّي براندك هو اللي الناس بتختاره.',
              [('Strategy', 'استراتيجية'), ('Content', 'محتوى'), ('Performance', 'أداء'), ('Production', 'إنتاج')],
              ('Book an intro meeting', 'احجز اجتماع تعريفي'), ('See the work', 'شوف شغلنا', '#work'), ('Floor 1 · Marketing', 'الدور ١ · تسويق'))
    h += strip(co, 0)
    # newspaper (VID-01 replaces the still when rendered)
    if hasv('VID-01'): np_media = vid('VID-01', 'MKT-22', 'Are you VIVIT?')
    else: np_media = f'<div class="kbw">{I("MKT-22","","Woman reading a blank newspaper")}<div class="paper" aria-hidden="true"><b>ARE YOU<br>VIVIT?</b><i></i><i></i><i></i></div></div>'
    h += f'''<section class="sec a"><div class="wrap np"><div class="rv vframe">{np_media}</div><div class="rv">{hh('h2','big','Are you<i>VIVIT?</i>','إنت<i>VIVIT؟</i>')}
{tx('p','Strategy. Marketing. Growth. One team under one roof.','استراتيجية. تسويق. نمو. فريق واحد تحت سقف واحد.','',"style='margin-top:22px;font-weight:700;font-size:1.2em'")}</div></div></section>'''
    # signal row: real objects
    objs = [('MKT-23', 'Idea', 'فكرة'), ('MKT-25', 'Production', 'إنتاج'), ('MKT-26', 'Your voice', 'صوتك'), ('MKT-27', 'Events', 'فعاليات'), ('MKT-28', 'The world', 'العالم')]
    sg = ''.join(f'<figure class="sig rv" style="--d:{i*.12:.2f}s">{vid("VID-07", o) if o == "MKT-23" else I(o,"","")}<figcaption data-en="{a(e)}" data-ar="{a(ar)}">{ar}</figcaption></figure>' for i, (o, e, ar) in enumerate(objs))
    h += f'<section class="sec" id="signal"><div class="wrap">{head_block(("The signal","الإشارة"),"One thread <em>to the world.</em>","خيط واحد <em>لحد العالم.</em>")}<div class="sigrow">{sg}</div></div></section>'
    h += full(co, 14, 'One idea. <em>Out loud.</em>', 'فكرة واحدة. <em>بصوت عالي.</em>')
    # services
    chips = [('all', 'All', 'الكل'), ('think', 'Think', 'فكّر'), ('make', 'Make', 'اعمل'), ('reach', 'Reach', 'وصّل'), ('ground', 'On the ground', 'على الأرض')]
    ch = ''.join(f'<button class="fchip{" on" if k==0 else ""}" data-f="{f}" data-en="{e}" data-ar="{ar}">{ar}</button>' for k, (f, e, ar) in enumerate(chips))
    cards = ''
    for i, st, e, ar, de, da in SERV:
        cards += f'<a class="card svc" href="#contact" data-st="{st}" data-name="{a(e)}"><div class="ic">{I("MKT-33-"+i,"",e)}<em>{i}</em></div><div class="tb"><h3 data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h3><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p></div></a>'
    h += f'<section class="sec d" id="services"><div class="wrap">{head_block(("16 services","١٦ خدمة"),"From the first idea <em>to the last headline.</em>","من أول فكرة <em>لآخر عنوان.</em>")}<div class="chipsrow">{ch}</div><div class="sgrid">{cards}</div></div></section>'
    h += strip(co, 1)
    # results: split-flap board (desktop) / counters (mobile) + testimonials
    caps = [('+335%', 'TNG — sales in 3 months', 'TNG — مبيعات في ٣ شهور'), ('29.7x', 'SEAS — return on ad spend', 'SEAS — عائد على الإعلان'), ('1,666', 'leads generated', 'عميل محتمل'), ('309K', 'views on one reel (Moru)', 'مشاهدة على ريل واحد (Moru)')]
    cp = ''.join(f'<div class="rc2 rv" style="--d:{k*.08:.2f}s"><b>{n}</b><span data-en="{a(e)}" data-ar="{a(ar)}">{ar}</span></div>' for k, (n, e, ar) in enumerate(caps))
    h += f'<section class="sec" id="results"><div class="wrap">{head_block(("Results","النتايج"),"Numbers, <em>not promises.</em>","أرقام، <em>مش وعود.</em>")}' + board(['Results', 'Sales +335%', 'ROAS 29.7X', 'Leads 1666', 'Views 309K']) + f'<div class="rcaps">{cp}</div>' + tms_html() + '</div></section>'
    # posters = framed prints
    words = [('IDEA', 'فكرة'), ('TARGET', 'هدف'), ('LOUD', 'صوت'), ('GROWTH', 'نمو'), ('LOVE', 'حب'), ('DEAL', 'صفقة'), ('PLAN', 'خطة'), ('PLAY', 'شغّل'), ('STAR', 'نجمة'), ('OPEN', 'افتح'), ('WIN', 'كسب'), ('FIND', 'دوّر')]
    pw = ''.join(f'<figure class="pw rv" style="--d:{k*.04:.2f}s">{I(f"MKT-30-{k+1:02d}","","")}<b data-en="{e}" data-ar="{ar}">{ar}</b></figure>' for k, (e, ar) in enumerate(words))
    h += f'<section class="sec a" id="posters"><div class="wrap">{head_block(("The gallery","المعرض"),"Ideas worth <em>framing.</em>","أفكار تستاهل <em>تتعلّق.</em>")}<div class="pwall">{pw}</div></div></section>'
    # work
    wk = [('MKT-31-01', 'COSMETICS', 'مستحضرات تجميل', 'TNG — +335% sales in 3 months.', 'TNG — +٣٣٥٪ مبيعات في ٣ شهور.'), ('MKT-31-02', 'FABRICS', 'أقمشة', 'Bin Siddiq — carousels in Saudi colloquial.', 'بن صديق — كاروسيل بلهجة سعودية.'),
          ('MKT-31-03', 'RETAIL', 'تجزئة', 'Stores that sell online and on foot.', 'متاجر بتبيع أونلاين وعلى الأرض.'), ('MKT-31-04', 'SOCIAL', 'سوشيال', 'Content that gets saved and shared.', 'محتوى بيتحفظ وبيتشير.'),
          ('MKT-31-05', 'GROWTH', 'نمو', 'SEAS — 29.7x return on ad spend.', 'SEAS — عائد 29.7 ضعف على الإعلان.'), ('MKT-31-06', 'CAMPAIGNS', 'حملات', 'Launch campaigns, start to finish.', 'حملات إطلاق من الأول للآخر.')]
    wc = ''.join(f'<div class="card wt rv" style="--d:{k*.06:.2f}s">{I(i,"","")}<div><h3 data-en="{e}" data-ar="{ar}">{ar}</h3><p data-en="{de}" data-ar="{da}">{da}</p></div></div>' for k, (i, e, ar, de, da) in enumerate(wk))
    h += f'<section class="sec" id="work"><div class="wrap">{head_block(("Selected work","شغل مختار"),"Accounts we <em>grow.</em>","حسابات <em>بنكبّرها.</em>")}<div class="wk">{wc}</div></div></section>'
    h += pendulum([('Branding', 'براندينج'), ('Ads', 'إعلانات'), ('A website', 'موقع'), ('An app', 'تطبيق'), ('SEO', 'SEO'), ('Content', 'محتوى')],
                  [('#services', 'Branding', 'هوية'), ('#services', 'Ads', 'إعلانات'), ('/tech', 'Website', 'موقع'), ('/tech', 'App', 'تطبيق'), ('#services', 'SEO · GEO · AEO', 'SEO · GEO · AEO'), ('#services', 'Content', 'محتوى')])
    h += full(co, 15, 'Built to <em>be remembered.</em>', 'متعمل <em>عشان يتفتكر.</em>')
    h += f'<section class="sec" id="process"><div class="wrap">{head_block(("How we work","طريقتنا"),"Your first <em>90 days.</em>","أول <em>٩٠ يوم</em> معانا.")}' + process('MKT', [
        ('Days 1–15', 'Discover', 'اكتشف', 'Audit, goals and audience — a clear brief.', 'فحص وأهداف وجمهور — بريف واضح.'), ('Days 16–45', 'Build', 'ابني', 'Strategy, identity and the first content system.', 'استراتيجية وهوية وأول سيستم محتوى.'),
        ('Days 46–75', 'Launch', 'أطلق', 'Content and ads go live and get measured.', 'المحتوى والإعلانات بتنزل وبتتقاس.'), ('Days 76–90', 'Optimize', 'حسّن', 'Double down on what works, cut what does not.', 'نكبّر اللي شغال ونشيل اللي مش شغال.')],
        ['MKT-16', 'MKT-17', 'MKT-18', 'MKT-19']) + '</div></section>'
    h += faq([('What does VIVIT-MARKETING do?', 'VIVIT-MARKETING بتعمل إيه؟', 'Strategy, content, performance marketing, production, PR, events and SEO/GEO/AEO — end to end.', 'استراتيجية ومحتوى وإعلانات أداء وإنتاج وعلاقات عامة وفعاليات وSEO/GEO/AEO — من الأول للآخر.'),
              ('Do you work outside Egypt?', 'بتشتغلوا برة مصر؟', 'Yes — Egypt and Saudi Arabia today, with copy in each market’s dialect.', 'أيوه — مصر والسعودية حالياً، وبنكتب بلهجة كل سوق.'),
              ('How do we start?', 'نبدأ إزاي؟', 'A short intro meeting, then a clear plan for your first 90 days.', 'اجتماع تعريفي قصير وبعدها خطة واضحة لأول ٩٠ يوم.'),
              ('Can you also build the website?', 'ينفع تبنوا الموقع كمان؟', 'Yes. Floor 2 is VIVIT-TECHNOLOGY — same group, same team spirit.', 'أيوه. الدور التاني VIVIT-TECHNOLOGY — نفس المجموعة.')])
    h += contact(co, 'Book an <em>intro meeting.</em>', 'احجز <em>اجتماع تعريفي.</em>', [(e, e, ar) for e, ar in [('Marketing', 'تسويق'), ('Technology', 'تكنولوجيا'), ('Hospitality', 'ضيافة'), ('Not sure yet', 'لسه مش متأكد')]] + [])
    h += floors(co) + tail()
    open('vivit-marketing.html', 'w').write(h)

# ================================================================== TECH
def build_tech():
    co = 'tech'
    h = head(co, 'VIVIT-TECHNOLOGY | Websites, apps, ERP & AI assistants in Egypt',
             'VIVIT-TECHNOLOGY — bilingual websites, mobile apps, ERP systems, chatbots and AI assistants built to work, not just to look good.')
    h += nav(co, [('services', 'Systems', 'السيستمز'), ('platforms', 'Built', 'اللي بنيناه'), ('launch', 'Launch', 'الإطلاق'), ('process', 'Process', 'طريقتنا'), ('faq', 'FAQ', 'أسئلة')])
    h += hero(co, 1, 'We build <em>the future.</em>', 'بنبني <em>المستقبل.</em>', 'Websites, apps, ERP and AI assistants that work on day one — and keep working after launch.',
              'مواقع وتطبيقات وERP ومساعدين ذكاء اصطناعي بتشتغل من أول يوم — وبتفضل شغالة بعد الإطلاق.',
              [('Websites', 'مواقع'), ('Apps', 'تطبيقات'), ('ERP', 'ERP'), ('AI', 'ذكاء اصطناعي')], ('Start a project', 'ابدأ مشروع'), ('See what we built', 'شوف اللي بنيناه', '#platforms'), ('Floor 2 · Technology', 'الدور ٢ · تكنولوجيا'))
    h += strip(co, 0)
    wf = ''.join(I(f'TECH-{22+k}', '', '') for k in range(5))
    wire_media = f'<div class="wire">{vid("VID-08","TECH-22","Wireframe to live")}</div>' if hasv('VID-08') else f'<div class="wire" data-step="900" data-loop="1" data-caps="wcaps">{wf}</div>'
    caps = [('Wireframe', 'رسمة أولية'), ('Layout', 'التصميم'), ('Content', 'المحتوى'), ('Data', 'الداتا'), ('LIVE', 'شغّال')]
    h += f'''<section class="sec" id="wire"><div class="wrap">{head_block(("Wireframe → live","من الرسمة للإطلاق"),"An empty box. <em>A live product.</em>","صندوق فاضي. <em>ومنتج شغّال.</em>")}
{wire_media}<div class="wcap" id="wcaps">{''.join(f'<span data-en="{e}" data-ar="{ar}">{ar}</span>' for e, ar in caps)}</div></div></section>'''
    lines = [{'k': 'cmd', 't': 'vivit new --client you'}, {'k': 'dim', 't': '› discovery · goals · users ........ done'}, {'k': 'cmd', 't': 'vivit build --site --app --ai'}, {'k': 'ok', 't': '✓ bilingual website (AR/EN)'}, {'k': 'ok', 't': '✓ mobile app (iOS · Android)'},
             {'k': 'ok', 't': '✓ ERP modules + dashboards'}, {'k': 'ok', 't': '✓ chatbot trained on your data'}, {'k': 'cmd', 't': 'vivit launch --support 24/7'}, {'k': 'ok', 't': '● LIVE — and we stay on call.'}]
    h += f'<section class="sec d" id="pitch"><div class="wrap">{head_block(("The pitch","العرض"),"One command. <em>Whole product.</em>","أمر واحد. <em>منتج كامل.</em>")}<div class="monitor rv">{I("TECH-31","","")}<div class="term" data-lines=\'{a(json.dumps(lines))}\'><div class="tb"><i></i><i></i><i></i></div><div class="tbody"></div></div></div></div></section>'
    h += strip(co, 1)
    sv = [('01', 'Websites', 'مواقع', 'Fast bilingual sites and stores built to convert.', 'مواقع ومتاجر سريعة بلغتين، متبنية عشان تبيع.'), ('02', 'Mobile apps', 'تطبيقات موبايل', 'iOS and Android apps your customers keep using.', 'تطبيقات iOS وأندرويد العملاء بيفضلوا يستخدموها.'),
          ('03', 'ERP & automation', 'ERP وأتمتة', 'Systems that run orders, stock, staff and money.', 'سيستمز بتدير الأوردرات والمخزون والفريق والفلوس.'), ('04', 'Security & hosting', 'أمان واستضافة', 'Secure hosting, backups and uptime you can count on.', 'استضافة آمنة ونسخ احتياطي وشغل مستمر.'),
          ('05', 'Chatbots & AI', 'شات بوت وAI', 'Assistants that answer customers 24/7 in their language.', 'مساعدين بيردّوا على العملاء ٢٤/٧ بلغتهم.'), ('06', 'Dashboards', 'لوحات بيانات', 'Your numbers, live, on one screen.', 'أرقامك لايف على شاشة واحدة.')]
    cs = ''.join(f'<a class="card svc" href="#contact" data-name="{a(e)}" data-st="x"><div class="ic">{I("TECH-34-"+i,"",e)}<em>{i}</em></div><div class="tb"><h3 data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h3><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p></div></a>' for i, e, ar, de, da in sv)
    h += f'<section class="sec" id="services"><div class="wrap">{head_block(("What we build","اللي بنبنيه"),"Systems that <em>actually sell.</em>","سيستمز <em>بتبيع فعلاً.</em>")}<div class="sgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))">{cs}</div></div></section>'
    bl = [('01', 'Website', 'موقع', -6), ('02', 'App', 'تطبيق', 5), ('03', 'ERP', 'ERP', -4), ('04', 'Chatbot', 'شات بوت', 6), ('05', 'Automation', 'أتمتة', -5), ('06', 'Dashboard', 'داشبورد', 4)]
    bs = ''.join(f'<div class="blk" style="--d:{k*.12:.2f}s;--r:{r}deg">{I("TECH-27-"+i,"",e)}<b data-en="{e}" data-ar="{ar}">{ar}</b></div>' for k, (i, e, ar, r) in enumerate(bl))
    h += f'<section class="sec a" id="stack"><div class="wrap">{head_block(("The stack","الستاك"),"Block by block. <em>Built to last.</em>","حتة حتة. <em>متبني يدوم.</em>")}<div class="stackw">{bs}</div></div></section>'
    h += full(co, 14, 'Ship it. <em>Then keep shipping.</em>', 'اطلقه. <em>وكمّل تطوّر.</em>')
    trio = [('TECH-28', 'Built on site', 'بنبني على الأرض', 'Block by block, with weekly demos.', 'حتة حتة، بديمو أسبوعي.'), ('TECH-29', 'Connected city', 'مدينة متصلة', 'Every system talks to the others.', 'كل سيستم بيكلّم اللي جنبه.'), ('TECH-30', 'Every device', 'كل جهاز', 'Laptop, phone, watch — one product.', 'لاب توب وموبايل وساعة — منتج واحد.')]
    h += f'<section class="sec" id="worlds"><div class="wrap"><div class="trio">' + ''.join(f'<figure class="card rv" style="--d:{k*.1:.2f}s">{I(i,"","")}<figcaption><b data-en="{a(e)}" data-ar="{a(ar)}">{ar}</b><span data-en="{a(de)}" data-ar="{a(da)}">{da}</span></figcaption></figure>' for k, (i, e, ar, de, da) in enumerate(trio)) + '</div></div></section>'
    tr = ''.join(f'<a class="card wt shot rv" href="{href}" target="_blank" rel="noopener" style="--d:{i*.06:.2f}s"><div class="bb"><i></i><i></i><i></i><u>{dom}</u></div><img src="/{img}" width="800" height="500" alt="{a(nm)} screenshot" loading="lazy" decoding="async"><div style="background:var(--bg2);color:var(--ink);border-top:var(--bw) solid var(--ink)"><h3>{nm}</h3><p>{sub}</p></div></a>' for i, (href, dom, img, nm, sub) in enumerate(TRAIL))
    h += f'<section class="sec d" id="platforms"><div class="wrap">{head_block(("Built by us","اللي بنيناه"),"Platforms <em>in the wild.</em>","منصات <em>شغالة فعلاً.</em>")}<div class="wk">{tr}</div></div></section>'
    ck = [('Domain + SSL', 'الدومين وSSL'), ('Speed & SEO check', 'فحص السرعة وSEO'), ('Mobile + RTL test', 'اختبار الموبايل وRTL'), ('Payments & forms', 'الدفع والفورمز'), ('Backups on', 'النسخ الاحتياطي'), ('Go live', 'إطلاق')]
    cl = ''.join(f'<li data-en="{e}" data-ar="{ar}">{ar}</li>' for e, ar in ck)
    h += f'<section class="sec" id="launch"><div class="wrap">{head_block(("Launch checklist","قايمة الإطلاق"),"Nothing ships <em>unchecked.</em>","مفيش حاجة بتطلع <em>من غير فحص.</em>")}<div class="lg2"><div class="card rv">{I("TECH-33","","")}</div><ul>{cl}</ul></div><div class="rks">{''.join(f'<figure class="rv" style="--d:{k*.12:.2f}s">{I("TECH-32-0"+str(k+1),"","")}<figcaption data-en="{e}" data-ar="{ar}">{ar}</figcaption></figure>' for k,(e,ar) in enumerate([('T-minus 10','قبل الإطلاق'),('Ignition','الإشعال'),('Lift-off','انطلاق')]))}</div></div></section>'
    h += f'<section class="sec a" id="process"><div class="wrap">{head_block(("How we build","طريقتنا"),"From idea <em>to live.</em>","من الفكرة <em>للإطلاق.</em>")}' + process('TECH', [
        ('Week 1', 'Discover', 'اكتشف', 'Goals, users, scope — a clear brief before a line of code.', 'أهداف ومستخدمين ونطاق — بريف واضح قبل أول سطر كود.'), ('Weeks 2–3', 'Design', 'صمّم', 'Wireframes, UI and flows you approve first.', 'رسمات وتصميم وتدفقات بتوافق عليها الأول.'),
        ('Weeks 4–7', 'Build', 'ابني', 'Sprints with weekly demos. You see it grow.', 'سبرنتات وديمو أسبوعي. بتشوفه وهو بيكبر.'), ('Launch +', 'Launch & support', 'أطلق وادعم', 'Go live, monitor, fix, improve — we stay on call.', 'إطلاق ومراقبة وتحسين — وإحنا معاك.')],
        ['TECH-16', 'TECH-17', 'TECH-18', 'TECH-19']) + '</div></section>'
    h += full(co, 15, 'Built once. <em>Runs everywhere.</em>', 'بنبني مرة. <em>وبيشتغل في كل حتة.</em>')
    h += faq([('What do you build?', 'بتبنوا إيه؟', 'Bilingual websites and stores, mobile apps, ERP systems, chatbots and AI assistants.', 'مواقع ومتاجر بلغتين وتطبيقات موبايل وسيستم ERP وشات بوت ومساعدين ذكاء اصطناعي.'),
              ('How long does a website take?', 'الموقع بياخد قد إيه؟', 'Most business sites go live in 3–6 weeks, depending on scope.', 'أغلب مواقع الشركات بتطلع في ٣–٦ أسابيع حسب النطاق.'),
              ('Do you support the system after launch?', 'بتدعموا السيستم بعد الإطلاق؟', 'Yes — hosting, monitoring, fixes and improvements are part of how we work.', 'أيوه — الاستضافة والمراقبة والإصلاح والتحسين جزء من شغلنا.'),
              ('Can you also market it?', 'ينفع تسوّقوه كمان؟', 'Yes. Floor 1 is VIVIT-MARKETING — same group, same team spirit.', 'أيوه. الدور الأول VIVIT-MARKETING — نفس المجموعة.')])
    h += contact(co, 'Start your <em>project.</em>', 'ابدأ <em>مشروعك.</em>', [(e, e, ar) for e, ar in [('Technology', 'تكنولوجيا'), ('Marketing', 'تسويق'), ('Hospitality', 'ضيافة'), ('Not sure yet', 'لسه مش متأكد')]])
    h += floors(co) + tail()
    open('tech.html', 'w').write(h)

# ================================================================== HOSPITALITY
def build_hosp():
    co = 'hosp'
    h = head(co, 'VIVIT-HOSPITALITY | Hotel unit, apartment & villa management in Egypt',
             'VIVIT-HOSPITALITY — we manage short-stay apartments and villas: guests, cleaning, pricing, reviews and reports. You enjoy the income.')
    h += nav(co, [('door', 'The key', 'المفتاح'), ('handle', 'We handle', 'بنتولّى'), ('units', 'Units', 'وحدات'), ('process', 'Process', 'طريقتنا'), ('faq', 'FAQ', 'أسئلة')])
    h += hero(co, 1, 'We manage the stay. <em>You enjoy the income.</em>', 'إحنا بنـدير الإقامة. <em>وإنت بتاخد العائد.</em>', 'Guests, cleaning, pricing, reviews and reports for your apartments and villas — handled end to end.',
              'ضيوف ونضافة وتسعير وتقييمات وتقارير لشققك وفيلاتك — من الأول للآخر.', [('Guests', 'ضيوف'), ('Cleaning', 'نضافة'), ('Pricing', 'تسعير'), ('Reports', 'تقارير')],
              ('Manage my unit', 'دير وحدتي'), ('See the units', 'شوف الوحدات', '#units'), ('Floor 3 · Hospitality', 'الدور ٣ · ضيافة'))
    h += strip(co, 0)
    fr = ''.join(I(f'HOSP-22-0{k}', '', '') for k in range(1, 9))
    door_media = f'<div class="door">{vid("VID-09","HOSP-22-03","The key turns, the door opens")}</div>' if hasv('VID-09') else f'<div class="door" data-step="650" data-loop="0">{fr}</div>'
    h += f'''<section class="sec" id="door"><div class="wrap">{head_block(("The key","المفتاح"),"Hand us the key. <em>We open the door.</em>","سلّمنا المفتاح. <em>واحنا نفتح الباب.</em>")}
{door_media}</div></section>'''
    # dollhouse
    boxes = [(x0 - 2, y0 - 2, x1 - x0 + 4, y1 - y0 + 4) for x0, y0, x1, y1 in BX['boxes']]
    ph = [('entrance', 'Entrance', 'المدخل'), ('dining', 'Dining', 'السفرة'), ('livingwide', 'Living', 'الصالة'), ('balconywin', 'Nile view', 'إطلالة النيل'), ('bedroom', 'Bedroom', 'أوضة النوم'), ('hall', 'Hallway', 'الطرقة')]
    rooms = ''.join(f'<div class="rm" data-big="/assets/v/units/{k}-1600.webp" style="left:{x/16:.3f}%;top:{y/9:.3f}%;width:{w/16:.3f}%;height:{hh_/9:.3f}%"><img src="/assets/v/units/{k}-800.webp" alt="{e}" loading="lazy" decoding="async"><span data-en="{e}" data-ar="{ar}">{ar}</span></div>' for (x, y, w, hh_), (k, e, ar) in zip(boxes, ph))
    h += f'<section class="sec a" id="stay"><div class="wrap">{head_block(("Inside a managed stay","جوّه إقامة مُدارة"),"Every room, <em>looked after.</em>","كل أوضة، <em>في إيد أمينة.</em>")}<div class="dh rv">{rooms}{I("HOSP-24","b","")}</div>{tx("p","Tap a room — real photos from a unit we operate.","اضغط على أوضة — صور حقيقية من وحدة بنديرها.","","style=\'text-align:center;margin-top:20px;font-weight:700\'")}</div></section>'
    tg = [('01', 'Beds & linens', 'سراير وفرش'), ('02', 'Towels', 'مناشف'), ('03', 'Cleaning', 'نضافة'), ('04', 'Key handover', 'تسليم المفتاح'), ('05', 'Photos & listing', 'صور وإعلان'), ('06', 'Smart pricing', 'تسعير ذكي'), ('07', 'Guest support', 'دعم الضيوف'), ('08', 'Owner reports', 'تقارير المالك')]
    tgs = ''.join(f'<div class="tag" style="--d:-{k*.4:.1f}s">{I("HOSP-25-tag-"+i,"",e)}<b data-en="{e}" data-ar="{ar}">{ar}</b></div>' for k, (i, e, ar) in enumerate(tg))
    h += f'<section class="sec" id="handle"><div class="wrap">{head_block(("What we handle","اللي بنتولّاه"),"Eight keys. <em>One hand.</em>","٨ مفاتيح. <em>إيد واحدة.</em>")}<div class="card rv">{I("HOSP-25-rack","","")}</div><div class="tags">{tgs}</div></div></section>'
    h += full(co, 14, 'Five stars <em>start at the door.</em>', 'الخمس نجوم <em>بتبدأ من الباب.</em>')
    sv = [('01', 'Unit management', 'إدارة الوحدات', 'Your unit run like a small hotel.', 'وحدتك متدارة زي فندق صغير.'), ('02', 'Housekeeping', 'نضافة وفرش', 'Fresh linens and spotless units every stay.', 'فرش نضيف ووحدة مترتبة مع كل إقامة.'),
          ('03', 'Check-in & out', 'استقبال وتسليم', 'Smooth arrivals and departures, day or night.', 'وصول ومغادرة سلسين، نهار أو ليل.'), ('04', 'Bookings', 'حجوزات', 'Listings, calendars and pricing kept sharp.', 'إعلانات وتقويم وتسعير دايماً محدّثين.'),
          ('05', 'Guest experience', 'تجربة الضيف', 'Fast replies and reviews that sell your unit.', 'ردود سريعة وتقييمات بتبيع وحدتك.'), ('06', 'Owner reports', 'تقارير المالك', 'Income, costs and occupancy — clear, monthly.', 'دخل ومصروفات وإشغال — واضحة كل شهر.')]
    cs = ''.join(f'<a class="card svc" href="#contact" data-name="{a(e)}" data-st="x"><div class="ic">{I("HOSP-28-"+{"01":"06","02":"02","03":"03","04":"04","05":"05","06":"01"}[i],"",e)}<em>{i}</em></div><div class="tb"><h3 data-en="{a(e)}" data-ar="{a(ar)}">{ar}</h3><p data-en="{a(de)}" data-ar="{a(da)}">{da}</p></div></a>' for i, e, ar, de, da in sv)
    h += f'<section class="sec d" id="services"><div class="wrap">{head_block(("Services","الخدمات"),"Hotel standards. <em>Home warmth.</em>","مستوى فندق. <em>ودفا بيت.</em>")}<div class="sgrid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))">{cs}</div></div></section>'
    photos = ['livingwide', 'nile', 'bedroom']
    uc = ''.join(f'<a class="card unit rv" href="{href}" target="_blank" rel="noopener" style="--d:{i*.08:.2f}s"><img src="/assets/v/units/{photos[i%3]}-800.webp" width="800" height="600" alt="" loading="lazy" decoding="async"><div class="tb"><div class="sc">{sc}<span>★ {rv}</span></div><h3>{t}</h3><p>{d}</p></div></a>' for i, (href, sc, rv, t, d, em) in enumerate(UNITS))
    gal = ''.join(f'<img src="/assets/v/units/{k}-800.webp" data-big="/assets/v/units/{k}-1600.webp" width="800" height="600" alt="{e}" loading="lazy" decoding="async">' for k, e in [('sofa', 'Lounge'), ('openplan', 'Open plan'), ('mirror', 'Entrance'), ('balcony', 'Balcony')])
    h += f'<section class="sec" id="units"><div class="wrap">{head_block(("Units we operate","وحدات بندير فيها"),"Real units. <em>Real reviews.</em>","وحدات حقيقية. <em>تقييمات حقيقية.</em>")}<div class="units">{uc}</div><div class="ugal">{gal}</div></div></section>'
    h += f'''<section class="sec a" id="reviews"><div class="wrap"><div class="duo"><div class="card rv">{I("HOSP-26","","")}{tx("h3","Ring the bell. Read the stars.","رنّ الجرس. واقرا النجوم.","h h3")}{tx("p","Fast replies and five-star stays are how a unit earns more.","الردود السريعة والإقامة بخمس نجوم هي اللي بتخلّي الوحدة تكسب أكتر.")}</div>
<div class="card rv">{I("HOSP-27","","")}{tx("h3","HoosBee — launching soon","HoosBee — قريباً","h h3")}{tx("p","A web app to manage short-stay apartments and expenses — built with 5K, marketed by VIVIT.","ويب آب لإدارة الشقق قصيرة الإقامة والمصروفات — بنته 5K وبيسوّقه VIVIT.")}</div></div></div></section>'''
    h += full(co, 15, 'Every detail, <em>handled.</em>', 'كل تفصيلة، <em>في إيد أمينة.</em>')
    h += f'<section class="sec" id="process"><div class="wrap">{head_block(("How we start","طريقتنا"),"From your keys <em>to your income.</em>","من مفاتيحك <em>لعائدك.</em>")}' + process('HOSP', [
        ('Day 1', 'Onboard', 'ابدأ', 'We visit, check the unit and agree the standards.', 'بنزور الوحدة ونتفق على المستوى.'), ('Week 1', 'Prepare & list', 'جهّز وانشر', 'Photos, listing, pricing and house rules ready.', 'صور وإعلان وتسعير وقواعد البيت جاهزين.'),
        ('Every stay', 'Host', 'استضيف', 'Guests, cleaning and support around the clock.', 'ضيوف ونضافة ودعم على مدار الساعة.'), ('Monthly', 'Report & grow', 'قرّر وكبّر', 'A clear report and what we improve next.', 'تقرير واضح وإيه اللي هنحسّنه بعد كده.')],
        ['HOSP-16', 'HOSP-17', 'HOSP-18', 'HOSP-19']) + '</div></section>'
    h += faq([('What does VIVIT-HOSPITALITY manage?', 'VIVIT-HOSPITALITY بتدير إيه؟', 'Short-stay apartments, hotel units and villas — guests, cleaning, pricing, reviews and reports.', 'شقق إقامة قصيرة ووحدات فندقية وفيلات — ضيوف ونضافة وتسعير وتقييمات وتقارير.'),
              ('Where do you operate?', 'بتشتغلوا فين؟', 'Cairo and Giza today, including Nile-view and New Cairo units.', 'القاهرة والجيزة حالياً، منها وحدات على النيل وفي القاهرة الجديدة.'),
              ('Do I stay in control of my unit?', 'هفضل متحكم في وحدتي؟', 'Always. You get clear reports and approve what matters.', 'دايماً. بتاخد تقارير واضحة وبتوافق على المهم.'),
              ('What is HoosBee?', 'يعني إيه HoosBee؟', 'A web app to manage short-stay apartments and expenses — launching soon.', 'ويب آب لإدارة الشقق قصيرة الإقامة والمصروفات — الإطلاق قريباً.')])
    h += contact(co, 'Hand us <em>the keys.</em>', 'سلّمنا <em>المفاتيح.</em>', [(e, e, ar) for e, ar in [('Hospitality', 'ضيافة'), ('Marketing', 'تسويق'), ('Technology', 'تكنولوجيا'), ('Not sure yet', 'لسه مش متأكد')]])
    h += floors(co) + tail()
    open('hospitality.html', 'w').write(h)


# strip ids: *-10 / *-11 are the divider strips
build_lobby(); build_mkt(); build_tech(); build_hosp()
print('ok', len(TMS), len(TRAIL), len(UNITS))
