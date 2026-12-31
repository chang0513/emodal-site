"""content/*.json -> dist/*.html. 표준 라이브러리만 사용. 실행: python build.py"""
import json, shutil, html, re
from pathlib import Path

R = Path(__file__).parent
C, D = R / "content", R / "dist"
load = lambda n: json.loads((C / f"{n}.json").read_text(encoding="utf-8"))
e = html.escape
S = load("site")
FONTS = ("https://fonts.googleapis.com/css2?family=Bitter:wght@400;700&family=Montserrat:wght@400;700"
         "&family=Noto+Sans+KR:wght@400;700&family=Open+Sans:wght@700&family=Playfair+Display:wght@400;700&display=swap")

def url(k): return "/" if k == "index" else f"/{k}/"

def layout(page, body, banner=None, title="", home=False, nav_on=None):
    nav_on = nav_on or page
    items = ""
    for k, l in S["nav"]:
        sub = S["subnav"].get(k)
        on = ' class="on"' if (k == nav_on or (sub and nav_on.startswith(k + "/"))) else ""
        if sub:
            dd = "".join(f'<a href="{url(sk)}">{e(sl)}</a>' for sk, sl in sub)
            items += f'<div class="dd"><a href="{url(sub[0][0])}"{on}>{e(l)}<i class="caret"></i></a><div class="ddm">{dd}</div></div>'
        else:
            items += f'<a href="{url(k)}"{on}>{e(l)}</a>'
    seo = S.get("seo", {}).get(page, {})
    t = seo.get("title") or (S["name"] if home else f'{S["name"]} - {title}')
    desc = seo.get("desc") or S["intro"][:150]
    img = S["domain"] + (banner or S["banners"]["home"])
    ld = ""
    if home or page == "people/professor":
        org = {"@type": "ResearchOrganization", "@id": S["domain"] + "/#lab", "name": "EMODAL", "alternateName": [S["name_full"], S["name_kr"]] + S["alt_names"],
               "url": S["domain"] + "/", "logo": S["domain"] + S["logo"], "email": S["email"],
               "address": S["address"], "parentOrganization": {"@type": "CollegeOrUniversity", "name": "Soongsil University", "alternateName": ["숭실대학교", "숭실대"]},
               "founder": {"@id": S["domain"] + "/#min"}}
        per = {"@type": "Person", "@id": S["domain"] + "/#min", "name": "민선기", "alternateName": ["민선기 교수", "Seun Guy Min", "Min Seun Guy", "S. G. Min"],
               "jobTitle": "Professor", "email": S["email"], "url": S["domain"] + "/people/professor/",
               "image": S["domain"] + S["people_photo"] if S.get("people_photo") else None,
               "worksFor": [{"@type": "CollegeOrUniversity", "name": "Soongsil University", "alternateName": ["숭실대학교", "숭실대"]}, {"@id": S["domain"] + "/#lab"}],
               "alumniOf": ["Iowa State University", "University of Wisconsin-Madison"],
               "knowsAbout": ["Electric machines", "Motor design optimization", "Robotic actuators"]}
        per = {k: v for k, v in per.items() if v}
        site = {"@type": "WebSite", "name": "EMODAL", "alternateName": S["name_kr"], "url": S["domain"] + "/", "inLanguage": "ko-KR"}
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [site, org, per]}, ensure_ascii=False) + "</script>"
    if banner:
        b = (f'<h1 class="bt">{e(S["name"])}</h1><p class="bs">{e(S["tagline"]).replace("&amp;", '<span class="amp">&amp;</span>')}</p>' if home
             else f'<h1 class="bt">{e(title)}</h1>')
        pos = ";background-position:" + S.get("banner_pos", {}).get(page, "") if S.get("banner_pos", {}).get(page) else ""
        ban = f'<section class="banner{" home" if home else ""}" style="background-image:url({banner}){pos}"><div>{b}</div></section>'
    else:
        ban = ""
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="only light">
<title>{e(t)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{S["domain"]}{url(page)}"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:image" content="{e(img)}"><meta property="og:locale" content="ko_KR"><meta name="twitter:card" content="summary_large_image">{ld}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}"><link rel="stylesheet" href="/assets/style.css"></head><body>
<header><a class="brand" href="/"><img src="{e(S["logo"])}" alt="SSU"><span>{e(S["name"])}</span></a><nav>{items}</nav></header><script>var pt='mouse';addEventListener('pointerdown',function(ev){{pt=ev.pointerType}},true);document.querySelectorAll('.dd>a').forEach(function(a){{a.addEventListener('click',function(ev){{if(pt!=='mouse'&&!a.parentNode.classList.contains('open')){{ev.preventDefault();a.parentNode.classList.add('open')}}}})}});document.addEventListener('click',function(ev){{document.querySelectorAll('.dd.open').forEach(function(d){{if(!d.contains(ev.target))d.classList.remove('open')}})}})</script>
{ban}<main>{body}</main></body></html>'''

def write(page, h):
    out = D / ("index.html" if page == "index" else f"{page}/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(h, encoding="utf-8")

def band(txt, cls=""): return f'<div class="band {cls}"><div class="in">{txt}</div></div>'
def imgs(lst): return "".join(f'<img loading="lazy" src="{e(i)}" alt="">' for i in lst)
def video(v): return f'<div class="vid"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{e(v)}" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" title="video"></iframe></div>'

def build():
    if D.exists(): shutil.rmtree(D)
    D.mkdir()
    shutil.copytree(R / "assets", D / "assets")
    people, research, projects, pubs = load("people"), load("research"), load("projects"), load("publications")
    B = S["banners"]
    mail = f'<a href="mailto:{e(S["email"])}">{e(S["email"])}</a>'

    # Home
    li = "".join(f'<li>{e(p["title"])}<ul>' + "".join(f"<li>{e(x)}</li>" for x in p["text"]) + "</ul></li>" for p in S["pillars"])
    slides = "".join(f'<img class="sl{" on" if i==0 else ""}" src="{e(s)}" alt="">' for i, s in enumerate(S["slides"]))
    dots = "".join(f'<i class="{"on" if i==0 else ""}"></i>' for i in range(len(S["slides"])))
    write("index", layout("index", f'''<div class="wrap"><div class="h1w"><h1 class="hh">{e(S["name"])}</h1></div>
<p class="just">{e(S["intro"])} {e(S["recruiting"].split(" at ")[0])} at {mail}</p>
<div class="two"><div class="tri"><img src="{e(S["triangle"])}" alt="Technology Theory Training"></div><ul class="sq just">{li}</ul></div></div>
<div class="dark"><div class="wrap"><div class="slides">{slides}</div><div class="dots">{dots}</div>
<h3 class="ct">Contact <small>({e(S["contact_name"])})</small></h3>
<ul class="sq"><li>Email: {mail}</li><li>Office: {e(S["address"])}</li></ul></div></div>
<script>(function(){{var s=document.querySelectorAll('.sl'),d=document.querySelectorAll('.dots i'),n=0;
function go(i){{s[n].classList.remove('on');d[n].classList.remove('on');n=(i+s.length)%s.length;s[n].classList.add('on');d[n].classList.add('on')}}
d.forEach(function(x,i){{x.onclick=function(){{go(i)}}}});setInterval(function(){{go(n+1)}},4500)}})()</script>''',
        banner=B["home"], home=True))

    # People
    pr = people["professor"]
    write("people/professor", layout("people/professor", f'''<div class="wrap prof"><img src="{e(pr["photo"])}" alt="{e(pr["name"])}">
<div><div class="h1w"><h1 class="pn">{e(pr["name"])}</h1></div>{"".join(f'<p class="bio">{e(x)}</p>' for x in pr["bio"])}</div></div>''',
        banner=B["professor"], title="Professor"))
    body = ""
    for g in people["students"]:
        body += band(e(g["group"]), "left") + '<div class="wrap stu">' + "".join(
            f'<div class="sm"><img loading="lazy" src="{e(m["photo"])}" alt="{e(m["name"])}"><div><b>{e(m["name"])}</b><br><span class="kr">({e(m["name_kr"])})</span></div></div>'
            for m in g["members"]) + "</div>"
    write("people/students", layout("people/students", body, banner=B["students"], title="Students"))
    write("people", f'<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/people/professor/"><link rel="canonical" href="{S["domain"]}/people/professor/">')

    # Research
    body = '<div class="wrap"><h2 class="ri">Research Interests</h2></div>'
    for g in research:
        body += band(e(g["group"]), "blue") + f'<div class="wrap rg c{g["cols"]}">'
        for it in g["items"]:
            body += '<div class="ri-it">' + (f'<h4>{e(it["title"])}</h4>' if it.get("title") else "")
            if it.get("videos"): body += f'<div class="vids n{len(it["videos"])}">' + "".join(video(v) for v in it["videos"]) + "</div>"
            if it.get("images"): body += '<div class="stack">' + imgs(it["images"]) + "</div>"
            body += "</div>"
        body += "</div><hr class='sep'>"
    write("research", layout("research", body, banner=B["research"], title="Research"))

    # Projects
    body = "".join(band(e(g["group"]), "mid") + f'<div class="wrap pg c{g["cols"]}">{imgs(g["images"])}</div>' for g in projects)
    write("projects", layout("projects", body, banner=B["projects"], title="Projects"))

    # Publications
    def fmt(t, purple=False):
        if purple:  # 원본: IEEE Transactions 섹션은 학술지명을 보라색 볼드로 표기
            t = re.sub(r'(," )(.+?)(, (?:doi:|vol\.))', lambda m: m.group(1) + "\x01" + m.group(2) + "\x02" + m.group(3), t, count=1)
        h = e(t).replace("S. G. Min", "<b>S. G. Min</b>")
        return h.replace("\x01", '<b class="jn">').replace("\x02", "</b>")
    body = ""
    for k, sec in enumerate(pubs):
        head = f'<span class="red">{e(sec["title"])}</span>' + (f' <span class="dk">{e(sec["subtitle"])}</span>' if sec.get("subtitle") else "")
        note = f'<div class="pnote">{e(sec["note"])}</div>' if sec.get("note") else ""
        body += band(f'<ul class="sq"><li>{head}{note}</li></ul>', "grey")
        body += '<div class="wrap"><ul class="sq pubs just">' + "".join(f"<li>{fmt(p, k == 1)}</li>" for p in sec["items"]) + "</ul></div>"
    write("publications", layout("publications", body, banner=B["publications"], title="Publications"))

    (D / "robots.txt").write_text(f'User-agent: *\nAllow: /\nSitemap: {S["domain"]}/sitemap.xml\n')
    ks = ["index", "people/professor", "people/students", "research", "projects", "publications"]
    (D / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f'<url><loc>{S["domain"]}{url(k)}</loc></url>' for k in ks) + "</urlset>")
    (D / "404.html").write_text(layout("404", "<div class='wrap'><h1 class='hh'>404</h1><p>페이지를 찾을 수 없습니다. <a href='/'>홈으로</a></p></div>", title="Not found"), encoding="utf-8")
    print("built:", D)

build()
