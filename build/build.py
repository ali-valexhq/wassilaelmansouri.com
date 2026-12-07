# -*- coding: utf-8 -*-
import os, sys, html
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(__file__))
from content import LANGS, PHONE, EMAIL, LINKEDIN, INSTAGRAM

OUT = sys.argv[1]
ACC = "#0F6CBD"
PLUM = "#A4237F"
HERO_BG = "background: #F4F6FD; background-image: radial-gradient(ellipse 60% 70% at 88% 20%, rgba(232,180,215,0.55), transparent 70%), radial-gradient(ellipse 55% 65% at 70% 95%, rgba(150,190,245,0.55), transparent 70%), radial-gradient(ellipse 45% 55% at 0% 0%, rgba(205,222,255,0.6), transparent 70%)"
E = html.escape

SVG = dict(
    call='<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"></path>',
    whatsapp='<path d="M3 21l1.7-4.9A9 9 0 1 1 8 19.4z"></path><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1.2-1.3-1.9-1.1-.9.8a5 5 0 0 1-2.8-2.8l.8-.9-1.1-1.9z"></path>',
    email='<rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="M3 7l9 6 9-6"></path>',
    linkedin='<rect x="3" y="3" width="18" height="18" rx="3"></rect><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"></path>',
    instagram='<rect x="3" y="3" width="18" height="18" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.5" cy="6.5" r="0.6"></circle>',
)

def href(k, L):
    if k == "call": return "tel:" + PHONE
    if k == "whatsapp": return "https://wa.me/" + PHONE.lstrip("+") + "?text=" + quote(L["wa"])
    if k == "email": return "mailto:" + EMAIL + "?subject=" + quote(L["mail_subject"]) + "&body=" + quote(L["mail_body"])
    if k == "linkedin": return LINKEDIN
    if k == "instagram": return INSTAGRAM

def icons(keys, L, theme):
    if theme == "dark":
        st = "border: 1px solid rgba(255,255,255,0.35); color: #FFFFFF; background: transparent"
    else:
        st = "border: 1px solid #C9D8EE; color: " + ACC + "; background: #FFFFFF"
    out = []
    for k in keys:
        tgt = ' target="_blank" rel="noopener noreferrer"'
        out.append(f'<a class="ic" href="{E(href(k, L))}"{tgt} aria-label="{E(L["lbl"][k])}" title="{E(L["lbl"][k])}" style="display: inline-flex; align-items: center; justify-content: center; width: 48px; height: 48px; border-radius: 999px; {st}; text-decoration: none"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{SVG[k]}</svg></a>')
    return '<div style="display: flex; flex-wrap: wrap; gap: 12px">' + "".join(out) + "</div>"

IMGS = ["caftan.jpg", "chiens-1.jpg", "chiens-2.jpg", "trois-roues.jpg", "chiens-3.jpg", "chiens-4.jpg"]
POS = ["50% 20%", "50% 30%", "50% 20%", "50% 40%", "50% 35%", "50% 25%"]

def page(L):
    rtl = L["dir"] == "rtl"
    name = "وسيلة المنصوري" if rtl else "Wassila El Mansouri"
    if rtl:
        fonts = '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">'
        body_font = "'IBM Plex Sans Arabic', Inter, system-ui, sans-serif"; head_font = "'IBM Plex Sans Arabic', sans-serif"
        eyebrow_extra = ""; h1_ls = "0"
    else:
        fonts = '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">'
        body_font = "'Segoe UI Variable Text', 'Segoe UI', Inter, system-ui, sans-serif"; head_font = "'Segoe UI Variable Display', 'Segoe UI', Inter, sans-serif"
        eyebrow_extra = "letter-spacing: 0.08em; text-transform: uppercase;"; h1_ls = "-0.02em"
    ids = ["bio", "expertises", "parcours", "formation", "contact"]
    nav = "".join(f'<a href="#{i}" style="color: #374151; text-decoration: none">{E(t)}</a>' for i, t in zip(ids, L["nav"]))
    sw = []
    for o in LANGS:
        cur = o is L
        sw.append(f'<a href="{o["path"]}" hreflang="{o["lang"]}" lang="{o["lang"]}"' + (' aria-current="page"' if cur else '') +
                  f' style="display: inline-flex; align-items: center; justify-content: center; min-width: 36px; min-height: 36px; padding: 0 8px; border-radius: 8px; text-decoration: none; font-weight: 600; font-size: 14px; {"background: #EBF3FC; color: " + ACC if cur else "color: #4B5563"}">{o["code"]}</a>')
    switch = f'<nav aria-label="{E(L["switch"])}" style="display: flex; gap: 4px">' + "".join(sw) + "</nav>"
    alts = '\n'.join(f'<link rel="alternate" hreflang="{o["lang"]}" href="https://wassilaelmansouri.com{o["path"]}">' for o in LANGS)
    stats = "".join(f'<div><p style="margin: 0; font-family: {head_font}; font-size: 36px; font-weight: 700">{E(v)}</p><p style="margin: 4px 0 0; font-size: 15px; color: #4B5563">{E(l)}</p></div>' for v, l in L["stats"])
    bio = "".join(f'<p style="margin: 0">{E(p)}</p>' for p in L["bio"])
    cards = "".join(f'<div style="background: #F7F5FB; border-radius: 16px; padding: 28px; display: flex; flex-direction: column; gap: 12px"><h3 style="margin: 0; font-size: 21px; font-weight: 600">{E(t)}</h3><p style="margin: 0; font-size: 16px; line-height: 1.6; color: #374151">{E(d)}</p></div>' for t, d in L["exp"])
    jobs = "".join(f'<div style="display: flex; flex-wrap: wrap; gap: 8px 40px; padding: 24px 0; border-top: 1px solid #D1D5DB{"; border-bottom: 1px solid #D1D5DB" if k == len(L["jobs"]) - 1 else ""}"><p style="flex: 1 1 200px; margin: 0; font-size: 15px; font-weight: 600; color: {PLUM}">{E(d)}</p><div style="flex: 999 1 520px; min-width: 0"><h3 style="margin: 0 0 6px; font-size: 20px; font-weight: 600">{E(t)}</h3><p style="margin: 0; font-size: 16px; line-height: 1.6; color: #374151">{E(x)}</p></div></div>' for k, (d, t, x) in enumerate(L["jobs"]))
    edu = "".join(f'<div><h3 style="margin: 0 0 4px; font-size: 19px; font-weight: 600">{E(t)}</h3><p style="margin: 0; font-size: 16px; color: #4B5563">{E(s)}</p></div>' for t, s in L["edu"])
    road = "".join(f'<div style="border: 1px solid #E5E7EB; border-radius: 14px; padding: 20px"><p style="margin: 0 0 6px; font-size: 13px; font-weight: 600; color: {PLUM}">{E(a)}</p><p style="margin: 0; font-size: 15px; line-height: 1.55" dir="ltr">{E(b)}</p></div>' for a, b in L["road"])
    perso = "".join(f'<p style="margin: 0">{E(p)}</p>' for p in L["perso"])
    slides = "\n".join(f'<img class="slide" src="/images/{f}" alt="{E(a)}" loading="lazy" style="flex: 0 0 calc((100% - 32px) / 3); min-width: 0; aspect-ratio: 3 / 4; object-fit: cover; object-position: {p}; border-radius: 16px; display: block">' for f, a, p in zip(IMGS, L["alts"], POS))
    dots = "".join(f'<button type="button" class="car-dot" data-k="{k}" aria-label="{E(L["go"])} {k+1}" style="width: 28px; height: 44px; border: 0; background: transparent; padding: 0; cursor: pointer; display: inline-flex; align-items: center; justify-content: center"><span style="display: block; width: 8px; height: 8px; border-radius: 999px; background: #C7CCD6; transition: all 300ms ease"></span></button>' for k in range(6))
    chev_l = '<path d="M15 18l-6-6 6-6"></path>'; chev_r = '<path d="M9 18l6-6-6-6"></path>'
    prev_icon, next_icon = (chev_r, chev_l) if rtl else (chev_l, chev_r)
    btn = "display: inline-flex; align-items: center; justify-content: center; width: 48px; height: 48px; border-radius: 999px; border: 1px solid #D1D5DB; background: #FFFFFF; color: #111827; cursor: pointer; padding: 0"
    svgw = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    ALL = ["call", "whatsapp", "email", "linkedin", "instagram"]
    sec = "max-width: 1120px; margin: 0 auto; padding: 88px 32px"
    return f'''<!doctype html>
<html lang="{L["lang"]}" dir="{L["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(L["title"])}</title>
<meta name="description" content="{E(L["desc"])}">
<meta property="og:title" content="{E(L["title"])}">
<meta property="og:description" content="{E(L["desc"])}">
<meta property="og:image" content="https://wassilaelmansouri.com/images/wassila-portrait.webp">
<meta property="og:url" content="https://wassilaelmansouri.com{L["path"]}">
<link rel="canonical" href="https://wassilaelmansouri.com{L["path"]}">
{alts}
<link rel="preconnect" href="https://fonts.googleapis.com">
{fonts}
<style>
html{{scroll-behavior:smooth}} body{{margin:0;background:#F5F6F8}} img{{max-width:100%}}
a{{color:{ACC}}} a:hover{{color:#163B91}}
h1,h2,h3{{font-family:{head_font}}}
@media (max-width: 640px){{.navlinks{{display:none !important}} .slide{{flex-basis:100% !important}} .pad{{padding-left:20px !important;padding-right:20px !important}}}}
.ic{{transition:transform 150ms ease, background 150ms ease, color 150ms ease}} .ic:hover{{transform:translateY(-2px); background:{ACC} !important; color:#FFFFFF !important; border-color:{ACC} !important}}
</style>
</head>
<body>
<div style="font-family: {body_font}; color: #111827; background: #F5F6F8; min-height: 100vh">

<header style="background: #FFFFFF; border-bottom: 1px solid #E5E7EB">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; gap: 12px 32px; align-items: center; justify-content: space-between">
<a href="#accueil" style="font-family: {head_font}; font-weight: 700; font-size: 20px; color: #111827; text-decoration: none">{name}</a>
<div style="display: flex; flex-wrap: wrap; gap: 8px 24px; align-items: center; font-size: 15px; font-weight: 500">
<span class="navlinks" style="display: flex; flex-wrap: wrap; gap: 8px 24px">{nav}</span>
{switch}
</div>
</div>
</header>

<section id="accueil" style="{HERO_BG}">
<div style="max-width: 1120px; margin: 0 auto; padding: 80px 32px 88px; display: flex; flex-wrap: wrap; gap: 56px; align-items: center">
<div style="flex: 999 1 520px; min-width: 0; display: flex; flex-direction: column; gap: 24px">
<p style="margin: 0; font-size: 14px; font-weight: 600; {eyebrow_extra} color: {PLUM}">{E(L["eyebrow"])}</p>
<h1 style="margin: 0; font-size: clamp(34px, 6vw, 56px); line-height: 1.1; font-weight: 700; letter-spacing: {h1_ls}">{E(L["h1"])}</h1>
<p style="margin: 0; font-size: 19px; line-height: 1.6; color: #374151; max-width: 620px">{E(L["lead"])}</p>
<div style="display: flex; flex-wrap: wrap; gap: 16px; align-items: center">
<a href="#contact" style="display: inline-flex; align-items: center; min-height: 48px; padding: 0 24px; border-radius: 10px; background: {ACC}; color: #FFFFFF; font-weight: 600; text-decoration: none">{E(L["cta"])}</a>
{icons(ALL, L, "light")}
</div>
<p style="margin: 0; font-size: 15px; color: #4B5563">{E(L["langs"])}</p>
</div>
<div style="flex: 1 1 300px; display: flex; justify-content: center">
<div style="width: 360px; max-width: 100%; aspect-ratio: 4 / 5; border-radius: 24px; background: linear-gradient(160deg, #DCE8FB 0%, #F6E1EF 100%); overflow: hidden; box-shadow: 0 0 0 6px rgba(255,255,255,0.7), 0 24px 48px -20px rgba(15,108,189,0.35)"><img src="/images/wassila-portrait.webp" alt="{E(L["portrait_alt"])}" style="width: 100%; height: 100%; object-fit: cover; object-position: 55% 0%; display: block"></div>
</div>
</div>
</section>

<section style="border-top: 1px solid #E5E7EB; border-bottom: 1px solid #E5E7EB; background: #FFFFFF">
<div style="max-width: 1120px; margin: 0 auto; padding: 32px; display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 24px">{stats}</div>
</section>

<section id="bio">
<div style="{sec}; display: flex; flex-wrap: wrap; gap: 48px">
<div style="flex: 1 1 260px"><h2 style="margin: 0; font-size: 36px; font-weight: 700">{E(L["bio_h"])}</h2></div>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 20px; font-size: 18px; line-height: 1.8; color: #1F2937">{bio}</div>
</div>
</section>

<section id="expertises" style="background: #FFFFFF">
<div style="{sec}; display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 12px; max-width: 680px"><h2 style="margin: 0; font-size: 36px; font-weight: 700">{E(L["exp_h"])}</h2><p style="margin: 0; font-size: 18px; line-height: 1.6; color: #4B5563">{E(L["exp_sub"])}</p></div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px">{cards}</div>
</div>
</section>

<section id="parcours">
<div style="{sec}; display: flex; flex-direction: column; gap: 40px">
<h2 style="margin: 0; font-size: 36px; font-weight: 700">{E(L["par_h"])}</h2>
<div>{jobs}</div>
</div>
</section>

<section id="formation" style="background: #FFFFFF">
<div style="{sec}; display: flex; flex-wrap: wrap; gap: 48px">
<div style="flex: 1 1 360px; display: flex; flex-direction: column; gap: 20px"><h2 style="margin: 0; font-size: 36px; font-weight: 700">{E(L["form_h"])}</h2>{edu}</div>
<div style="flex: 999 1 520px; min-width: 0; display: flex; flex-direction: column; gap: 16px">
<h2 style="margin: 0; font-size: 36px; font-weight: 700">{E(L["road_h"])}</h2>
<p style="margin: 0; font-size: 16px; line-height: 1.6; color: #4B5563">{E(L["road_sub"])}</p>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px">{road}</div>
</div>
</div>
</section>

<section id="personnel">
<div style="{sec}; display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; flex-wrap: wrap; gap: 24px 48px">
<div style="flex: 1 1 260px"><h2 style="margin: 0; font-size: 36px; font-weight: 700">{E(L["perso_h"])}</h2></div>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 16px; font-size: 18px; line-height: 1.8; color: #1F2937">{perso}
<div style="display: flex; flex-wrap: wrap; gap: 16px; align-items: center; margin-top: 4px"><span style="font-size: 15px; font-weight: 600; color: #4B5563">{E(L["follow"])}</span>{icons(["linkedin", "instagram"], L, "light")}</div>
</div>
</div>
<div style="display: flex; flex-direction: column; gap: 20px">
<div style="overflow: hidden; border-radius: 16px"><div id="car-track" style="display: flex; gap: 16px; transition: transform 450ms ease">
{slides}
</div></div>
<div style="display: flex; align-items: center; justify-content: space-between; gap: 16px">
<button type="button" id="car-prev" aria-label="{E(L["prev"])}" style="{btn}">{svgw}{prev_icon}</svg></button>
<div style="display: flex; gap: 4px">{dots}</div>
<button type="button" id="car-next" aria-label="{E(L["next"])}" style="{btn}">{svgw}{next_icon}</svg></button>
</div>
</div>
</div>
</section>

<footer id="contact" style="background: #0B2A4A; background-image: radial-gradient(ellipse 50% 80% at 100% 0%, rgba(164,35,127,0.35), transparent 70%); color: #F9FAFB">
<div style="max-width: 1120px; margin: 0 auto; padding: 72px 32px; display: flex; flex-wrap: wrap; gap: 32px; justify-content: space-between; align-items: flex-end">
<div style="display: flex; flex-direction: column; gap: 12px; max-width: 560px">
<h2 style="margin: 0; font-size: 36px; font-weight: 700; color: #FFFFFF">{E(L["contact_h"])}</h2>
<p style="margin: 0; font-size: 17px; line-height: 1.6; color: #CBD5E1">{E(L["contact_sub"])}</p>
</div>
<div style="display: flex; flex-direction: column; gap: 16px">
{icons(ALL, L, "dark")}
<p style="margin: 0; color: #CBD5E1; font-size: 15px">{E(L["city"])} · {E(L["cv"])}</p>
</div>
</div>
</footer>
</div>
<script>
(function(){{
var t=document.getElementById('car-track'),i=0,dots=document.querySelectorAll('.car-dot'),s={"1" if rtl else "-1"},mq=window.matchMedia('(max-width: 640px)'),per,n;
function setup(){{per=mq.matches?1:3;n=6-per+1;dots.forEach(function(d,j){{d.style.display=j<n?'inline-flex':'none'}});go(Math.min(i,n-1));}}
function go(k){{i=(k+n)%n;t.style.transform='translateX(calc('+(s*i)+' * (100% + 16px) / '+per+'))';
dots.forEach(function(d,j){{var b=d.firstChild;b.style.width=j===i?'24px':'8px';b.style.background=j===i?'{ACC}':'#C7CCD6';}});}}
document.getElementById('car-prev').onclick=function(){{go(i-1)}};
document.getElementById('car-next').onclick=function(){{go(i+1)}};
dots.forEach(function(d){{d.onclick=function(){{go(+d.dataset.k)}}}});
if(mq.addEventListener)mq.addEventListener('change',setup);setup();
}})();
</script>
</body>
</html>
'''

for L in LANGS:
    d = os.path.join(OUT, L["path"].strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(L))
print("ok")
