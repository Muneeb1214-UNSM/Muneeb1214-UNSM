"""
Generates every custom SVG used in the profile README (assets/*.svg).

Edit the DATA section below (journey status, project cards), then run:

    python scripts/build_assets.py

No dependencies — standard library only. All animations are SMIL/CSS inside
the SVG, which GitHub renders when the SVG is embedded with <img>.
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

# ---------------------------------------------------------------- palette ---
BG = "#070B17"
CARD = "#0D1424"
LINE = "#1E293B"
TEXT = "#E6EDF3"
MUTED = "#8B98A9"
CYAN = "#22D3EE"
BLUE = "#3B82F6"
PURPLE = "#A855F7"
SANS = "'Segoe UI','Inter','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"

REDUCED_MOTION = """
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
"""

# ------------------------------------------------------------------- DATA ---
NAME = "Muneeb Haider"
HEADLINE = "Building Intelligent Solutions with AI & Technology."
ROLES = ["Software Engineering Student", "AI & ML Enthusiast", "AI & Technology Builder"]

# status: "practicing" (evidence in public repos), "progress" (learning now), "next"
JOURNEY = [
    ("Software Engineering Fundamentals", "BS Software Engineering — degree in progress", "progress"),
    ("Python & Programming", "Variables → OOP practice + 5 mini projects", "practicing"),
    ("Mathematics for Machine Learning", "Linear algebra · probability · calculus", "next"),
    ("Artificial Intelligence Fundamentals", "Current learning focus", "progress"),
    ("Machine Learning", "17 notebooks: EDA, SVM, trees, clustering, CV", "practicing"),
    ("Deep Learning", "Neural networks · CNNs · transformers", "next"),
    ("AI Agents & Automation", "Nexus AI — LangChain + Groq agent", "progress"),
    ("Building Real-World AI Products", "First apps shipped on Streamlit Cloud", "progress"),
]
STATUS_STYLE = {
    "practicing": ("PRACTICING", CYAN),
    "progress": ("IN PROGRESS", PURPLE),
    "next": ("UP NEXT", "#64748B"),
}

PROJECTS = [
    {
        "file": "card-nexus-ai.svg", "badge": "NX", "kicker": "AI AGENT  ·  LIVE APP",
        "title": "Nexus AI",
        "desc": "An AI learning agent: turns any topic into a 3-level course, quizzes you, "
                "grades your answers and builds a 7-day study plan.",
        "tech": ["Python", "Streamlit", "LangChain", "Groq · Llama 3.3"],
    },
    {
        "file": "card-pakacademia-ai.svg", "badge": "PA", "kicker": "GENERATIVE AI  ·  LIVE APP",
        "title": "PakAcademia AI",
        "desc": "Academic notes generator for students — English, Roman Urdu or Urdu, "
                "streamed live, with exam questions and PDF export.",
        "tech": ["Python", "Streamlit", "Gemini API", "FPDF"],
    },
    {
        "file": "card-machine-learning.svg", "badge": "ML", "kicker": "MACHINE LEARNING  ·  NOTEBOOKS",
        "title": "Machine Learning Lab",
        "desc": "Hands-on notebooks: EDA, feature scaling, SVM, decision trees, "
                "K-means & hierarchical clustering, cross-validation.",
        "tech": ["scikit-learn", "Pandas", "Seaborn", "Plotly"],
    },
    {
        "file": "card-python-projects.svg", "badge": "PY", "kicker": "PYTHON  ·  MINI PROJECTS",
        "title": "Python Projects",
        "desc": "Five practical builds: Tkinter tic-tac-toe, contact book, file manager, "
                "rock-paper-scissors and a hostel bill splitter.",
        "tech": ["Python", "Tkinter", "OOP", "CLI"],
    },
]

QUOTE = ("I believe technology should not just demonstrate what is possible;",
         "it should solve problems that actually matter.")


# ---------------------------------------------------------------- helpers ---
def text_w(s, size, mono=False):
    """Rough rendered width, good enough for layout."""
    return len(s) * size * (0.6 if mono else 0.55)


def wrap(s, max_chars):
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > max_chars and cur:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + [cur] if cur else lines


def brand_gradient(gid, animate=True):
    anim = (f'<animateTransform attributeName="gradientTransform" type="translate" '
            f'values="-1 0;1 0;-1 0" dur="8s" repeatCount="indefinite"/>') if animate else ""
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0" spreadMethod="reflect">'
            f'<stop offset="0" stop-color="{CYAN}"/><stop offset="0.5" stop-color="{BLUE}"/>'
            f'<stop offset="1" stop-color="{PURPLE}"/>{anim}</linearGradient>')


def save(name, body):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(body.strip() + "\n", encoding="utf-8")
    print("wrote", OUT / name)


# ------------------------------------------------------------------- hero ---
def hero():
    W, H = 1200, 400
    # neural net on the right
    layers = [(870, [130, 200, 270]), (980, [100, 165, 235, 300]), (1090, [160, 240])]
    edges, nodes = [], []
    k = 0
    for (x1, ys1), (x2, ys2) in zip(layers, layers[1:]):
        for y1 in ys1:
            for y2 in ys2:
                k += 1
                edges.append(
                    f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="url(#g)" stroke-width="1.4" '
                    f'stroke-opacity=".55" stroke-dasharray="6 10">'
                    f'<animate attributeName="stroke-dashoffset" from="64" to="0" dur="{2 + (k % 5) * .4:.1f}s" '
                    f'repeatCount="indefinite"/></line>')
    i = 0
    for x, ys in layers:
        for y in ys:
            i += 1
            d = f"{1.6 + (i % 4) * .5:.1f}s"
            nodes.append(
                f'<circle cx="{x}" cy="{y}" r="16" fill="{PURPLE}" opacity=".15">'
                f'<animate attributeName="r" values="12;20;12" dur="{d}" repeatCount="indefinite"/></circle>'
                f'<circle cx="{x}" cy="{y}" r="8" fill="{BG}" stroke="url(#g)" stroke-width="3"/>')

    chips, cx = [], 70
    for r in ROLES:
        w = text_w(r, 15) + 34
        chips.append(f'<rect x="{cx}" y="300" width="{w:.0f}" height="36" rx="18" fill="{CARD}" stroke="{LINE}"/>'
                     f'<text x="{cx + w / 2:.0f}" y="323" text-anchor="middle" class="chip">{escape(r)}</text>')
        cx += w + 12

    hw = text_w(HEADLINE, 22, mono=True)
    save("hero.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME} — {escape(HEADLINE)}">
<title>{NAME} — {escape(HEADLINE)}</title>
<defs>
  {brand_gradient("g")}
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#070B17"/><stop offset="1" stop-color="#0E1530"/></linearGradient>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{LINE}" stroke-width="1"/></pattern>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
  <clipPath id="type"><rect x="70" y="212" width="0" height="40"><animate attributeName="width" from="0" to="{hw + 6:.0f}" begin="0.8s" dur="2.6s" fill="freeze"/></rect></clipPath>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="24"/></clipPath>
</defs>
<style>
  .hello {{ font: 500 20px {MONO}; fill: {CYAN}; }}
  .name  {{ font: 800 68px {SANS}; letter-spacing: -1.5px; }}
  .head  {{ font: 600 22px {MONO}; fill: {TEXT}; }}
  .chip  {{ font: 600 15px {SANS}; fill: #C9D5E3; }}
  .fade  {{ opacity: 0; animation: in 1s ease-out forwards; }}
  @keyframes in {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
  {REDUCED_MOTION}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)" opacity=".35"/>
  <circle cx="1000" cy="120" r="170" fill="{PURPLE}" opacity=".22" filter="url(#blur)">
    <animate attributeName="opacity" values=".14;.3;.14" dur="7s" repeatCount="indefinite"/></circle>
  <circle cx="180" cy="380" r="160" fill="{CYAN}" opacity=".14" filter="url(#blur)">
    <animate attributeName="opacity" values=".2;.08;.2" dur="9s" repeatCount="indefinite"/></circle>
  {''.join(edges)}
  {''.join(nodes)}
</g>
<text x="70" y="105" class="hello fade">&gt; hello world, I'm</text>
<text x="66" y="182" class="name fade" style="animation-delay:.2s" fill="url(#g)">{NAME}</text>
<g clip-path="url(#type)"><text x="70" y="240" class="head">{escape(HEADLINE)}</text></g>
<rect x="70" y="219" width="11" height="26" fill="{CYAN}">
  <animate attributeName="x" from="72" to="{72 + hw + 4:.0f}" begin="0.8s" dur="2.6s" fill="freeze"/>
  <animate attributeName="opacity" values="1;1;0;0" dur="1s" repeatCount="indefinite"/></rect>
<g class="fade" style="animation-delay:1.2s">{''.join(chips)}</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="24" fill="none" stroke="url(#g)" stroke-opacity=".5"/>
</svg>""")


# ---------------------------------------------------------------- divider ---
def divider():
    save("divider.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24" role="img" aria-label="section divider">
<defs>
  <linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".5" stop-color="{BLUE}" stop-opacity=".6"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></linearGradient>
  <radialGradient id="p"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
</defs>
<rect x="0" y="11" width="1200" height="2" fill="url(#l)"/>
<ellipse cx="0" cy="12" rx="70" ry="5" fill="url(#p)">
  <animate attributeName="cx" values="100;1100;100" dur="6s" repeatCount="indefinite"/></ellipse>
<circle cx="600" cy="12" r="4" fill="{PURPLE}"><animate attributeName="r" values="3;5;3" dur="2s" repeatCount="indefinite"/></circle>
</svg>""")


# ---------------------------------------------------------------- journey ---
def journey():
    W, top, step = 1000, 120, 112
    H = top + step * len(JOURNEY) + 10
    rows = []
    for i, (title, detail, status) in enumerate(JOURNEY):
        y = top + i * step
        label, col = STATUS_STYLE[status]
        pulse = (f'<circle cx="110" cy="{y + 44}" r="16" fill="none" stroke="{col}" stroke-width="2">'
                 f'<animate attributeName="r" values="14;26" dur="1.8s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values=".9;0" dur="1.8s" repeatCount="indefinite"/></circle>'
                 ) if status == "progress" else ""
        fill = col if status == "practicing" else BG
        pw = text_w(label, 13, mono=True) + 28
        rows.append(f"""
<g class="row" style="animation-delay:{.15 * i:.2f}s">
  {pulse}<circle cx="110" cy="{y + 44}" r="13" fill="{fill}" stroke="{col}" stroke-width="3"/>
  <rect x="160" y="{y}" width="800" height="88" rx="16" fill="{CARD}" stroke="{col if status != 'next' else LINE}" stroke-opacity="{'.55' if status != 'next' else '1'}"/>
  <text x="190" y="{y + 40}" class="num">{i + 1:02d}</text>
  <text x="240" y="{y + 40}" class="t">{escape(title)}</text>
  <text x="240" y="{y + 68}" class="d">{escape(detail)}</text>
  <rect x="{935 - pw:.0f}" y="{y + 20}" width="{pw:.0f}" height="28" rx="14" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".6"/>
  <text x="{935 - pw / 2:.0f}" y="{y + 39}" text-anchor="middle" class="pill" fill="{col}">{label}</text>
</g>""")

    legend, lx = [], 160
    for key in ("practicing", "progress", "next"):
        label, col = STATUS_STYLE[key]
        f = col if key == "practicing" else BG
        legend.append(f'<circle cx="{lx}" cy="70" r="8" fill="{f}" stroke="{col}" stroke-width="2.5"/>'
                      f'<text x="{lx + 18}" y="75" class="leg">{label.title()}</text>')
        lx += 190

    save("journey.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="My AI Builder Journey roadmap">
<title>My AI Builder Journey — 8-stage roadmap</title>
<defs>
  {brand_gradient("g", animate=False)}
  <linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>
</defs>
<style>
  .h   {{ font: 800 30px {SANS}; }}
  .leg {{ font: 500 15px {SANS}; fill: {MUTED}; }}
  .num {{ font: 700 20px {MONO}; fill: #475569; }}
  .t   {{ font: 700 24px {SANS}; fill: {TEXT}; }}
  .d   {{ font: 400 17px {SANS}; fill: {MUTED}; }}
  .pill{{ font: 700 13px {MONO}; letter-spacing: 1px; }}
  {REDUCED_MOTION}
</style>
<rect width="{W}" height="{H}" rx="24" fill="{BG}"/>
<text x="160" y="44" class="h" fill="url(#g)">MY AI BUILDER JOURNEY</text>
{''.join(legend)}
<line x1="110" y1="{top + 44}" x2="110" y2="{top + step * (len(JOURNEY) - 1) + 44}" stroke="url(#v)" stroke-width="3" stroke-opacity=".5"/>
<circle r="6" fill="{CYAN}"><animateMotion dur="6s" repeatCount="indefinite" path="M110 {top + 44} V{top + step * (len(JOURNEY) - 1) + 44}"/>
  <animate attributeName="opacity" values="0;1;1;0" dur="6s" repeatCount="indefinite"/></circle>
{''.join(rows)}
</svg>""")


# ---------------------------------------------------------- project cards ---
def card(p):
    W, H = 600, 330
    desc = wrap(p["desc"], 54)
    desc_svg = "".join(f'<text x="36" y="{150 + j * 28}" class="d">{escape(l)}</text>' for j, l in enumerate(desc))
    chips, cx = [], 36
    for t in p["tech"]:
        w = text_w(t, 14, mono=True) + 26
        chips.append(f'<rect x="{cx}" y="252" width="{w:.0f}" height="32" rx="10" fill="#111A2E" stroke="{LINE}"/>'
                     f'<text x="{cx + w / 2:.0f}" y="273" text-anchor="middle" class="c">{escape(t)}</text>')
        cx += w + 10
    save(p["file"], f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(p['title'])} project card">
<title>{escape(p['title'])} — {escape(p['desc'])}</title>
<defs>
  {brand_gradient("g")}
  <linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>
</defs>
<style>
  .k {{ font: 700 13px {MONO}; letter-spacing: 1.5px; fill: {CYAN}; }}
  .t {{ font: 800 32px {SANS}; fill: {TEXT}; }}
  .d {{ font: 400 18px {SANS}; fill: {MUTED}; }}
  .c {{ font: 600 14px {MONO}; fill: #C9D5E3; }}
  .b {{ font: 800 20px {MONO}; fill: {BG}; }}
  .o {{ font: 600 14px {SANS}; fill: {MUTED}; }}
  {REDUCED_MOTION}
</style>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="{CARD}"/>
  <rect width="{W}" height="5" fill="url(#g)"/>
  <rect x="-300" y="0" width="240" height="{H}" fill="url(#sh)" transform="skewX(-20)">
    <animate attributeName="x" values="-300;900" dur="5s" begin="1s" repeatCount="indefinite"/></rect>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="22" fill="none" stroke="url(#g)" stroke-opacity=".55" stroke-width="1.5"/>
<rect x="508" y="30" width="56" height="56" rx="14" fill="url(#g)"/>
<text x="536" y="65" text-anchor="middle" class="b">{p['badge']}</text>
<text x="36" y="56" class="k">{escape(p['kicker'])}</text>
<text x="36" y="104" class="t">{escape(p['title'])}</text>
{desc_svg}
{''.join(chips)}
<text x="{W - 36}" y="312" text-anchor="end" class="o">open repository →</text>
</svg>""")


# ------------------------------------------------------------- philosophy ---
def philosophy():
    W, H = 1000, 300
    save("beyond-the-code.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(' '.join(QUOTE))}">
<title>{escape(' '.join(QUOTE))}</title>
<defs>{brand_gradient("g")}
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="50"/></filter>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="24"/></clipPath></defs>
<style>
  .q {{ font: 800 120px Georgia,serif; }}
  .l {{ font: 600 27px {SANS}; fill: {TEXT}; }}
  .a {{ font: 500 17px {MONO}; fill: {CYAN}; }}
  .k {{ font: 700 14px {MONO}; letter-spacing: 3px; fill: {MUTED}; }}
  {REDUCED_MOTION}
</style>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <circle cx="860" cy="60" r="140" fill="{PURPLE}" opacity=".18" filter="url(#blur)"/>
  <circle cx="120" cy="280" r="140" fill="{CYAN}" opacity=".12" filter="url(#blur)"/>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="24" fill="none" stroke="url(#g)" stroke-opacity=".45"/>
<text x="60" y="66" class="k">BEYOND THE CODE</text>
<text x="52" y="170" class="q" fill="url(#g)" opacity=".35">“</text>
<text x="120" y="135" class="l w">{escape(QUOTE[0])}</text>
<text x="120" y="177" class="l w" style="animation-delay:.6s">{escape(QUOTE[1])}</text>
<rect x="120" y="210" width="0" height="3" rx="1.5" fill="url(#g)">
  <animate attributeName="width" from="0" to="160" begin="1.2s" dur="1s" fill="freeze"/></rect>
<text x="120" y="250" class="a w" style="animation-delay:1.4s">— {NAME}</text>
</svg>""")


# ----------------------------------------------------------------- footer ---
def footer():
    W, H = 1200, 160
    a = "M0 70 C200 30 400 110 600 70 S1000 30 1200 70 V160 H0Z"
    b = "M0 80 C200 120 400 40 600 80 S1000 120 1200 80 V160 H0Z"
    save("footer.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thanks for visiting">
<defs>{brand_gradient("g")}</defs>
<style>.f {{ font: 600 18px {MONO}; fill: {TEXT}; }} {REDUCED_MOTION}</style>
<path d="{a}" fill="url(#g)" opacity=".25"><animate attributeName="d" values="{a};{b};{a}" dur="8s" repeatCount="indefinite"/></path>
<path d="{b}" fill="url(#g)" opacity=".45"><animate attributeName="d" values="{b};{a};{b}" dur="10s" repeatCount="indefinite"/></path>
<text x="600" y="132" text-anchor="middle" class="f">thanks for visiting  ·  keep learning, keep building</text>
</svg>""")


if __name__ == "__main__":
    hero()
    divider()
    journey()
    for p in PROJECTS:
        card(p)
    philosophy()
    footer()
