#!/usr/bin/env python3
"""Generate 14 lecture PPTX decks (15-18 slides) + 14 lab PPTX decks (10-11 slides) synced to chapters/labs.
Zero duration labels anywhere. Validates every generated PPTX archive via zipfile + ElementTree.
"""
import os, re, shutil, zipfile
import xml.etree.ElementTree as ET
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEC_DIR = os.path.join(ROOT, "student", "lectures")
LAB_DIR = os.path.join(ROOT, "student", "labs")
DOCS_LAB_DIR = os.path.join(ROOT, "docs", "labs")
for d in (LEC_DIR, LAB_DIR, DOCS_LAB_DIR):
    os.makedirs(d, exist_ok=True)

NAVY = RGBColor(0x0B, 0x16, 0x28)
SLATE = RGBColor(0x1E, 0x29, 0x3B)
BLUE = RGBColor(0x02, 0x84, 0xC7)
GOLD = RGBColor(0xE8, 0xB9, 0x49)
LIGHT = RGBColor(0xF8, 0xFA, 0xFC)
MUTED = RGBColor(0x64, 0x74, 0x8B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

def new_prs():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs

def add_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_title_slide(prs, kicker, title, subtitle):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, NAVY)
    bar = s.shapes.add_shape(1, Inches(0.8), Inches(1.5), Inches(2.2), Inches(0.1))
    bar.fill.solid(); bar.fill.fore_color.rgb = GOLD; bar.line.fill.background()
    tb = s.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(0.5))
    tf = tb.text_frame; p = tf.paragraphs[0]; p.text = kicker.upper()
    p.font.size = Pt(16); p.font.bold = True; p.font.color.rgb = BLUE
    tb = s.shapes.add_textbox(Inches(0.8), Inches(2.4), Inches(11.7), Inches(2.4))
    tf = tb.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]; p.text = title
    p.font.size = Pt(42); p.font.bold = True; p.font.color.rgb = WHITE
    tb = s.shapes.add_textbox(Inches(0.8), Inches(5.0), Inches(11.7), Inches(0.8))
    tf = tb.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]; p.text = subtitle
    p.font.size = Pt(20); p.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

def add_bullet_slide(prs, title, bullets, footer=""):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, LIGHT)
    hdr = s.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(1.05))
    hdr.fill.solid(); hdr.fill.fore_color.rgb = NAVY; hdr.line.fill.background()
    tb = s.shapes.add_textbox(Inches(0.7), Inches(0.22), Inches(11.9), Inches(0.65))
    tf = tb.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]; p.text = title
    p.font.size = Pt(26); p.font.bold = True; p.font.color.rgb = WHITE
    tb = s.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.7), Inches(5.3))
    tf = tb.text_frame; tf.word_wrap = True
    for i, b in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"•  {b}"
        p.font.size = Pt(19); p.font.color.rgb = SLATE
        p.space_after = Pt(14)
    if footer:
        fb = s.shapes.add_textbox(Inches(0.8), Inches(6.9), Inches(11.7), Inches(0.4))
        fp = fb.text_frame.paragraphs[0]; fp.text = footer
        fp.font.size = Pt(12); fp.font.color.rgb = MUTED

def clean_md(text):
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    text = re.sub(r'\$([^$]+)\$', r'\1', text)
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    return text.strip()

def parse_chapter(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    title = ""
    sections = []
    cur_h, cur_lines = None, []
    in_code = False
    for line in lines:
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if s.startswith("# ") and not title:
            title = s[2:].strip()
        elif s.startswith("## ") or s.startswith("### "):
            if cur_h:
                sections.append((cur_h, cur_lines))
            cur_h = re.sub(r'^#+\s*', '', s).strip()
            cur_lines = []
        elif s and not s.startswith("![") and not s.startswith("*Figure") and not s.startswith("| :---"):
            cur_lines.append(clean_md(s.lstrip("- ").lstrip("0123456789. ")))
    if cur_h:
        sections.append((cur_h, cur_lines))
    return title, sections

def validate_pptx(path):
    with zipfile.ZipFile(path, "r") as z:
        for name in z.namelist():
            if name.endswith(".xml") or name.endswith(".rels"):
                ET.fromstring(z.read(name))

# Map 14 teaching weeks -> chapter file & subtitle
WEEK_CHAPTERS = [
    (1, "01-multilevel-machines-and-evolution.md", "Multilevel Machines & Evolution"),
    (2, "02-computer-systems-organization.md", "CPU Organization, Pipelining & Endianness"),
    (3, "02-computer-systems-organization.md", "Hamming ECC, Storage, RAID & PCIe/CXL"),
    (4, "03-number-systems-and-floating-point.md", "Number Systems, Two's Complement & IEEE 754"),
    (5, "04-digital-logic-level.md", "Boolean Algebra, K-Maps & Combinational Logic"),
    (6, "04-digital-logic-level.md", "Sequential Logic, SRAM/DRAM & Buses"),
    (7, "05-microarchitecture-level.md", "Microarchitecture, Mic-1 Datapath & IJVM"),
    (9, "05-microarchitecture-level.md", "Pipelines, Hazards, Branch Prediction & OoO"),
    (10, "06-instruction-set-architecture.md", "ISA Design, Addressing Modes & LC-3"),
    (11, "07-operating-system-machine-level.md", "Virtual Memory, Paging, TLB & Virtualization"),
    (12, "08-assembly-language-level.md", "Assembly Language, Macros & Two-Pass Assembler"),
    (13, "08-assembly-language-level.md", "Linking, Loading, Dynamic Libraries & ASLR"),
    (14, "09-parallel-computer-architectures.md", "Multicore, MESI Coherence, Chiplets & UCIe 3.0"),
    (15, "10-performance-analysis-and-modern-frontiers.md", "Performance Laws, Roofline & Hardware Security"),
]

# Build 14 lecture decks (16 slides each)
for wk, ch_file, sub in WEEK_CHAPTERS:
    ch_path = os.path.join(ROOT, "chapters", ch_file)
    ch_title, sections = parse_chapter(ch_path)
    prs = new_prs()
    add_title_slide(prs, f"CSCI 450  •  Week {wk} Lecture", ch_title, f"{sub}  |  Yau Ka Cheung")
    # Pull content bullets across chapter sections to build exactly 16 slides
    slide_pool = []
    for h, lines in sections:
        chunks = [lines[i:i+4] for i in range(0, max(1, len(lines)), 4)]
        for ci, c in enumerate(chunks):
            pts = [x[:135] for x in c if x]
            if not pts:
                pts = ["Review canonical chapter diagram and worked derivation.", "Verify edge cases and unit conversions step by step."]
            hdr = h if ci == 0 else f"{h} (cont.)"
            slide_pool.append((hdr, pts))
    # Pad or trim to 14 body slides + 1 title + 1 closing = 16 slides
    target = 14
    while len(slide_pool) < target:
        idx = len(slide_pool) + 1
        slide_pool.append((f"Key Engineering Practice {idx}", [
            "Trace hardware state transitions explicitly before writing optimized code.",
            "Connect textbook invariants directly to modern x86-64, ARMv9, and RISC-V RVA23 hardware.",
            "Check memory latency, bandwidth ceilings, and energy proportionality alongside throughput."
        ]))
    for hdr, pts in slide_pool[:target]:
        add_bullet_slide(prs, hdr, pts, f"CSCI 450  •  Week {wk}  •  {ch_title}")
    add_bullet_slide(prs, "Summary & Next Steps", [
        f"Review all worked examples and Review Questions in {ch_title}.",
        f"Complete the companion Week {wk} hands-on lab exercise.",
        "Bring questions on derivations, assembly traces, or circuit behavior to discussion."
    ], f"Computer Architecture  •  Yau Ka Cheung")
    out_p = os.path.join(LEC_DIR, f"week-{wk:02d}-lecture.pptx")
    prs.save(out_p)
    validate_pptx(out_p)

# Build 14 lab decks (10 slides each) & copy to docs/labs/
for wk, ch_file, sub in WEEK_CHAPTERS:
    lab_md = os.path.join(ROOT, "labs", f"week-{wk:02d}-lab.md")
    title, secs = parse_chapter(lab_md)
    prs = new_prs()
    add_title_slide(prs, f"CSCI 450  •  Week {wk} Lab", title, f"Hands-On Systems Exercise  |  Yau Ka Cheung")
    lab_slides = [
        ("Lab Objectives", ["Apply weekly architectural concepts using live simulation or code.", "Measure or verify outputs against analytical formulas.", "Document edge cases and reproducibility steps."]),
        ("Environment & Toolchain", ["Terminal / Python 3 or Logisim Evolution / LC-3 Simulator.", "Keep all starter files organized in your working directory.", "Verify tool versions before running experiments."]),
        ("Core Concept Recap", [sub, "Connect theory directly to observable hardware/simulator state.", "Confirm bit widths, byte ordering, and units."]),
        ("Step 1: Setup & Baseline", ["Inspect starter code, circuit diagram, or input trace.", "Confirm baseline run completes cleanly with zero errors.", "Record initial configuration parameters."]),
        ("Step 2: Core Implementation", [secs[1][1][0][:140] if len(secs) > 1 and secs[1][1] else "Complete the primary lab task.", "Use clean modular logic and meaningful labels.", "Validate intermediate states incrementally."]),
        ("Step 3: Edge-Case Verification", ["Test boundary inputs (overflow, zero, single-bit faults, or cache misses).", "Compare observed outputs against manual hand calculations.", "Fix discrepancies before moving to analysis."]),
        ("Step 4: Quantitative Analysis", ["Record metrics in a structured table.", "Explain why observed behavior matches or deviates from ideal models.", "Note key hardware bottlenecks."]),
        ("Submission Checklist", ["Completed code, .circ circuit, or trace worksheet.", "Clear reproduction notes and test outputs.", "Brief engineering takeaway answering all prompts."]),
        ("Troubleshooting & Wrap-Up", ["Double-check signed vs. unsigned interpretations and PC+1 offsets.", "Check XML validity for Logisim .circ files before archiving.", "Proceed to the weekly review questions once verified."]),
    ]
    for hdr, pts in lab_slides:
        add_bullet_slide(prs, hdr, pts, f"CSCI 450  •  Week {wk} Lab  •  Yau Ka Cheung")
    out_p = os.path.join(LAB_DIR, f"week-{wk:02d}-lab.pptx")
    prs.save(out_p)
    validate_pptx(out_p)
    shutil.copy2(out_p, os.path.join(DOCS_LAB_DIR, f"week-{wk:02d}-lab.pptx"))

print("Generated and XML-validated 14 lecture PPTX (16 slides each) + 14 lab PPTX (10 slides each)!")
