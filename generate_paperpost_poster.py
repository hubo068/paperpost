from pathlib import Path
import html
import math

from PIL import Image, ImageDraw, ImageFont


OUT_DIR = Path("paperpost_output")
OUT_DIR.mkdir(exist_ok=True)

PNG_PATH = OUT_DIR / "machine_learning_teaching_reform_poster.png"
PDF_PATH = OUT_DIR / "machine_learning_teaching_reform_poster.pdf"
HTML_PATH = OUT_DIR / "machine_learning_teaching_reform_poster.html"

W, H = 1800, 2400

COLORS = {
    "paper": "#fbf7ee",
    "navy": "#102747",
    "blue": "#2e6f9e",
    "red": "#d84a3a",
    "gold": "#d7a642",
    "muted": "#5d6470",
    "line": "#18375d",
    "soft_blue": "#eef5f8",
    "dark_card": "#0b2a4a",
    "white": "#ffffff",
}


def font(path, size):
    return ImageFont.truetype(path, size)


FONT_SERIF = "C:/Windows/Fonts/times.ttf"
FONT_SERIF_BOLD = "C:/Windows/Fonts/timesbd.ttf"
FONT_SANS = "C:/Windows/Fonts/arial.ttf"
FONT_SANS_BOLD = "C:/Windows/Fonts/arialbd.ttf"

f_title = font(FONT_SERIF_BOLD, 60)
f_subtitle = font(FONT_SANS, 28)
f_author = font(FONT_SERIF, 31)
f_meta = font(FONT_SANS, 24)
f_section = font(FONT_SERIF_BOLD, 45)
f_section_small = font(FONT_SANS_BOLD, 28)
f_thesis = font(FONT_SERIF_BOLD, 35)
f_h2 = font(FONT_SANS_BOLD, 31)
f_h3 = font(FONT_SANS_BOLD, 27)
f_body = font(FONT_SANS, 24)
f_body_bold = font(FONT_SANS_BOLD, 25)
f_small = font(FONT_SANS, 21)
f_tiny = font(FONT_SANS, 18)
f_icon = font(FONT_SANS_BOLD, 38)


def hex_to_rgb(value):
    value = value.strip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def txt_size(draw, text, font_obj):
    if not text:
        return 0, 0
    box = draw.textbbox((0, 0), text, font=font_obj)
    return box[2] - box[0], box[3] - box[1]


def wrap_text(draw, text, font_obj, max_width):
    lines = []
    for raw_para in str(text).split("\n"):
        words = raw_para.strip().split()
        if not words:
            lines.append("")
            continue
        line = ""
        for word in words:
            test = word if not line else line + " " + word
            if txt_size(draw, test, font_obj)[0] <= max_width:
                line = test
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_wrapped(draw, xy, text, font_obj, fill, max_width, line_gap=8, max_lines=None):
    x, y = xy
    lines = wrap_text(draw, text, font_obj, max_width)
    if max_lines is not None:
        lines = lines[:max_lines]
    _, line_h = txt_size(draw, "Ag", font_obj)
    for line in lines:
        draw.text((x, y), line, font=font_obj, fill=fill)
        y += line_h + line_gap
    return y


def centered_text(draw, box, text, font_obj, fill, line_gap=6):
    x1, y1, x2, y2 = box
    lines = wrap_text(draw, text, font_obj, x2 - x1 - 16)
    _, line_h = txt_size(draw, "Ag", font_obj)
    total_h = len(lines) * line_h + max(0, len(lines) - 1) * line_gap
    y = y1 + (y2 - y1 - total_h) / 2
    for line in lines:
        tw, _ = txt_size(draw, line, font_obj)
        draw.text((x1 + (x2 - x1 - tw) / 2, y), line, font=font_obj, fill=fill)
        y += line_h + line_gap


def rounded(draw, box, radius=10, fill=None, outline=None, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def line(draw, a, b, fill, width=4):
    draw.line([a, b], fill=fill, width=width)


def arrow(draw, start, end, fill, width=5):
    line(draw, start, end, fill, width)
    sx, sy = start
    ex, ey = end
    ang = math.atan2(ey - sy, ex - sx)
    size = 18
    pts = [
        (ex, ey),
        (ex - size * math.cos(ang - 0.45), ey - size * math.sin(ang - 0.45)),
        (ex - size * math.cos(ang + 0.45), ey - size * math.sin(ang + 0.45)),
    ]
    draw.polygon(pts, fill=fill)


def icon_node(draw, center, label, sub, color):
    x, y = center
    draw.ellipse((x - 46, y - 46, x + 46, y + 46), fill=COLORS["paper"], outline=color, width=4)
    tw, th = txt_size(draw, label, f_icon)
    draw.text((x - tw / 2, y - th / 2 - 6), label, font=f_icon, fill=color)
    tw, _ = txt_size(draw, sub, f_small)
    draw.text((x - tw / 2, y + 55), sub, font=f_small, fill=COLORS["navy"])


def esc(s):
    return html.escape(str(s), quote=True)


img = Image.new("RGB", (W, H), hex_to_rgb(COLORS["paper"]))
draw = ImageDraw.Draw(img)
draw.rectangle((0, 0, W, 330), fill="#fffaf2")
draw.rectangle((0, 2140, W, H), fill="#fffaf2")

M = 60

# Header icon
draw.ellipse((70, 62, 205, 197), fill="#fff3e8", outline=COLORS["red"], width=5)
for cx, cy in [(105, 105), (165, 105), (135, 155)]:
    draw.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=COLORS["red"])
line(draw, (105, 105), (165, 105), COLORS["red"], 4)
line(draw, (105, 105), (135, 155), COLORS["red"], 4)
line(draw, (165, 105), (135, 155), COLORS["red"], 4)
tw, _ = txt_size(draw, "KG", f_icon)
draw.text((137 - tw / 2, 200), "KG", font=f_icon, fill=COLORS["navy"])

# Header title
title = "Inquiry-Based Project Teaching Reform\nin Machine Learning Courses"
title_bottom = draw_wrapped(draw, (270, 46), title, f_title, COLORS["navy"], 980, line_gap=0)
subtitle = "Empowered by Knowledge Graphs and Large Language Models"
sub_bottom = draw_wrapped(draw, (285, title_bottom + 8), subtitle, f_subtitle, COLORS["navy"], 990, line_gap=5)
authors = "Hu Bo / Zhuang Jinghui / Liu Yu"
draw.text((430, sub_bottom + 14), authors, font=f_author, fill=COLORS["navy"])
aff = "School of Big Data and Computer Science, Guangdong Baiyun University  |  Network and Information Center, Sun Yat-sen University"
draw_wrapped(draw, (350, sub_bottom + 52), aff, f_small, COLORS["navy"], 1020, line_gap=2, max_lines=2)

meta_x = 1348
draw.text((meta_x, 72), "Academic Poster", font=f_h3, fill=COLORS["navy"])
draw.text((meta_x, 116), "PDF draft V1.2  |  13 pages", font=f_meta, fill=COLORS["muted"])
draw.text((meta_x, 154), "Teaching practice: 2024-2025", font=f_meta, fill=COLORS["muted"])
draw.text((meta_x, 192), "n = 45 experimental / 43 control", font=f_meta, fill=COLORS["muted"])
draw.text((meta_x, 230), "Contact: liuyu68@mail.sysu.edu.cn", font=f_meta, fill=COLORS["muted"])
draw.text((meta_x, 268), "Venue / DOI: not in PDF", font=f_meta, fill=COLORS["red"])
draw.line((M, 370, W - M, 370), fill=COLORS["navy"], width=5)

# Upper argument band
thesis = (
    "To address the gap between theory and practice, lagging frontier content, "
    "and insufficient higher-order thinking training in applied undergraduate "
    "machine learning courses, the paper proposes a triadic model: Knowledge Graph, "
    "Practice Platform, and Large Language Model."
)
draw_wrapped(draw, (80, 422), thesis, f_thesis, COLORS["navy"], 680, line_gap=15)

rounded(draw, (835, 398, 1015, 468), 8, "#ffffff", COLORS["navy"], 3)
centered_text(draw, (835, 398, 1015, 468), "Traditional\nTeaching", f_body_bold, COLORS["navy"])
rounded(draw, (835, 548, 1015, 618), 8, "#ffffff", COLORS["navy"], 3)
centered_text(draw, (835, 548, 1015, 618), "Passive\nStudent Role", f_body_bold, COLORS["navy"])
line(draw, (925, 468), (925, 548), COLORS["navy"], 4)
arrow(draw, (1060, 508), (1168, 508), COLORS["red"], 7)
draw.text((1066, 462), "Reframe", font=f_h3, fill=COLORS["red"])

tri = [(1390, 392), (1210, 670), (1580, 670)]
line(draw, tri[0], tri[1], COLORS["navy"], 4)
line(draw, tri[1], tri[2], COLORS["navy"], 4)
line(draw, tri[2], tri[0], COLORS["navy"], 4)
icon_node(draw, tri[0], "KG", "Navigation", COLORS["blue"])
icon_node(draw, tri[1], "P", "Platform", COLORS["gold"])
icon_node(draw, tri[2], "LLM", "Inquiry", COLORS["red"])
draw_wrapped(draw, (1280, 510), "Theory guides practice\nPractice drives inquiry\nInquiry deepens understanding", f_small, COLORS["navy"], 240, line_gap=4)
draw.text((1190, 742), "Triadic Intelligent Teaching Framework", font=f_h3, fill=COLORS["navy"])

# Main mechanism panel
panel = (50, 800, 1750, 1715)
rounded(draw, panel, 14, "#fffdf8", COLORS["red"], 4)
draw.text((100, 835), "Teaching Reform Mechanism", font=f_section, fill=COLORS["red"])
draw.line((900, 905, 900, 1680), fill=COLORS["line"], width=3)

left_x, left_y = 100, 930
layers = [
    ("Layer 1  Pain Points", "Theory-practice disconnect; frontier lag; weak innovation, critique, and human-AI collaboration."),
    ("Layer 2  Two-Layer Knowledge Graph", "Traditional ML layer linked with AI frontier applications through six relation types: algorithms, Transformer, prompts, LLM evaluation, and AI ethics."),
    ("Layer 3  Progressive Practice Platform", "EduCoder / Touge carries a sequence: 6-week basic verification, 8-week comprehensive exploration, and 4-week innovation challenge."),
    ("Layer 4  LLM Collaboration", "LLMs act as inquiry tools, coding assistants, and thinking partners; students submit dialogue logs and reflection reports."),
    ("Layer 5  Process-Based Assessment", "Innovation 30% + technology integration 30% + critical and ethical evaluation 20% + engineering norms 20%."),
]
y = left_y
for i, (head, body) in enumerate(layers):
    h = 116 if i != 1 else 136
    rounded(draw, (left_x, y, 840, y + h), 10, COLORS["soft_blue"] if i % 2 else "#ffffff", COLORS["navy"], 3)
    draw.text((left_x + 22, y + 14), head, font=f_h3, fill=COLORS["navy"])
    draw_wrapped(draw, (left_x + 22, y + 58), body, f_tiny, COLORS["navy"], 695, line_gap=4, max_lines=3)
    if i < len(layers) - 1:
        arrow(draw, (470, y + h + 3), (470, y + h + 29), COLORS["navy"], 4)
    y += h + 30

rx = 940
draw.text((rx, 940), "Project Cases", font=f_h2, fill=COLORS["navy"])
rounded(draw, (rx, 990, 1685, 1242), 10, "#ffffff", COLORS["navy"], 3)
draw.ellipse((rx + 24, 1028, rx + 84, 1088), fill=COLORS["red"])
centered_text(draw, (rx + 24, 1028, rx + 84, 1088), "A", f_h3, COLORS["white"])
draw.text((rx + 110, 1020), "Comprehensive Exploration: Prompt-Based Model Lab", font=f_body_bold, fill=COLORS["red"])
case_a = (
    "Using the UCI Adult prediction task, students prompt LLMs to compare "
    "regression, decision tree, and random forest solutions, practicing "
    "decomposition, evaluation, and technical selection."
)
draw_wrapped(draw, (rx + 110, 1064), case_a, f_small, COLORS["navy"], 560, line_gap=6, max_lines=3)
arrow(draw, (rx + 130, 1185), (rx + 260, 1185), COLORS["gold"], 4)
arrow(draw, (rx + 330, 1185), (rx + 460, 1185), COLORS["gold"], 4)
for bx, label in [(rx + 40, "Prompt"), (rx + 265, "Models"), (rx + 488, "Report")]:
    rounded(draw, (bx, 1152, bx + 150, 1218), 8, "#fff8e5", COLORS["gold"], 3)
    centered_text(draw, (bx, 1152, bx + 150, 1218), label, f_small, COLORS["navy"])

rounded(draw, (rx, 1270, 1685, 1545), 10, "#ffffff", COLORS["navy"], 3)
draw.ellipse((rx + 24, 1308, rx + 84, 1368), fill=COLORS["navy"])
centered_text(draw, (rx + 24, 1308, rx + 84, 1368), "B", f_h3, COLORS["white"])
draw.text((rx + 110, 1300), "Innovation Challenge: Lightweight AI Prototype", font=f_body_bold, fill=COLORS["navy"])
case_b = (
    "Student teams choose authentic scenarios, such as a campus forum comment filter "
    "or a local takeaway sales assistant, and build end-to-end prototypes. The LLM "
    "acts as accelerator and questioner for coding, security review, and risk analysis."
)
draw_wrapped(draw, (rx + 110, 1345), case_b, f_small, COLORS["navy"], 575, line_gap=6, max_lines=4)
roles = [("Requirements", "Trade-offs"), ("Development", "Full stack"), ("Reflection", "Risk analysis")]
for idx, (a, b) in enumerate(roles):
    x = rx + 44 + idx * 230
    rounded(draw, (x, 1450, x + 185, 1518), 8, "#eef5f8", COLORS["blue"], 3)
    centered_text(draw, (x, 1450, x + 185, 1518), a + "\n" + b, f_small, COLORS["navy"])
    if idx < 2:
        arrow(draw, (x + 190, 1484), (x + 222, 1484), COLORS["blue"], 3)

rounded(draw, (rx, 1572, 1685, 1672), 10, "#fff8e5", COLORS["gold"], 3)
evidence = (
    "Student evidence: in a campus news auto-classifier project, students found that "
    "prompting can inject human knowledge into fine-grained categories, while also "
    "recognizing API cost and speed constraints."
)
draw_wrapped(draw, (rx + 26, 1595), evidence, f_small, COLORS["navy"], 690, line_gap=6, max_lines=3)

# Bottom cards
draw.text((285, 1760), "Contributions and Teaching Effects", font=f_section, fill=COLORS["navy"])
draw.line((60, 1795, 250, 1795), fill=COLORS["gold"], width=4)
draw.line((1545, 1795, 1740, 1795), fill=COLORS["gold"], width=4)

cards = [
    ("1", "Cognitive Structure", "A two-layer knowledge graph connects classic algorithms with AI frontier applications, moving learners from isolated points to relational understanding."),
    ("2", "Progressive Practice", "Tasks move from 6-week verification to 8-week exploration and 4-week innovation, upgrading labs into open-ended project inquiry."),
    ("3", "Collaborative Paradigm", "LLMs become inquiry tools, coding assistants, and thinking partners; dialogue logs and reflections make higher-order thinking visible."),
    ("4", "Evidence of Effect", "Satisfaction: 94.2% vs 76.7% (p<0.01); project innovation: 85.3 vs 72.1; CCTDI gain: +12.4 vs +3.2."),
]
card_w, gap = 410, 25
x = 60
for n, head, body in cards:
    rounded(draw, (x, 1835, x + card_w, 2160), 14, COLORS["dark_card"], "#0d416c", 3)
    draw.ellipse((x + 28, 1862, x + 86, 1920), outline=COLORS["gold"], width=4)
    centered_text(draw, (x + 28, 1862, x + 86, 1920), n, f_h2, COLORS["gold"])
    draw_wrapped(draw, (x + 105, 1868), head, f_h3, COLORS["gold"], card_w - 128, line_gap=4, max_lines=2)
    draw_wrapped(draw, (x + 38, 1950), body, f_body, COLORS["white"], card_w - 76, line_gap=10, max_lines=6)
    x += card_w + gap

# Footer
draw.line((60, 2200, 1740, 2200), fill=COLORS["navy"], width=3)
conclusion = (
    "Conclusion: the triadic model reconstructs the knowledge system, reshapes practice, "
    "and redefines human-AI collaboration to address theory-practice gaps, frontier lag, "
    "and insufficient thinking training in machine learning courses."
)
draw_wrapped(draw, (75, 2230), conclusion, f_h3, COLORS["navy"], 900, line_gap=8, max_lines=3)
chips = ["Knowledge Graph", "LLMs", "Inquiry-based Learning", "Teaching Reform", "Machine Learning"]
chip_x = 1040
chip_y = 2226
for chip in chips:
    cw = txt_size(draw, chip, f_small)[0] + 32
    if chip_x + cw > 1740:
        chip_x = 1040
        chip_y += 54
    rounded(draw, (chip_x, chip_y, chip_x + cw, chip_y + 44), 22, "#ffffff", COLORS["navy"], 2)
    centered_text(draw, (chip_x, chip_y, chip_x + cw, chip_y + 44), chip, f_small, COLORS["navy"])
    chip_x += cw + 14
draw.text((75, 2325), "ORCID: Hu Bo 0000-0001-8182-8990  |  Zhuang Jinghui 0009-0007-4611-5873  |  Liu Yu 0000-0003-2533-9564", font=f_small, fill=COLORS["muted"])
draw.text((1245, 2325), "Source: PDF V1.2", font=f_small, fill=COLORS["muted"])

img.save(PNG_PATH, quality=95)
img.save(PDF_PATH, "PDF", resolution=160.0)

html_body = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Machine Learning Teaching Reform Poster</title>
  <style>
    :root {{
      --paper: {COLORS['paper']};
      --navy: {COLORS['navy']};
      --red: {COLORS['red']};
      --gold: {COLORS['gold']};
      --muted: {COLORS['muted']};
    }}
    body {{ margin: 0; background: #e8e4dc; color: var(--navy); font-family: Arial, sans-serif; }}
    .poster {{ width: 900px; min-height: 1200px; margin: 24px auto; background: var(--paper); padding: 28px 30px; box-sizing: border-box; box-shadow: 0 12px 40px #0002; }}
    header {{ display: grid; grid-template-columns: 100px 1fr 250px; gap: 18px; align-items: start; border-bottom: 3px solid var(--navy); padding-bottom: 18px; }}
    .mark {{ width: 80px; height: 80px; border: 3px solid var(--red); border-radius: 50%; display: grid; place-items: center; color: var(--red); font-weight: 800; }}
    h1 {{ margin: 0; font-family: Georgia, 'Times New Roman', serif; font-size: 35px; line-height: 1.08; letter-spacing: 0; }}
    .subtitle {{ margin-top: 8px; font-size: 16px; line-height: 1.35; font-style: italic; }}
    .authors {{ margin-top: 10px; font-size: 17px; font-weight: 700; }}
    .aff {{ margin-top: 5px; font-size: 12px; }}
    .meta {{ font-size: 12px; line-height: 1.6; }}
    .thesis-row {{ display: grid; grid-template-columns: 0.85fr 1.15fr; gap: 28px; padding: 24px 4px; }}
    .thesis {{ font-family: Georgia, 'Times New Roman', serif; font-size: 20px; line-height: 1.55; font-weight: 700; }}
    .diagram {{ border: 2px solid var(--navy); padding: 18px; min-height: 130px; display: grid; grid-template-columns: 1fr auto 1.5fr; gap: 16px; align-items: center; background: #fffdf8; }}
    .node, .case, .layer {{ border: 1.5px solid var(--navy); border-radius: 6px; background: white; padding: 10px; }}
    .tri {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }}
    .panel {{ border: 2px solid var(--red); border-radius: 8px; padding: 18px; }}
    .panel h2, .cards h2 {{ margin: 0 0 12px; color: var(--red); font-family: Georgia, 'Times New Roman', serif; font-size: 24px; }}
    .mechanism {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }}
    .layer {{ margin-bottom: 10px; background: #eef5f8; font-size: 13px; line-height: 1.45; }}
    .case {{ margin-bottom: 12px; font-size: 13px; line-height: 1.55; }}
    .case b {{ color: var(--red); }}
    .cards {{ padding-top: 22px; }}
    .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
    .card {{ background: #0b2a4a; color: white; border-radius: 8px; padding: 16px 15px; min-height: 135px; font-size: 13px; line-height: 1.5; }}
    .card h3 {{ margin: 0 0 10px; color: var(--gold); font-size: 17px; }}
    footer {{ border-top: 2px solid var(--navy); margin-top: 22px; padding-top: 14px; font-size: 13px; line-height: 1.5; }}
    .chips {{ margin-top: 10px; display: flex; flex-wrap: wrap; gap: 8px; }}
    .chip {{ border: 1.5px solid var(--navy); background: white; border-radius: 999px; padding: 5px 11px; font-size: 12px; }}
  </style>
</head>
<body>
  <main class="poster">
    <header>
      <div class="mark">KG<br>LLM</div>
      <div>
        <h1>Inquiry-Based Project Teaching Reform<br>in Machine Learning Courses</h1>
        <div class="subtitle">{esc(subtitle)}</div>
        <div class="authors">Hu Bo / Zhuang Jinghui / Liu Yu</div>
        <div class="aff">{esc(aff)}</div>
      </div>
      <div class="meta">
        <b>Academic Poster</b><br>
        PDF draft V1.2 | 13 pages<br>
        Teaching practice: 2024-2025<br>
        n = 45 experimental / 43 control<br>
        Contact: liuyu68@mail.sysu.edu.cn<br>
        <span style="color:var(--red)">Venue / DOI: not in PDF</span>
      </div>
    </header>
    <section class="thesis-row">
      <div class="thesis">{esc(thesis)}</div>
      <div class="diagram">
        <div><div class="node">Traditional Teaching<br>Linear chapters + verification labs</div></div>
        <div style="color:var(--red);font-weight:800">-></div>
        <div class="tri">
          <div class="node">KG<br><small>Cognitive navigation</small></div>
          <div class="node">Platform<br><small>Progressive practice</small></div>
          <div class="node">LLM<br><small>Collaborative inquiry</small></div>
        </div>
      </div>
    </section>
    <section class="panel">
      <h2>Teaching Reform Mechanism</h2>
      <div class="mechanism">
        <div>
          {''.join(f'<div class="layer"><b>{esc(h)}</b><br>{esc(b)}</div>' for h, b in layers)}
        </div>
        <div>
          <div class="case"><b>Comprehensive Exploration: Prompt-Based Model Lab</b><br>{esc(case_a)}</div>
          <div class="case"><b>Innovation Challenge: Lightweight AI Prototype</b><br>{esc(case_b)}</div>
          <div class="case" style="border-color:var(--gold);background:#fff8e5">{esc(evidence)}</div>
        </div>
      </div>
    </section>
    <section class="cards">
      <h2 style="color:var(--navy)">Contributions and Teaching Effects</h2>
      <div class="grid">
        {''.join(f'<div class="card"><h3>{esc(n)}. {esc(h)}</h3>{esc(b)}</div>' for n, h, b in cards)}
      </div>
    </section>
    <footer>
      <b>Conclusion:</b> {esc(conclusion)}
      <div class="chips">{''.join(f'<span class="chip">{esc(c)}</span>' for c in chips)}</div>
      <div style="margin-top:10px;color:var(--muted)">ORCID: Hu Bo 0000-0001-8182-8990 | Zhuang Jinghui 0009-0007-4611-5873 | Liu Yu 0000-0003-2533-9564 | Source: PDF V1.2</div>
    </footer>
  </main>
</body>
</html>
"""

HTML_PATH.write_text(html_body, encoding="utf-8")

print(PNG_PATH.resolve())
print(PDF_PATH.resolve())
print(HTML_PATH.resolve())
