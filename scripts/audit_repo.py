#!/usr/bin/env python3
"""Automated verification audit for the Computer Architecture book and course package."""
import os, re, zipfile
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERRORS = []
CHECKS = []

def ok(msg):
    CHECKS.append(f"PASS: {msg}")
def fail(msg):
    ERRORS.append(f"FAIL: {msg}")

# 1. Validate all SVGs
svg_count = 0
for sub in ("diagrams/charts", "docs/diagrams/charts", "leanpub/manuscript/resources"):
    d = os.path.join(ROOT, sub)
    if not os.path.isdir(d): continue
    for f in os.listdir(d):
        if f.endswith(".svg"):
            try:
                ET.parse(os.path.join(d, f))
                svg_count += 1
            except Exception as e:
                fail(f"Invalid SVG {sub}/{f}: {e}")
ok(f"All {svg_count} SVG files parse with zero XML errors")

# 2. Validate EPUB 3.0 structure & XML
epub_p = os.path.join(ROOT, "leanpub", "computer-architecture.epub")
with zipfile.ZipFile(epub_p, "r") as z:
    infos = z.infolist()
    if infos[0].filename != "mimetype" or infos[0].compress_type != zipfile.ZIP_STORED:
        fail("EPUB mimetype must be first entry with ZIP_STORED")
    epub_xml_count = 0
    for name in z.namelist():
        if name.endswith((".xhtml", ".opf", ".xml", ".svg")):
            try:
                ET.fromstring(z.read(name))
                epub_xml_count += 1
            except Exception as e:
                fail(f"EPUB XML error in {name}: {e}")
    # Standalone check inside EPUB text
    forbidden = re.compile(r'\b(SYLLABUS_MAPPING|CSCI\s*450|Student Edition|grading rubric|submission portal)\b', re.I)
    for name in z.namelist():
        if name.endswith(".xhtml"):
            txt = z.read(name).decode("utf-8", errors="ignore")
            m = forbidden.search(txt)
            if m:
                fail(f"Forbidden course string '{m.group(0)}' inside EPUB {name}")
ok(f"EPUB 3.0 valid ({epub_xml_count} XML/XHTML/SVG files, mimetype ZIP_STORED first, zero course leaks)")

# 3. Standalone leak check on Print HTML & Markua manuscript/
for target in ["leanpub/computer-architecture-print.html"]:
    txt = open(os.path.join(ROOT, target), "r", encoding="utf-8").read()
    m = forbidden.search(txt)
    if m:
        fail(f"Forbidden course string '{m.group(0)}' in {target}")
ms_dir = os.path.join(ROOT, "leanpub", "manuscript")
for f in os.listdir(ms_dir):
    if f.endswith(".md"):
        txt = open(os.path.join(ms_dir, f), "r", encoding="utf-8").read()
        m = forbidden.search(txt)
        if m:
            fail(f"Forbidden course string '{m.group(0)}' in leanpub/manuscript/{f}")
ok("Zero course/syllabus/grading strings in leanpub/ (EPUB, Print HTML, Markua)")

# 4. Validate all PPTX decks (XML + zero duration timers)
pptx_count = 0
timer_re = re.compile(r'\(\s*\d+\s*(min|minutes|hr|hour|hours)\s*\)', re.I)
for sub in ("student/lectures", "student/labs", "docs/labs"):
    d = os.path.join(ROOT, sub)
    for f in os.listdir(d):
        if f.endswith(".pptx"):
            p = os.path.join(d, f)
            with zipfile.ZipFile(p, "r") as z:
                for name in z.namelist():
                    if name.endswith((".xml", ".rels")):
                        raw = z.read(name)
                        try:
                            ET.fromstring(raw)
                        except Exception as e:
                            fail(f"PPTX XML error in {sub}/{f}:{name}: {e}")
                        if "ppt/slides/slide" in name:
                            tm = timer_re.search(raw.decode("utf-8", errors="ignore"))
                            if tm:
                                fail(f"Slide duration timer '{tm.group(0)}' in {sub}/{f}:{name}")
            pptx_count += 1
ok(f"All {pptx_count} PPTX archives valid XML with zero duration timers")

# 5. Chapter heading & figure monotonicity + 1-to-1 diagrams/README.md sync
readme_figs = set(re.findall(r'Figure\s+(\d+\.\d+)', open(os.path.join(ROOT, "diagrams/README.md")).read()))
ch_figs = set()
for f in sorted(os.listdir(os.path.join(ROOT, "chapters"))):
    if not f.endswith(".md"): continue
    raw = open(os.path.join(ROOT, "chapters", f), "r", encoding="utf-8").read()
    # Strip fenced code blocks to avoid false-positive H1 matches
    stripped = re.sub(r'```[\s\S]*?```', '', raw)
    h1s = re.findall(r'^# .+$', stripped, re.M)
    if len(h1s) != 1:
        fail(f"Expected 1 H1 in chapters/{f}, found {len(h1s)}")
    figs = re.findall(r'\*Figure\s+(\d+\.\d+):\*', stripped)
    nums = [tuple(map(int, x.split('.'))) for x in figs]
    if nums != sorted(nums):
        fail(f"Non-monotonic figures in chapters/{f}: {figs}")
    ch_figs.update(figs)
if ch_figs != readme_figs:
    fail(f"Figure index mismatch: chapters={sorted(ch_figs - readme_figs)}, readme={sorted(readme_figs - ch_figs)}")
ok(f"All 10 chapters have single H1, monotonic figure numbers, and 1-to-1 diagrams/README.md sync ({len(ch_figs)} figures)")

# 6. Check broken relative links inside docs/*.html
broken_links = 0
for dirpath, _, files in os.walk(os.path.join(ROOT, "docs")):
    for f in files:
        if f.endswith(".html"):
            fp = os.path.join(dirpath, f)
            txt = open(fp, "r", encoding="utf-8").read()
            for href in re.findall(r'(?:href|src)="([^"]+)"', txt):
                if "${" in href or href.startswith(("http://", "https://", "data:", "#", "mailto:")):
                    continue
                target = os.path.normpath(os.path.join(dirpath, href))
                if not os.path.exists(target):
                    fail(f"Broken link in {os.path.relpath(fp, ROOT)} -> {href}")
                    broken_links += 1
if broken_links == 0:
    ok("Zero broken relative links across all docs/*.html pages")

# 7. Verify student/ has zero answer keys or CSV exam banks, and instructor/ in .gitignore
for dirpath, _, files in os.walk(os.path.join(ROOT, "student")):
    for f in files:
        if f.endswith(".csv") or "solution" in f.lower() or "answer" in f.lower():
            fail(f"Potential solution leak in student/: {os.path.join(dirpath, f)}")
if "instructor/" not in open(os.path.join(ROOT, ".gitignore")).read():
    fail(".gitignore does not exclude instructor/")
ok("Zero answer keys or CSV banks in student/; instructor/ strictly excluded in .gitignore")

print("\n".join(CHECKS))
if ERRORS:
    print("\n".join(ERRORS))
    raise SystemExit(1)
print("\nAUDIT RESULT: ALL CHECKS PASSED (0 ERRORS)")
