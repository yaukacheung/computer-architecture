#!/usr/bin/env python3
"""Build 100% standalone Leanpub & Print edition in leanpub/:
- Excludes SYLLABUS_MAPPING.md
- Sanitizes course/semester/instructor/grading language
- Builds Markua manuscript/ (Book.txt, Sample.txt, resources/title_page.jpg)
- Builds valid EPUB 3.0 (mimetype stored first, XML-validated XHTML5, registered cover.jpg)
- Builds single-file Print HTML with base64-embedded SVGs and JPEG cover
"""
import os, re, html, base64, shutil, zipfile
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LP = os.path.join(ROOT, "leanpub")
MS = os.path.join(LP, "manuscript")
RES = os.path.join(MS, "resources")
os.makedirs(RES, exist_ok=True)

COVER = os.path.join(LP, "cover.jpg")
assert os.path.exists(COVER), "Run build_cover.py first"
shutil.copy2(COVER, os.path.join(RES, "title_page.jpg"))

def sanitize(text):
    """Strip any course, semester, instructor, classroom, or grading references."""
    replacements = [
        (r'\bCSCI\s*450\b', 'Computer Architecture'),
        (r'\b16-week\b', 'comprehensive'),
        (r'\bWeek\s+\d+\s+Lab\b', 'Hands-On Module'),
        (r'\bWeek\s+\d+\b', 'this module'),
        (r'\bStudent Edition\b', 'Standalone Edition'),
        (r'\buniversity courses?\b', 'practitioner study'),
        (r'\binstructor-assigned\b', 'self-paced'),
        (r'\bgrading rubric\b', 'verification checklist'),
        (r'\bsubmission portal\b', 'local workspace'),
        (r'\bpublic GitHub edition\b', 'digital companion'),
        (r'\bSYLLABUS_MAPPING\.md\b', 'the table of contents'),
        (r'\bsemester\b', 'study cycle'),
        (r'\bsyllabus\b', 'curriculum'),
        (r'\bAssignment\s+\d+\s+Reference\b', 'Design Example'),
        (r'\bAssignment\s+\d+\b', 'Practice Exercise'),
    ]
    out = text
    for pat, rep in replacements:
        out = re.sub(pat, rep, out, flags=re.I)
    return out

CHAPTERS = sorted(f for f in os.listdir(os.path.join(ROOT, "chapters")) if f.endswith(".md"))
APPENDICES = sorted(f for f in os.listdir(os.path.join(ROOT, "appendices")) if f.endswith(".md"))
STANDALONE_LABS = sorted(f for f in os.listdir(os.path.join(ROOT, "labs")) if f.startswith("lab-") and f.endswith(".md"))

# Copy SVG diagrams into manuscript/resources/
for f in os.listdir(os.path.join(ROOT, "diagrams", "charts")):
    if f.endswith(".svg"):
        shutil.copy2(os.path.join(ROOT, "diagrams", "charts", f), os.path.join(RES, f))

# Write Markua manuscript files
book_txt = []
sources = [("preface.md", os.path.join(ROOT, "PREFACE.md"))]
for f in CHAPTERS:
    sources.append((f, os.path.join(ROOT, "chapters", f)))
for f in STANDALONE_LABS:
    sources.append((f, os.path.join(ROOT, "labs", f)))
for f in APPENDICES:
    sources.append((f, os.path.join(ROOT, "appendices", f)))
sources.append(("glossary.md", os.path.join(ROOT, "GLOSSARY.md")))
sources.append(("references.md", os.path.join(ROOT, "REFERENCES.md")))

for dst_name, src_path in sources:
    raw = open(src_path, "r", encoding="utf-8").read()
    clean = sanitize(raw)
    clean = clean.replace("../diagrams/charts/", "resources/")
    with open(os.path.join(MS, dst_name), "w", encoding="utf-8") as f:
        f.write(clean)
    book_txt.append(dst_name)

with open(os.path.join(MS, "Book.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(book_txt) + "\n")
with open(os.path.join(MS, "Sample.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(book_txt[:3]) + "\n")

def svg_b64(fname):
    p = os.path.join(ROOT, "diagrams", "charts", os.path.basename(fname))
    if not os.path.exists(p):
        return ""
    data = base64.b64encode(open(p, "rb").read()).decode("ascii")
    return f"data:image/svg+xml;base64,{data}"

def md_to_xhtml(md_text, embed_b64=False):
    lines = md_text.splitlines()
    out = []
    in_code = False; in_list = False; in_table = False; code_buf = []
    def close_l():
        nonlocal in_list
        if in_list: out.append("</ul>"); in_list = False
    def close_t():
        nonlocal in_table
        if in_table: out.append("</tbody></table>"); in_table = False
    def inl(s):
        s = html.escape(s)
        def img_sub(m):
            alt, path = m.group(1), m.group(2)
            if embed_b64:
                return f'<img class="diagram" src="{svg_b64(path)}" alt="{alt}"/>'
            return f'<img class="diagram" src="images/{os.path.basename(path)}" alt="{alt}"/>'
        s = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', img_sub, s)
        s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'<em>\1</em>', s)
        s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
        s = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)
        s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
        return s
    for line in lines:
        if line.strip().startswith("```"):
            close_l(); close_t()
            if in_code:
                out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
                code_buf = []; in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_buf.append(line); continue
        s = line.strip()
        if not s:
            close_l(); close_t(); continue
        if s.startswith("|") and s.endswith("|"):
            close_l()
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.match(r'^:?-{2,}:?$', c) for c in cells): continue
            if not in_table:
                out.append("<table><thead><tr>" + "".join(f"<th>{inl(c)}</th>" for c in cells) + "</tr></thead><tbody>")
                in_table = True
            else:
                out.append("<tr>" + "".join(f"<td>{inl(c)}</td>" for c in cells) + "</tr>")
            continue
        close_t()
        if s.startswith("# "): close_l(); out.append(f"<h1>{inl(s[2:])}</h1>")
        elif s.startswith("## "): close_l(); out.append(f"<h2>{inl(s[3:])}</h2>")
        elif s.startswith("### "): close_l(); out.append(f"<h3>{inl(s[4:])}</h3>")
        elif s.startswith("$$") and s.endswith("$$"): close_l(); out.append(f'<div class="math">{html.escape(s[2:-2].strip())}</div>')
        elif s.startswith("- ") or re.match(r'^\d+\.\s+', s):
            if not in_list: out.append("<ul>"); in_list = True
            item_txt = re.sub(r'^(-\s+|\d+\.\s+)', '', s)
            out.append(f"<li>{inl(item_txt)}</li>")
        else:
            close_l(); out.append(f"<p>{inl(s)}</p>")
    close_l(); close_t()
    return "\n".join(out)

# --- Build single-file Print HTML ---
cover_b64 = base64.b64encode(open(COVER, "rb").read()).decode("ascii")
sections_html = [f'<section class="cover-page"><img src="data:image/jpeg;base64,{cover_b64}" alt="Book Cover"/></section>']
for dst_name, src_path in sources:
    clean = sanitize(open(src_path, "r", encoding="utf-8").read())
    sections_html.append(f'<section class="chapter">{md_to_xhtml(clean, embed_b64=True)}</section>')

print_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/>
<title>Computer Architecture — Yau Ka Cheung</title>
<style>
@page {{ size: 7in 10in; margin: 0.7in 0.65in; }}
body {{ font-family: Georgia, 'Times New Roman', serif; color: #0f172a; line-height: 1.5; font-size: 10.5pt; margin: 0; }}
.cover-page {{ page-break-after: always; text-align: center; }}
.cover-page img {{ max-width: 100%; max-height: 92vh; }}
.chapter {{ page-break-before: always; }}
h1 {{ font-family: -apple-system, Helvetica, Arial, sans-serif; color: #0b1628; border-bottom: 2px solid #e8b949; padding-bottom: 6px; }}
h2 {{ font-family: -apple-system, Helvetica, Arial, sans-serif; color: #0f294a; margin-top: 20px; }}
h3 {{ font-family: -apple-system, Helvetica, Arial, sans-serif; color: #0284c7; }}
img.diagram {{ max-width: 100%; height: auto; display: block; margin: 14px auto; }}
table {{ width: 100%; border-collapse: collapse; margin: 12px 0; font-size: 9.5pt; }}
th, td {{ border: 1px solid #cbd5e1; padding: 6px 8px; text-align: left; }}
th {{ background: #eff6ff; }}
pre {{ background: #f1f5f9; padding: 10px; border-radius: 5px; font-size: 8.8pt; white-space: pre-wrap; }}
.math {{ background: #f8fafc; border-left: 3px solid #0284c7; padding: 8px 12px; margin: 10px 0; font-family: monospace; }}
</style></head><body>
{''.join(sections_html)}
</body></html>"""

with open(os.path.join(LP, "computer-architecture-print.html"), "w", encoding="utf-8") as f:
    f.write(print_html)

# --- Build valid EPUB 3.0 ---
epub_path = os.path.join(LP, "computer-architecture.epub")
epub_css = "body{font-family:Georgia,serif;line-height:1.5;color:#111;}img.diagram{max-width:100%;height:auto;}table{width:100%;border-collapse:collapse;}th,td{border:1px solid #ccc;padding:4px;}pre{background:#f4f4f4;padding:8px;white-space:pre-wrap;}"

manifest_items = [
    '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
    '<item id="css" href="style.css" media-type="text/css"/>',
    '<item id="cover-img" href="images/cover.jpg" media-type="image/jpeg" properties="cover-image"/>',
    '<item id="cover-page" href="cover.xhtml" media-type="application/xhtml+xml"/>',
]
spine_items = ['<itemref idref="cover-page"/>']
nav_links = []
xhtml_files = {}

for f in os.listdir(os.path.join(ROOT, "diagrams", "charts")):
    if f.endswith(".svg"):
        sid = "svg-" + re.sub(r'[^a-zA-Z0-9]', '-', f)
        manifest_items.append(f'<item id="{sid}" href="images/{f}" media-type="image/svg+xml"/>')

for idx, (dst_name, src_path) in enumerate(sources):
    base = dst_name[:-3]
    clean = sanitize(open(src_path, "r", encoding="utf-8").read())
    h1_m = re.search(r'^#\s+(.+)$', clean, re.M)
    title = h1_m.group(1) if h1_m else base.title()
    body = md_to_xhtml(clean, embed_b64=False)
    doc = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<!DOCTYPE html>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en" lang="en">'
        f'<head><meta charset="utf-8"/><title>{html.escape(title)}</title>'
        '<link rel="stylesheet" type="text/css" href="style.css"/></head>'
        f'<body>{body}</body></html>'
    )
    ET.fromstring(doc)
    xhtml_files[f"{base}.xhtml"] = doc
    manifest_items.append(f'<item id="sec-{idx}" href="{base}.xhtml" media-type="application/xhtml+xml"/>')
    spine_items.append(f'<itemref idref="sec-{idx}"/>')
    nav_links.append(f'<li><a href="{base}.xhtml">{html.escape(title)}</a></li>')

cover_xhtml = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<!DOCTYPE html>\n'
    '<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en" lang="en">'
    '<head><meta charset="utf-8"/><title>Cover</title></head>'
    '<body style="margin:0;text-align:center;"><img src="images/cover.jpg" alt="Cover" style="max-width:100%;height:auto;"/></body></html>'
)
ET.fromstring(cover_xhtml)

nav_xhtml = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<!DOCTYPE html>\n'
    '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">'
    '<head><meta charset="utf-8"/><title>Table of Contents</title></head>'
    '<body><nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + "".join(nav_links) + '</ol></nav></body></html>'
)
ET.fromstring(nav_xhtml)

opf = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid">'
    '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
    '<dc:identifier id="uid">urn:uuid:ca-book-2026-ykc-001</dc:identifier>'
    '<dc:title>Computer Architecture</dc:title>'
    '<dc:creator>Yau Ka Cheung</dc:creator>'
    '<dc:language>en</dc:language>'
    '<dc:rights>© 2026 Yau Ka Cheung</dc:rights>'
    '<meta name="cover" content="cover-img"/>'
    '<meta property="dcterms:modified">2026-12-22T00:00:00Z</meta>'
    '</metadata>'
    '<manifest>' + "".join(manifest_items) + '</manifest>'
    '<spine>' + "".join(spine_items) + '</spine>'
    '</package>'
)
ET.fromstring(opf)

container_xml = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
    '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>'
    '</container>'
)
ET.fromstring(container_xml)

with zipfile.ZipFile(epub_path, "w") as z:
    # EPUB spec mandates mimetype written FIRST with ZIP_STORED
    z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
    z.writestr("META-INF/container.xml", container_xml, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/style.css", epub_css, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/cover.xhtml", cover_xhtml, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/nav.xhtml", nav_xhtml, compress_type=zipfile.ZIP_DEFLATED)
    z.write(COVER, "OEBPS/images/cover.jpg", compress_type=zipfile.ZIP_DEFLATED)
    for f in os.listdir(os.path.join(ROOT, "diagrams", "charts")):
        if f.endswith(".svg"):
            z.write(os.path.join(ROOT, "diagrams", "charts", f), f"OEBPS/images/{f}", compress_type=zipfile.ZIP_DEFLATED)
    for fname, content in xhtml_files.items():
        z.writestr(f"OEBPS/{fname}", content, compress_type=zipfile.ZIP_DEFLATED)

print(f"Built EPUB 3.0 ({os.path.getsize(epub_path)} bytes) + Print HTML ({os.path.getsize(os.path.join(LP,'computer-architecture-print.html'))} bytes) + Markua manuscript/!")
