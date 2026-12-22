#!/usr/bin/env python3
"""Generate 20 original vector SVG diagrams (2 per chapter) + diagrams/README.md."""
import os
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "diagrams", "charts")
os.makedirs(OUT, exist_ok=True)

STYLE = """
  text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; }
  .title { font-size: 16px; font-weight: 700; fill: #0F172A; }
  .subtitle { font-size: 11px; fill: #475569; }
  .label { font-size: 12px; font-weight: 600; fill: #0F172A; }
  .small { font-size: 10.5px; fill: #334155; }
  .mono { font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; font-size: 10.5px; fill: #0F172A; }
  .white { fill: #FFFFFF; font-size: 11.5px; font-weight: 600; }
"""

def wrap(w, h, title, subtitle, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
        f'<defs>'
        f'<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#334155"/></marker>'
        f'<marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="#0369A1"/></marker>'
        f'</defs>\n'
        f'<style>{STYLE}</style>\n'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>\n'
        f'<text x="24" y="30" class="title">{title}</text>\n'
        f'<text x="24" y="48" class="subtitle">{subtitle}</text>\n'
        f'{body}\n'
        f'</svg>\n'
    )

def box(x, y, w, h, fill, stroke, text, sub=None, text_cls="label", sub_cls="small"):
    cx = x + w / 2
    if sub:
        return (
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<text x="{cx}" y="{y + h/2 - 5}" text-anchor="middle" class="{text_cls}">{text}</text>'
            f'<text x="{cx}" y="{y + h/2 + 12}" text-anchor="middle" class="{sub_cls}">{sub}</text>'
        )
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
        f'<text x="{cx}" y="{y + h/2 + 4}" text-anchor="middle" class="{text_cls}">{text}</text>'
    )

def arrow(x1, y1, x2, y2, color="#334155", marker="arrow", dashed=False):
    dash = ' stroke-dasharray="5,3"' if dashed else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.6"{dash} marker-end="url(#{marker})"/>'

DIAGRAMS = []

def add_svg(filename, fig_num, caption, w, h, title, subtitle, body):
    svg = wrap(w, h, title, subtitle, body)
    # Validate XML strictly
    ET.fromstring(svg)
    path = os.path.join(OUT, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    DIAGRAMS.append((fig_num, filename, caption))

# --- Chapter 1 ---
levels = [
    ("Level 5", "Problem-Oriented Language Level", "C, Rust, Python, Java  •  Translation (Compiler)", "#0F172A", "#FFFFFF"),
    ("Level 4", "Assembly Language Level", "x86-64, ARMv9, RISC-V, LC-3  •  Translation (Assembler)", "#1E3A5F", "#FFFFFF"),
    ("Level 3", "Operating System Machine Level", "Virtual Memory, Traps, I/O  •  Partial Interpretation (OS)", "#1D4ED8", "#FFFFFF"),
    ("Level 2", "Instruction Set Architecture (ISA)", "Machine Opcodes, Registers  •  Interpretation (Microprogram / HW)", "#0284C7", "#FFFFFF"),
    ("Level 1", "Microarchitecture Level", "ALU, Datapath, Pipeline, Caches  •  Direct HW Execution", "#0D9488", "#FFFFFF"),
    ("Level 0", "Digital Logic Level", "CMOS Gates, Flip-Flops, SRAM/DRAM  •  Silicon Transistors", "#334155", "#FFFFFF"),
]
b = []
for i, (lv, name, desc, bg, fg) in enumerate(levels):
    y = 70 + i * 54
    b.append(f'<rect x="30" y="{y}" width="110" height="44" rx="6" fill="#E2E8F0" stroke="#94A3B8"/>')
    b.append(f'<text x="85" y="{y+26}" text-anchor="middle" class="label">{lv}</text>')
    b.append(f'<rect x="155" y="{y}" width="575" height="44" rx="6" fill="{bg}"/>')
    b.append(f'<text x="175" y="{y+19}" fill="{fg}" font-size="12.5" font-weight="700">{name}</text>')
    b.append(f'<text x="175" y="{y+35}" fill="#E2E8F0" font-size="10.5">{desc}</text>')
    if i < 5:
        b.append(arrow(440, y + 44, 440, y + 54, "#475569"))
add_svg("fig-01-01-six-level-machine.svg", "1.1", "Six-level computer organization hierarchy from problem-oriented languages down to digital logic gates.", 760, 410,
        "Figure 1.1: The Six-Level Computer Machine", "Mapping abstraction layers to translation and hardware interpretation mechanisms", "\n".join(b))

b = [
    box(30, 80, 130, 56, "#EFF6FF", "#2563EB", "1945–1955", "Vacuum Tubes (IAS)"),
    box(180, 80, 130, 56, "#EFF6FF", "#2563EB", "1955–1965", "Transistors (PDP-8)"),
    box(330, 80, 130, 56, "#ECFDF5", "#059669", "1965–1980", "SSI/MSI/LSI (IBM 360)"),
    box(480, 80, 130, 56, "#FEF3C7", "#D97706", "1980–2005", "VLSI / GHz Scaling"),
    box(630, 80, 130, 56, "#FEE2E2", "#DC2626", "2005–2026+", "Multicore &amp; Chiplets"),
    arrow(160, 108, 180, 108), arrow(310, 108, 330, 108), arrow(460, 108, 480, 108), arrow(610, 108, 630, 108),
    # Scaling curve area
    '<rect x="30" y="160" width="730" height="175" rx="6" fill="#FFFFFF" stroke="#CBD5E1"/>',
    '<line x1="70" y1="305" x2="730" y2="305" stroke="#64748B" stroke-width="1.2"/>',
    '<line x1="70" y1="180" x2="70" y2="305" stroke="#64748B" stroke-width="1.2"/>',
    '<text x="395" y="326" text-anchor="middle" class="small">Era (Qualitative Trend — Logarithmic Transistor Density vs. Single-Thread Clock)</text>',
    '<text x="52" y="245" text-anchor="middle" transform="rotate(-90 52 245)" class="small">Relative Growth</text>',
    '<path d="M 80 295 Q 240 275, 400 240 T 720 185" fill="none" stroke="#2563EB" stroke-width="2.5"/>',
    '<path d="M 80 295 Q 260 280, 440 215 L 540 202 L 720 198" fill="none" stroke="#DC2626" stroke-width="2.5" stroke-dasharray="6,3"/>',
    '<text x="580" y="182" fill="#2563EB" font-size="11" font-weight="700">Transistors / Package</text>',
    '<text x="560" y="220" fill="#DC2626" font-size="11" font-weight="700">Single-Core Clock (Dennard Wall)</text>',
]
add_svg("fig-01-02-evolution-moores-law.svg", "1.2", "Generations of computer hardware and the divergence between transistor scaling and single-core clock frequency.", 790, 360,
        "Figure 1.2: Computer Generations and Scaling Limits", "Moore's Law density growth continues via chiplets after Dennard scaling plateaued around 2005", "\n".join(b))

# --- Chapter 2 ---
b = [
    box(30, 80, 210, 170, "#F1F5F9", "#334155", "", ""),
    '<text x="135" y="102" text-anchor="middle" class="label">CPU (Processor)</text>',
    box(48, 118, 174, 34, "#DBEAFE", "#1D4ED8", "Control Unit (PC, IR)"),
    box(48, 162, 174, 34, "#DCFCE7", "#15803D", "Registers (R0–R7 / GPR)"),
    box(48, 206, 174, 34, "#FEF3C7", "#B45309", "ALU (Arithmetic &amp; Logic)"),
    box(300, 80, 160, 170, "#EFF6FF", "#2563EB", "Primary Memory", "DRAM / SRAM + ECC"),
    box(520, 80, 210, 75, "#ECFDF5", "#059669", "NVMe / Storage I/O", "PCIe 5.0/6.0 DMA"),
    box(520, 175, 210, 75, "#FEF2F2", "#DC2626", "Network / GPU / CXL", "CXL 3.1 Coherent Fabric"),
    # System Bus
    '<rect x="30" y="280" width="700" height="36" rx="6" fill="#1E293B"/>',
    '<text x="380" y="303" text-anchor="middle" class="white">Address Bus  •  Data Bus  •  Control Bus  (Memory Hierarchy &amp; System Interconnect)</text>',
    arrow(135, 250, 135, 280), arrow(380, 280, 380, 250), arrow(625, 250, 625, 280), arrow(625, 155, 625, 175),
]
add_svg("fig-02-01-system-organization.svg", "2.1", "Simplified computer system organization showing CPU internals, ECC primary memory, I/O controllers, and interconnect buses.", 760, 345,
        "Figure 2.1: Computer System Organization", "Core von Neumann datapath connected to memory and high-speed PCIe/CXL I/O subsystems", "\n".join(b))

# Hamming (12,8) code bit positions
bits = [
    ("1", "P1", True), ("2", "P2", True), ("3", "D1", False), ("4", "P4", True),
    ("5", "D2", False), ("6", "D3", False), ("7", "D4", False), ("8", "P8", True),
    ("9", "D5", False), ("10", "D6", False), ("11", "D7", False), ("12", "D8", False),
]
b = []
for i, (pos, lbl, is_p) in enumerate(bits):
    x = 30 + i * 58
    fill = "#FEF3C7" if is_p else "#DBEAFE"
    stroke = "#D97706" if is_p else "#2563EB"
    b.append(box(x, 90, 52, 54, fill, stroke, lbl, f"Bit {pos}"))
b.extend([
    '<text x="30" y="176" class="small"><tspan font-weight="700" fill="#B45309">P1</tspan> covers bits: 1, 3, 5, 7, 9, 11 (binary LSB = 1)</text>',
    '<text x="30" y="198" class="small"><tspan font-weight="700" fill="#B45309">P2</tspan> covers bits: 2, 3, 6, 7, 10, 11 (bit 1 = 1)</text>',
    '<text x="30" y="220" class="small"><tspan font-weight="700" fill="#B45309">P4</tspan> covers bits: 4, 5, 6, 7, 12 (bit 2 = 1)</text>',
    '<text x="30" y="242" class="small"><tspan font-weight="700" fill="#B45309">P8</tspan> covers bits: 8, 9, 10, 11, 12 (bit 3 = 1)</text>',
    box(410, 165, 315, 86, "#ECFDF5", "#059669", "Syndrome = [P8 P4 P2 P1]₂", "0000 = No Error  |  ≠ 0 = Bit Position to Flip"),
])
add_svg("fig-02-02-hamming-ecc.svg", "2.2", "Hamming (12,8) single-error-correcting layout showing parity bit placement and syndrome decoding.", 755, 280,
        "Figure 2.2: Hamming (12,8) Error-Correcting Code Layout", "Power-of-two parity check positions enable direct binary syndrome localization", "\n".join(b))

# --- Chapter 3 ---
b = [
    '<text x="30" y="88" class="label">IEEE 754 binary32 (Single Precision — 32 bits)</text>',
    box(30, 100, 60, 52, "#FEE2E2", "#DC2626", "S", "1 bit"),
    box(92, 100, 180, 52, "#FEF3C7", "#D97706", "Exponent (bias 127)", "8 bits [30:23]"),
    box(274, 100, 456, 52, "#DBEAFE", "#2563EB", "Fraction / Significand (implicit 1.f)", "23 bits [22:0]"),
    '<text x="30" y="192" class="label">IEEE 754 binary64 (Double Precision — 64 bits)</text>',
    box(30, 204, 52, 52, "#FEE2E2", "#DC2626", "S", "1 bit"),
    box(84, 204, 196, 52, "#FEF3C7", "#D97706", "Exponent (bias 1023)", "11 bits [62:52]"),
    box(282, 204, 448, 52, "#DBEAFE", "#2563EB", "Fraction / Significand", "52 bits [51:0]"),
    '<text x="30" y="294" class="label">Modern AI Formats (BF16 / FP8 E4M3 / FP4 E2M1)</text>',
    box(30, 306, 220, 48, "#F3E8FF", "#7C3AED", "BF16: 1S • 8E • 7M", "Same range as FP32"),
    box(265, 306, 220, 48, "#ECFDF5", "#059669", "FP8 (E4M3): 1S • 4E • 3M", "Transformer inference"),
    box(500, 306, 230, 48, "#FFF7ED", "#EA580C", "FP4 (E2M1): 1S • 2E • 1M", "Blackwell Tensor Core"),
]
add_svg("fig-03-01-ieee754-formats.svg", "3.1", "Bit-field layouts comparing IEEE 754 binary32/binary64 against modern AI reduced-precision floating-point formats.", 760, 385,
        "Figure 3.1: Floating-Point Bit-Field Formats", "Standard IEEE 754 scalar formats alongside BF16, FP8, and FP4 accelerator formats", "\n".join(b))

b = [
    box(40, 82, 160, 56, "#DBEAFE", "#2563EB", "0111 (+7)", "Max 4-bit signed"),
    box(220, 82, 160, 56, "#DBEAFE", "#2563EB", "0001 (+1)"),
    box(400, 82, 160, 56, "#DCFCE7", "#16A34A", "0000 (0)", "Unique zero"),
    box(580, 82, 150, 56, "#FEF3C7", "#D97706", "1111 (-1)"),
    box(40, 175, 160, 56, "#FEE2E2", "#DC2626", "1000 (-8)", "Min 4-bit signed"),
    box(220, 175, 220, 56, "#F8FAFC", "#475569", "Negate: Invert bits + 1", "~x + 1 = -x (mod 2ⁿ)"),
    box(460, 175, 270, 56, "#FFF7ED", "#EA580C", "Overflow: C_in(MSB) ≠ C_out(MSB)", "Same-sign operands → opposite sign"),
    arrow(200, 110, 220, 110), arrow(380, 110, 400, 110), arrow(560, 110, 580, 110),
]
add_svg("fig-03-02-twos-complement.svg", "3.2", "4-bit two's complement representation, unique zero, negation rule, and signed overflow detection.", 760, 265,
        "Figure 3.2: Two's Complement Arithmetic Properties", "Asymmetric range [-2^(n-1), 2^(n-1)-1] enables unified adder/subtractor hardware", "\n".join(b))

# --- Chapter 4 ---
b = [
    box(30, 80, 200, 100, "#EFF6FF", "#2563EB", "Full Adder (1-bit)", "S = A ⊕ B ⊕ Cᵢₙ"),
    '<text x="130" y="156" text-anchor="middle" class="mono">Cₒᵤₜ = AB + Cᵢₙ(A⊕B)</text>',
    box(275, 80, 210, 100, "#ECFDF5", "#059669", "3-to-8 Decoder", "Selects 1 of 8 outputs"),
    '<text x="380" y="156" text-anchor="middle" class="mono">Dᵢ = minterm(A₂,A₁,A₀)</text>',
    box(530, 80, 200, 100, "#FEF3C7", "#D97706", "8-to-1 Multiplexer", "Selects 1 data input"),
    '<text x="630" y="156" text-anchor="middle" class="mono">Y = ∑ Sᵢ · Dᵢ</text>',
    box(30, 210, 700, 76, "#FFFFFF", "#64748B", "BCD Seven-Segment Display Decoder (Assignment 2 Reference)",
        "4-bit packed decimal input (0000–1001) → K-map minimized SOP expressions for segments z1–z7 (don't cares: 1010–1111)"),
]
add_svg("fig-04-01-combinational-blocks.svg", "4.1", "Core combinational building blocks: full adder, 3-to-8 decoder, 8-to-1 multiplexer, and BCD 7-segment decoder.", 760, 315,
        "Figure 4.1: Combinational Logic Building Blocks", "Foundational MSI components used to build ALUs, address decoders, and display drivers", "\n".join(b))

b = [
    box(30, 85, 200, 90, "#DBEAFE", "#2563EB", "SR Latch (NOR/NAND)", "Level-sensitive memory"),
    box(280, 85, 200, 90, "#ECFDF5", "#059669", "Clocked D Latch", "Eliminates S=R=1 state"),
    box(530, 85, 200, 90, "#F3E8FF", "#7C3AED", "Edge-Triggered D FF", "Captures D on CLK ↑"),
    arrow(230, 130, 280, 130), arrow(480, 130, 530, 130),
    box(30, 210, 340, 78, "#FEF3C7", "#D97706", "SRAM Cell (6T CMOS)", "Fast, static, no refresh • Used in L1/L2/L3 caches"),
    box(390, 210, 340, 78, "#FEE2E2", "#DC2626", "DRAM Cell (1T1C)", "Dense, volatile, requires refresh • Main memory"),
]
add_svg("fig-04-02-sequential-memory.svg", "4.2", "Progression from SR latch to edge-triggered D flip-flop alongside 6T SRAM and 1T1C DRAM cell tradeoffs.", 760, 320,
        "Figure 4.2: Sequential Elements and Memory Cells", "Bistable storage elements form CPU registers, SRAM caches, and DRAM arrays", "\n".join(b))

# --- Chapter 5 ---
b = [
    box(30, 80, 180, 150, "#EFF6FF", "#2563EB", "Register File", "MAR, MDR, PC, MBR\nSP, LV, CPP, TOS, OPC, H"),
    box(270, 95, 160, 120, "#FEF3C7", "#D97706", "ALU + Shifter", "6-bit control\nN, Z flags"),
    box(490, 80, 240, 150, "#F3E8FF", "#7C3AED", "Control Store (ROM)", "512 × 36-bit µ-instructions\nMPC → MIR → Signals"),
    arrow(210, 135, 270, 135, "#0369A1", "arrow-blue"),
    arrow(270, 175, 210, 175, "#334155"),
    arrow(490, 155, 430, 155, "#7C3AED"),
    '<text x="240" y="126" text-anchor="middle" class="mono">B bus</text>',
    '<text x="240" y="192" text-anchor="middle" class="mono">C bus</text>',
    box(30, 260, 700, 52, "#1E293B", "#0F172A", "Subcycle Timing:  (1) Decode MIR  →  (2) Drive B/H buses  →  (3) ALU &amp; Shifter compute  →  (4) Latch C bus", None, "white"),
]
add_svg("fig-05-01-mic1-datapath.svg", "5.1", "Simplified Mic-1 microarchitecture datapath with B/C buses, ALU/shifter, and 36-bit control store.", 760, 340,
        "Figure 5.1: The Mic-1 Microarchitecture Datapath", "Classic single-cycle-per-microinstruction design illustrating IJVM interpretation", "\n".join(b))

stages = ["IF", "ID", "EX", "MEM", "WB"]
colors = ["#DBEAFE", "#E0E7FF", "#FEF3C7", "#DCFCE7", "#F3E8FF"]
strokes = ["#2563EB", "#4F46E5", "#D97706", "#16A34A", "#7C3AED"]
b = []
for c in range(1, 9):
    b.append(f'<text x="{120 + (c-1)*72}" y="78" text-anchor="middle" class="small">C{c}</text>')
for row in range(4):
    y = 92 + row * 46
    b.append(f'<text x="32" y="{y+24}" class="label">Inst {row+1}</text>')
    for s_idx, (st, col, strk) in enumerate(zip(stages, colors, strokes)):
        x = 90 + (row + s_idx) * 72
        b.append(box(x, y, 64, 36, col, strk, st))
b.append(box(30, 290, 700, 44, "#FFF7ED", "#EA580C",
             "Modern Out-of-Order Front End (Zen 5 / Lion Cove): Dual-bank Decode → Register Renaming → ROB → Superscalar Execution"))
add_svg("fig-05-02-pipeline-stages.svg", "5.2", "Five-stage instruction pipeline overlap diagram contrasted with modern superscalar out-of-order front ends.", 760, 360,
        "Figure 5.2: Instruction Pipelining and Overlap", "Ideal 1 CPI throughput once filled; hazards resolved via forwarding, stalls, and branch prediction", "\n".join(b))

# --- Chapter 6 ---
b = [
    '<text x="30" y="88" class="label">LC-3 16-bit Instruction Encoding (Example: ADD DR, SR1, SR2 / imm5)</text>',
    box(30, 100, 160, 50, "#DBEAFE", "#2563EB", "0001 (Opcode)", "[15:12]"),
    box(192, 100, 120, 50, "#DCFCE7", "#16A34A", "DR", "[11:9]"),
    box(314, 100, 120, 50, "#DCFCE7", "#16A34A", "SR1", "[8:6]"),
    box(436, 100, 54, 50, "#FEF3C7", "#D97706", "0", "[5]"),
    box(492, 100, 104, 50, "#E2E8F0", "#64748B", "00", "[4:3]"),
    box(598, 100, 132, 50, "#F3E8FF", "#7C3AED", "SR2", "[2:0]"),
    '<text x="30" y="186" class="label">ISA Family Comparison (Fixed vs. Variable Length)</text>',
    box(30, 200, 220, 86, "#EFF6FF", "#2563EB", "x86-64 (CISC)", "1–15 bytes • Variable\nLegacy + AVX-512"),
    box(270, 200, 220, 86, "#ECFDF5", "#059669", "ARMv9-A (RISC)", "32-bit fixed • Load/Store\nSVE2 + TrustZone"),
    box(510, 200, 220, 86, "#FEF3C7", "#D97706", "RISC-V RVA23 (Open)", "32-bit (+16-bit C)\nMandatory V &amp; H ext."),
]
add_svg("fig-06-01-isa-formats.svg", "6.1", "LC-3 16-bit instruction format alongside x86-64, ARMv9-A, and RISC-V RVA23 architecture profiles.", 760, 315,
        "Figure 6.1: Instruction Formats Across ISA Families", "Balancing encoding density, decoder simplicity, and vector/virtualization extensions", "\n".join(b))

b = [
    box(30, 82, 320, 54, "#FEE2E2", "#DC2626", "0x0000 – 0x2FFF", "Trap Vector Table &amp; OS / Kernel Space"),
    box(30, 142, 320, 74, "#DBEAFE", "#2563EB", "0x3000 – 0xFDFF", "User Program Text, Data, Heap &amp; Stack"),
    box(30, 222, 320, 54, "#FEF3C7", "#D97706", "0xFE00 – 0xFFFF", "Memory-Mapped I/O Registers (KBSR/DDR)"),
    box(390, 82, 340, 194, "#FFFFFF", "#475569", "", ""),
    '<text x="560" y="108" text-anchor="middle" class="label">Addressing Modes</text>',
    '<text x="410" y="135" class="mono">Immediate:    OP Rd, #imm</text>',
    '<text x="410" y="159" class="mono">Register:     OP Rd, Rs1, Rs2</text>',
    '<text x="410" y="183" class="mono">PC-Relative:  LD Rd, PC + offset9</text>',
    '<text x="410" y="207" class="mono">Indirect:     LDI Rd, M[M[PC+off]]</text>',
    '<text x="410" y="231" class="mono">Base+Offset:  LDR Rd, BaseR + off6</text>',
    '<text x="410" y="255" class="mono">Cond. Codes:  N (neg) | Z (zero) | P (pos)</text>',
]
add_svg("fig-06-02-lc3-memory-modes.svg", "6.2", "LC-3 16-bit memory map regions and core instruction addressing modes.", 760, 305,
        "Figure 6.2: LC-3 Memory Map and Addressing Modes", "Educational 16-bit load-store ISA demonstrating privilege boundaries and MMIO", "\n".join(b))

# --- Chapter 7 ---
b = [
    '<text x="30" y="88" class="label">48-bit Canonical Virtual Address Translation (4-Level Paging)</text>',
    box(30, 100, 115, 48, "#F3E8FF", "#7C3AED", "PML4 (9b)"),
    box(150, 100, 115, 48, "#DBEAFE", "#2563EB", "PDPT (9b)"),
    box(270, 100, 115, 48, "#DBEAFE", "#2563EB", "PD (9b)"),
    box(390, 100, 115, 48, "#DBEAFE", "#2563EB", "PT (9b)"),
    box(510, 100, 220, 48, "#DCFCE7", "#16A34A", "Page Offset (12b = 4 KiB)"),
    box(30, 185, 210, 74, "#FEF3C7", "#D97706", "TLB (Fast Cache)", "VPN → PPN in 1 cycle"),
    box(290, 185, 210, 74, "#EFF6FF", "#2563EB", "Page Table Walk", "On TLB miss (CR3/TTBR0)"),
    box(550, 185, 180, 74, "#ECFDF5", "#059669", "Physical Address", "PPN || Page Offset"),
    arrow(240, 222, 290, 222), arrow(500, 222, 550, 222),
    '<text x="265" y="212" text-anchor="middle" class="small">Miss</text>',
    '<text x="380" y="288" text-anchor="middle" class="small">Page Fault (Present = 0) → Trap to OS Kernel → Swap from NVMe/Disk → Update PTE &amp; Retry</text>',
]
add_svg("fig-07-01-virtual-memory-tlb.svg", "7.1", "Four-level virtual-to-physical address translation with TLB lookup, page table walk, and page fault path.", 760, 315,
        "Figure 7.1: Virtual Memory Translation and TLB", "Translating 48-bit virtual addresses into 4 KiB physical page frames with hardware protection", "\n".join(b))

b = [
    box(30, 90, 200, 110, "#EFF6FF", "#2563EB", "Guest VM 1 (Ring 1/0)", "Apps + Guest OS"),
    box(280, 90, 200, 110, "#EFF6FF", "#2563EB", "Guest VM 2 (Ring 1/0)", "Apps + Guest OS"),
    box(530, 90, 200, 110, "#ECFDF5", "#059669", "Secure Enclave / TEE", "Isolated Execution"),
    box(30, 222, 700, 48, "#1E3A5F", "#0F172A", "Hypervisor / VMM (VT-x / AMD-V / ARMv9 H / RISC-V H Extension) — Second-Stage Page Tables", None, "white"),
    box(30, 282, 700, 42, "#334155", "#0F172A", "Physical Hardware: CPU Cores  •  MMU (EPT/NPT)  •  IOMMU  •  DRAM / NVMe", None, "white"),
]
add_svg("fig-07-02-virtualization-layers.svg", "7.2", "Hardware-assisted virtualization stack with nested page tables and IOMMU isolation.", 760, 345,
        "Figure 7.2: Hardware Virtualization Architecture", "Two-dimensional address translation (GVA → GPA → HPA) accelerates cloud multi-tenancy", "\n".join(b))

# --- Chapter 8 ---
b = [
    box(30, 100, 130, 70, "#EFF6FF", "#2563EB", "Source (.asm)", "Mnemonics\n&amp; Macros"),
    box(195, 100, 150, 70, "#FEF3C7", "#D97706", "Pass 1 Assembler", "Build Symbol Table\n&amp; Advance ILC"),
    box(380, 100, 150, 70, "#DCFCE7", "#16A34A", "Pass 2 Assembler", "Emit Machine Code\n&amp; Relocations"),
    box(565, 100, 165, 70, "#F3E8FF", "#7C3AED", "Linker / Loader", "Resolve External\nSymbols &amp; Load"),
    arrow(160, 135, 195, 135), arrow(345, 135, 380, 135), arrow(530, 135, 565, 135),
    box(30, 200, 315, 68, "#FFFFFF", "#64748B", "Pass 1 Tables", "Symbol Table  •  Opcode Table  •  Literal Pool"),
    box(380, 200, 350, 68, "#FFFFFF", "#64748B", "Object File (ELF / PE / Mach-O)", ".text  •  .data  •  .bss  •  .symtab  •  .rela.text"),
]
add_svg("fig-08-01-two-pass-assembler.svg", "8.1", "Two-pass assembler pipeline from assembly source through symbol table construction, object emission, and linking.", 760, 300,
        "Figure 8.1: Two-Pass Assembler and Linking Pipeline", "Separating symbol discovery from encoding solves forward-reference jumps cleanly", "\n".join(b))

b = [
    box(30, 88, 220, 110, "#EFF6FF", "#2563EB", "Process A", "Virtual Addr 0x400000\nPrivate .data/.bss"),
    box(275, 88, 220, 110, "#ECFDF5", "#059669", "Shared Library (DLL/.so)", "Read-only .text page\nLoaded once in RAM"),
    box(520, 88, 210, 110, "#EFF6FF", "#2563EB", "Process B", "Virtual Addr 0x7F1000\nPrivate .data/.bss"),
    arrow(250, 143, 275, 143), arrow(520, 143, 495, 143),
    box(30, 225, 700, 50, "#FFF7ED", "#EA580C", "Position-Independent Code (PIC) + GOT/PLT + ASLR: Randomizes load bases to harden against memory exploits"),
]
add_svg("fig-08-02-dynamic-linking.svg", "8.2", "Shared library dynamic linking with copy-on-write data pages, GOT/PLT indirection, and ASLR.", 760, 305,
        "Figure 8.2: Dynamic Linking and Position-Independent Code", "Memory-efficient sharing across processes paired with address-space layout randomization", "\n".join(b))

# --- Chapter 9 ---
b = [
    box(30, 85, 160, 80, "#DBEAFE", "#2563EB", "Modified (M)", "Dirty, exclusive copy"),
    box(225, 85, 160, 80, "#DCFCE7", "#16A34A", "Exclusive (E)", "Clean, only copy"),
    box(420, 85, 160, 80, "#FEF3C7", "#D97706", "Shared (S)", "Clean, ≥1 caches"),
    box(615, 85, 115, 80, "#FEE2E2", "#DC2626", "Invalid (I)", "Stale / empty"),
    arrow(225, 125, 190, 125), arrow(420, 125, 385, 125), arrow(615, 125, 580, 125),
    box(30, 198, 700, 74, "#FFFFFF", "#475569", "Snooping / Directory Bus Protocol (MESI / MOESI / ARM CHI)",
        "Read Miss (BusRd) • Read-for-Ownership (BusRdX) • Write-back on eviction • Prevents stale copies across L1/L2 caches"),
]
add_svg("fig-09-01-mesi-coherence.svg", "9.1", "MESI cache coherence four-state protocol regulating read/write transitions across multicore private caches.", 760, 305,
        "Figure 9.1: MESI Cache Coherence States", "Maintaining single-writer / multiple-reader invariants across symmetric multiprocessor cores", "\n".join(b))

b = [
    box(30, 80, 290, 150, "#EFF6FF", "#2563EB", "Compute Chiplet 0", "104B transistors • Shared L2\nTensor Cores (FP4/FP8)"),
    box(440, 80, 290, 150, "#EFF6FF", "#2563EB", "Compute Chiplet 1", "104B transistors • Shared L2\nTensor Cores (FP4/FP8)"),
    box(320, 115, 120, 80, "#FEF3C7", "#D97706", "NV-HBI / UCIe", "10 TB/s\nCoherent D2D"),
    arrow(320, 155, 320, 155),
    '<line x1="320" y1="155" x2="440" y2="155" stroke="#B45309" stroke-width="2" stroke-dasharray="4,2"/>',
    box(30, 250, 165, 56, "#ECFDF5", "#059669", "HBM3E Stacks", "8 TB/s total"),
    box(210, 250, 165, 56, "#ECFDF5", "#059669", "HBM3E Stacks", "192 GB capacity"),
    box(390, 250, 165, 56, "#F3E8FF", "#7C3AED", "NVLink 5 / C2C", "1.8 TB/s / 900 GB/s"),
    box(570, 250, 160, 56, "#FEE2E2", "#DC2626", "PCIe 6.0 / CXL 3.1", "64 GT/s PAM4"),
]
add_svg("fig-09-02-chiplet-blackwell.svg", "9.2", "Dual-die chiplet accelerator architecture modeled on Blackwell NV-HBI and UCIe 3.0 packaging principles.", 760, 335,
        "Figure 9.2: Chiplet-Scale Accelerator Architecture", "Overcoming reticle limits with coherent 10 TB/s die-to-die fabrics and HBM3E memory stacks", "\n".join(b))

# --- Chapter 10 ---
b = [
    '<rect x="65" y="75" width="640" height="215" fill="#FFFFFF" stroke="#CBD5E1"/>',
    '<line x1="95" y1="260" x2="675" y2="260" stroke="#334155" stroke-width="1.5"/>',
    '<line x1="95" y1="95" x2="95" y2="260" stroke="#334155" stroke-width="1.5"/>',
    # Roofline curve
    '<line x1="95" y1="230" x2="360" y2="115" stroke="#DC2626" stroke-width="3"/>',
    '<line x1="360" y1="115" x2="660" y2="115" stroke="#2563EB" stroke-width="3"/>',
    '<circle cx="360" cy="115" r="5" fill="#0F172A"/>',
    '<text x="200" y="158" fill="#DC2626" font-size="11.5" font-weight="700" transform="rotate(-23 200 158)">Memory Bandwidth Roof</text>',
    '<text x="495" y="106" text-anchor="middle" fill="#2563EB" font-size="11.5" font-weight="700">Peak Compute Roof (FLOP/s)</text>',
    '<text x="360" y="138" text-anchor="middle" class="small">Ridge Point (I*)</text>',
    '<text x="385" y="280" text-anchor="middle" class="small">Arithmetic Intensity (FLOPs / Byte transferred from DRAM/HBM)</text>',
    '<text x="80" y="180" text-anchor="middle" transform="rotate(-90 80 180)" class="small">Attainable Perf</text>',
    box(130, 305, 500, 40, "#EFF6FF", "#2563EB", "Performance = min(Peak Compute,  Arithmetic Intensity × Memory Bandwidth)"),
]
add_svg("fig-10-01-roofline-model.svg", "10.1", "The Roofline performance model separating memory-bandwidth-bound and compute-bound execution regimes.", 760, 365,
        "Figure 10.1: The Roofline Performance Model", "Visualizing attainable throughput as a function of arithmetic intensity and memory bandwidth", "\n".join(b))

b = [
    box(30, 88, 210, 96, "#FEE2E2", "#DC2626", "Speculative Window", "Branch mispredict +\nCache-timed load"),
    box(275, 88, 210, 96, "#FEF3C7", "#D97706", "Microarchitectural Leak", "L1D / BTB / Port state\n(Spectre / Meltdown)"),
    box(520, 88, 210, 96, "#ECFDF5", "#059669", "Hardware Mitigations", "IBRS/eIBRS, LFENCE,\nKPTI, Constant-Time"),
    arrow(240, 136, 275, 136), arrow(485, 136, 520, 136),
    box(30, 214, 700, 62, "#FFFFFF", "#475569", "Iron Law of CPU Performance",
        "CPU Time = Instruction Count  ×  CPI  ×  Clock Cycle Time   |   Amdahl's Law: S = 1 / ((1 − f) + f / k)"),
]
add_svg("fig-10-02-security-and-iron-law.svg", "10.2", "Transient-execution side-channel pipeline alongside the Iron Law of CPU performance and Amdahl's Law.", 760, 305,
        "Figure 10.2: Transient Execution Security &amp; Iron Law", "Balancing speculative performance optimizations against microarchitectural isolation", "\n".join(b))

# Write diagrams/README.md 1-to-1 figure index
lines = [
    "# Vector Diagram Index",
    "",
    "All diagrams in `diagrams/charts/` are original vector SVGs validated with Python `xml.etree.ElementTree` and synchronized 1-to-1 with chapter figure captions.",
    "",
    "| Figure | File | Caption |",
    "| :--- | :--- | :--- |",
]
for num, fname, cap in DIAGRAMS:
    lines.append(f"| Figure {num} | `charts/{fname}` | {cap} |")
lines.append("")

with open(os.path.join(ROOT, "diagrams", "README.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Generated and XML-validated {len(DIAGRAMS)} SVG diagrams + diagrams/README.md")
