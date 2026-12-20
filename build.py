"""content/*.json -> dist/*.html. 표준 라이브러리만 사용. 실행: python build.py"""
import json, shutil, html
from pathlib import Path

R = Path(__file__).parent
C, D = R / "content", R / "dist"
load = lambda n: json.loads((C / f"{n}.json").read_text(encoding="utf-8"))
e = html.escape
S = load("site")

def url(k): return "/" if k == "index" else f"/{k}/"

def layout(page, title, body, desc=""):
    nav = "".join(f'<a href="{url(k)}"{" class=on" if k==page else ""}>{e(l)}</a>' for k, l in S["nav"])
    t = S["name"] if page == "index" else f'{title} · {S["name"]}'
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc or S["intro"][:150])}">
<link rel="canonical" href="{S["domain"]}{url(page)}"><meta property="og:title" content="{e(t)}">
<link rel="stylesheet" href="/assets/style.css"></head><body>
<header><div class="wrap"><a class="brand" href="/">{e(S["name"])}</a><nav>{nav}</nav></div></header>
<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">{e(S["name_full"])}<br>{e(S["address"])}<br><a href="mailto:{e(S["email"])}">{e(S["email"])}</a></div></footer>
</body></html>'''

def write(page, h):
    out = D / ("index.html" if page == "index" else f"{page}/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(h, encoding="utf-8")

def imgs(lst, cls="gal"):
    lst = [i for i in lst if i]
    return f'<div class="{cls}">' + "".join(f'<img loading="lazy" src="{e(i)}" alt="">' for i in lst) + "</div>" if lst else ""

def build():
    if D.exists(): shutil.rmtree(D)
    D.mkdir()
    shutil.copytree(R / "assets", D / "assets")
    people, research, projects, pubs = load("people"), load("research"), load("projects"), load("publications")

    logo = f'<img class="logo" src="{e(S["logo"])}" alt="{e(S["name"])}">' if S.get("logo") else ""
    pillars = "".join(f'<div class="card"><h3>{e(p["title"])}</h3>' + "".join(f"<p>{e(x)}</p>" for x in p["text"]) + "</div>" for p in S["pillars"])
    write("index", layout("index", "", f'''<div class="hero">{logo}<div><h1>{e(S["name"])}</h1><p class="sub">{e(S["tagline"])}</p>
<p class="lead">{e(S["intro"])}</p><p>{e(S["recruiting"])}</p></div></div>
<div class="grid">{pillars}</div>
<h2>Contact ({e(S["contact_name"])})</h2><p>Email: <a href="mailto:{e(S["email"])}">{e(S["email"])}</a><br>Office: {e(S["address"])}</p>'''))

    pr = people["professor"]
    ph = f'<img class="prof" src="{e(pr["photo"])}" alt="{e(pr["name"])}">' if pr["photo"] else ""
    body = f'<h1>People</h1><h2>Professor</h2><div class="profbox">{ph}<div><h3>{e(pr["name"])}</h3>' + "".join(f"<p>{e(x)}</p>" for x in pr["bio"]) + "</div></div>"
    body += "<h2>Students</h2>"
    for g in people["students"]:
        body += f'<h3 class="gh">{e(g["group"])}</h3><div class="grid sm">'
        for m in g["members"]:
            im = f'<img src="{e(m["photo"])}" alt="{e(m["name"])}" loading="lazy">' if m["photo"] else '<div class="ph"></div>'
            body += f'<div class="card person">{im}<b>{e(m["name"])}</b></div>'
        body += "</div>"
    write("people", layout("people", "People", body))

    body = "<h1>Research</h1>"
    for g in research:
        body += f'<h2>{e(g["group"])}</h2>'
        for it in g["items"]:
            if it["title"]: body += f'<h3>{e(it["title"])}</h3>'
            body += imgs(it["images"])
    write("research", layout("research", "Research", body))

    body = "<h1>Projects</h1>" + "".join(f'<h2>{e(g["group"])}</h2>{imgs(g["images"])}' for g in projects)
    write("projects", layout("projects", "Projects", body))

    body = "<h1>Publications</h1><h2>International Journal</h2>"
    for y in sorted({p["year"] for p in pubs}, reverse=True):
        body += f'<h3 class="gh">{y}</h3>'
        for p in (p for p in pubs if p["year"] == y):
            links = " ".join(f'<a href="{e(u)}">[{e(k)}]</a>' for k, u in p.get("links", {}).items() if u)
            body += f'<div class="pub"><b>{e(p["title"])}</b><span class="muted">{e(p["authors"])}</span><br><i>{e(p["venue"])}</i> {links}</div>'
    write("publications", layout("publications", "Publications", body))

    (D / "robots.txt").write_text(f'User-agent: *\nAllow: /\nSitemap: {S["domain"]}/sitemap.xml\n')
    urls = "".join(f'<url><loc>{S["domain"]}{url(k)}</loc></url>' for k, _ in S["nav"])
    (D / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    (D / "404.html").write_text(layout("404", "Not found", "<h1>404</h1><p>페이지를 찾을 수 없습니다. <a href='/'>홈으로</a></p>"), encoding="utf-8")
    print("built:", D)

build()
