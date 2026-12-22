#!/usr/bin/env python3
"""Build GitHub Pages HTML site in docs/ with .nojekyll, search-index.json, SVGs, and lab PPTX downloads."""
import os, re, json, html, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
os.makedirs(DOCS, exist_ok=True)
os.makedirs(os.path.join(DOCS, "diagrams", "charts"), exist_ok=True)
os.makedirs(os.path.join(DOCS, "chapters"), exist_ok=True)
os.makedirs(os.path.join(DOCS, "labs"), exist_ok=True)
os.makedirs(os.path.join(DOCS, "appendices"), exist_ok=True)

# .nojekyll
open(os.path.join(DOCS, ".nojekyll"), "w").close()

# Copy SVG diagrams
for f in os.listdir(os.path.join(ROOT, "diagrams", "charts")):
    if f.endswith(".svg"):
        shutil.copy2(os.path.join(ROOT, "diagrams", "charts", f), os.path.join(DOCS, "diagrams", "charts", f))

def md_to_html(md_text, rel_prefix=""):
    lines = md_text.splitlines()
    out = []
    in_code = False
    in_list = False
    in_table = False
    code_buf = []
    def close_list():
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False
    def close_table():
        nonlocal in_table
        if in_table:
            out.append("</tbody></table>")
            in_table = False
    def inline(s):
        s = html.escape(s)
        s = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', lambda m: f'<img class="diagram" src="{m.group(2)}" alt="{m.group(1)}">', s)
        def _lnk(m): return "<a href=\"" + re.sub(r"\.md$", ".html", m.group(2)) + "\">" + m.group(1) + "</a>"
        s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', _lnk, s)
        s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
        s = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)
        s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
        return s

    for line in lines:
        if line.strip().startswith("```"):
            close_list(); close_table()
            if in_code:
                out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
                code_buf = []; in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_buf.append(line)
            continue
        s = line.strip()
        if not s:
            close_list(); close_table()
            continue
        if s.startswith("|") and s.endswith("|"):
            close_list()
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.match(r'^:?-{2,}:?$', c) for c in cells):
                continue
            if not in_table:
                out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in cells) + "</tr></thead><tbody>")
                in_table = True
            else:
                out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells) + "</tr>")
            continue
        close_table()
        if s.startswith("# "):
            close_list(); out.append(f"<h1>{inline(s[2:])}</h1>")
        elif s.startswith("## "):
            close_list(); out.append(f"<h2>{inline(s[3:])}</h2>")
        elif s.startswith("### "):
            close_list(); out.append(f"<h3>{inline(s[4:])}</h3>")
        elif s.startswith("$$") and s.endswith("$$"):
            close_list(); out.append(f'<div class="math">{html.escape(s[2:-2].strip())}</div>')
        elif s.startswith("- ") or re.match(r'^\d+\.\s+', s):
            if not in_list:
                out.append("<ul>"); in_list = True
            item = re.sub(r'^(-\s+|\d+\.\s+)', '', s)
            out.append(f"<li>{inline(item)}</li>")
        else:
            close_list()
            out.append(f"<p>{inline(s)}</p>")
    close_list(); close_table()
    return "\n".join(out)

CHAPTERS = sorted(f for f in os.listdir(os.path.join(ROOT, "chapters")) if f.endswith(".md"))
APPENDICES = sorted(f for f in os.listdir(os.path.join(ROOT, "appendices")) if f.endswith(".md"))
WEEK_LABS = sorted(f for f in os.listdir(os.path.join(ROOT, "labs")) if f.startswith("week-") and f.endswith(".md"))

CSS = """
:root { --navy:#0b1628; --accent:#0284c7; --gold:#e8b949; --bg:#f8fafc; --card:#ffffff; --text:#0f172a; --muted:#475569; --border:#cbd5e1; }
* { box-sizing:border-box; }
body { margin:0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; background:var(--bg); color:var(--text); display:flex; min-height:100vh; }
nav { width:280px; min-width:280px; background:var(--navy); color:#e2e8f0; padding:20px 16px; position:sticky; top:0; height:100vh; overflow-y:auto; }
nav h2 { font-size:15px; color:var(--gold); text-transform:uppercase; letter-spacing:.04em; margin:18px 0 8px; }
nav a { display:block; color:#cbd5e1; text-decoration:none; font-size:13.5px; padding:5px 8px; border-radius:5px; }
nav a:hover { background:#1e293b; color:#fff; }
nav input { width:100%; padding:8px 10px; border-radius:6px; border:1px solid #334155; background:#1e293b; color:#fff; margin-bottom:10px; }
main { flex:1; max-width:940px; padding:36px 48px; background:var(--card); margin:0 auto; box-shadow:0 0 0 1px #e2e8f0; }
h1 { color:var(--navy); border-bottom:3px solid var(--gold); padding-bottom:10px; }
h2 { color:#0f294a; margin-top:28px; }
h3 { color:var(--accent); }
p, li { line-height:1.65; }
img.diagram { max-width:100%; height:auto; display:block; margin:18px auto; border:1px solid var(--border); border-radius:8px; }
pre { background:#0f172a; color:#e2e8f0; padding:14px 16px; border-radius:8px; overflow-x:auto; font-size:13px; }
code { background:#e2e8f0; padding:1px 5px; border-radius:4px; font-size:.92em; }
pre code { background:transparent; padding:0; }
table { width:100%; border-collapse:collapse; margin:16px 0; font-size:14px; }
th, td { border:1px solid var(--border); padding:8px 10px; text-align:left; }
th { background:#eff6ff; color:var(--navy); }
.math { background:#f1f5f9; border-left:4px solid var(--accent); padding:10px 14px; margin:14px 0; font-family:monospace; }
.lab-btn { display:inline-block; background:var(--accent); color:#fff; padding:8px 14px; border-radius:6px; text-decoration:none; font-size:13.5px; margin-bottom:14px; }
@media (max-width:860px) { body { flex-direction:column; } nav { width:100%; height:auto; position:static; } main { padding:22px; } }
"""
open(os.path.join(DOCS, "style.css"), "w").write(CSS)

def build_nav(prefix):
    items = [
        f'<input id="search" placeholder="Search chapters & labs..." oninput="runSearch(this.value)">',
        f'<div id="search-results"></div>',
        f'<h2>Course &amp; Overview</h2>',
        f'<a href="{prefix}index.html">Home</a>',
        f'<a href="{prefix}preface.html">Preface</a>',
        f'<a href="{prefix}syllabus-mapping.html">16-Week Syllabus Mapping</a>',
        f'<h2>Chapters</h2>',
    ]
    for i, f in enumerate(CHAPTERS, 1):
        name = re.sub(r'^\d+-|\.md$', '', f).replace('-', ' ').title()
        items.append(f'<a href="{prefix}chapters/{f[:-3]}.html">{i}. {name}</a>')
    items.append('<h2>Hands-On Lab Manual</h2>')
    for f in WEEK_LABS:
        wk = int(re.search(r'week-(\d+)', f).group(1))
        items.append(f'<a href="{prefix}labs/{f[:-3]}.html">Week {wk} Lab</a>')
    items.append('<h2>Reference</h2>')
    for f in APPENDICES:
        name = f[:-3].replace('-', ' ').title()
        items.append(f'<a href="{prefix}appendices/{f[:-3]}.html">{name}</a>')
    items.append(f'<a href="{prefix}glossary.html">Glossary</a>')
    items.append(f'<a href="{prefix}references.html">References</a>')
    return "\n".join(items)

JS = """
let IDX = [];
fetch('__PREFIX__search-index.json').then(r=>r.json()).then(d=>IDX=d).catch(()=>{});
function runSearch(q){
  const el = document.getElementById('search-results');
  q = (q||'').trim().toLowerCase();
  if(!q){ el.innerHTML=''; return; }
  const hits = IDX.filter(x => x.title.toLowerCase().includes(q) || x.body.toLowerCase().includes(q)).slice(0,6);
  el.innerHTML = hits.map(h => `<a href="__PREFIX__${h.url}" style="background:#1e3a5f;margin:2px 0;">${h.title}</a>`).join('');
}
"""

search_idx = []
def write_page(rel_out, title, body_html, prefix="", extra_top=""):
    full_path = os.path.join(DOCS, rel_out)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} — Computer Architecture</title>
<link rel="stylesheet" href="{prefix}style.css"></head>
<body>
<nav>{build_nav(prefix)}</nav>
<main>{extra_top}{body_html}</main>
<script>{JS.replace('__PREFIX__', prefix)}</script>
</body></html>"""
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(page)
    plain = re.sub(r'<[^>]+>', ' ', body_html)[:1500]
    search_idx.append({"title": title, "url": rel_out, "body": plain})

# Home page from README.md (no relative links outside docs!)
write_page("index.html", "Computer Architecture", md_to_html(open(os.path.join(ROOT, "README.md")).read()), "")
write_page("preface.html", "Preface", md_to_html(open(os.path.join(ROOT, "PREFACE.md")).read()), "")
write_page("syllabus-mapping.html", "16-Week Syllabus Mapping", md_to_html(open(os.path.join(ROOT, "SYLLABUS_MAPPING.md")).read()), "")
write_page("glossary.html", "Glossary", md_to_html(open(os.path.join(ROOT, "GLOSSARY.md")).read()), "")
write_page("references.html", "References", md_to_html(open(os.path.join(ROOT, "REFERENCES.md")).read()), "")

for f in CHAPTERS:
    t = open(os.path.join(ROOT, "chapters", f)).read()
    h1 = re.search(r'^#\s+(.+)$', t, re.M).group(1)
    write_page(f"chapters/{f[:-3]}.html", h1, md_to_html(t), "../")

for f in APPENDICES:
    t = open(os.path.join(ROOT, "appendices", f)).read()
    h1 = re.search(r'^#\s+(.+)$', t, re.M).group(1)
    write_page(f"appendices/{f[:-3]}.html", h1, md_to_html(t), "../")

for f in WEEK_LABS:
    t = open(os.path.join(ROOT, "labs", f)).read()
    h1 = re.search(r'^#\s+(.+)$', t, re.M).group(1)
    pptx_name = f[:-3] + ".pptx"
    btn = f'<a class="lab-btn" href="{pptx_name}">Download Lab Slides (.pptx)</a>'
    write_page(f"labs/{f[:-3]}.html", h1, md_to_html(t), "../", extra_top=btn)

with open(os.path.join(DOCS, "search-index.json"), "w", encoding="utf-8") as f:
    json.dump(search_idx, f, indent=2)

print(f"Built GitHub Pages site in docs/ with {len(search_idx)} indexed HTML pages!")
