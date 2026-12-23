"""Layered copper-ink profile that stays readable on GitHub light and dark."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
ASSET_VERSION = "copper2"

FONT = "Segoe UI, Arial, Helvetica, sans-serif"

LIGHT = {
    "suffix": "",
    "surface": "#FFFFFF",
    "ink": "#1C1917",
    "muted": "#6F675F",
    "line": "#E4D9CE",
    "accent": "#C46B2C",
    "accent_deep": "#8A4516",
    "accent_soft": "#F8EDE3",
    "teal": "#2F6F73",
    "pattern": "#E4D3C4",
    "shadow": "#1C1917",
    "shadow_near": "0.08",
    "shadow_far": "0.07",
}
DARK = {
    "suffix": "-dark",
    "surface": "#161B22",
    "ink": "#F3EEE8",
    "muted": "#B0A79E",
    "line": "#3A332E",
    "accent": "#E0A36A",
    "accent_deep": "#F0C9A0",
    "accent_soft": "#2A211C",
    "teal": "#7EBEB8",
    "pattern": "#3A332E",
    "shadow": "#000000",
    "shadow_near": "0.38",
    "shadow_far": "0.30",
}

SURFACE = LIGHT["surface"]
INK = LIGHT["ink"]
MUTED = LIGHT["muted"]
LINE = LIGHT["line"]
ACCENT = LIGHT["accent"]
ACCENT_DEEP = LIGHT["accent_deep"]
ACCENT_SOFT = LIGHT["accent_soft"]
TEAL = LIGHT["teal"]
PATTERN = LIGHT["pattern"]
THEME_DEFS = ""


def apply(theme: dict) -> None:
    global SURFACE, INK, MUTED, LINE, ACCENT, ACCENT_DEEP, ACCENT_SOFT, TEAL, PATTERN, THEME_DEFS
    SURFACE = theme["surface"]
    INK = theme["ink"]
    MUTED = theme["muted"]
    LINE = theme["line"]
    ACCENT = theme["accent"]
    ACCENT_DEEP = theme["accent_deep"]
    ACCENT_SOFT = theme["accent_soft"]
    TEAL = theme["teal"]
    PATTERN = theme["pattern"]
    THEME_DEFS = f'''
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#E0A36A"/>
      <stop offset="1" stop-color="#8A4516"/>
    </linearGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{ACCENT}" stop-opacity="1"/>
      <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="1.4" cy="1.4" r="1.05" fill="{PATTERN}"/>
    </pattern>
    <pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
      <line x1="0" y1="0" x2="0" y2="8" stroke="{ACCENT}" stroke-opacity="0.18" stroke-width="1.2"/>
    </pattern>
    <filter id="soft" x="-8%" y="-14%" width="116%" height="136%" color-interpolation-filters="sRGB">
      <feDropShadow dx="0" dy="1" stdDeviation="1.2" flood-color="{theme["shadow"]}" flood-opacity="{theme["shadow_near"]}"/>
      <feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="{theme["shadow"]}" flood-opacity="{theme["shadow_far"]}"/>
    </filter>
'''


def svg_wrap(width: int, height: int, body: str, title: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{title}">
  <title>{title}</title>
  <defs>
    {THEME_DEFS}
  </defs>
  {body}
</svg>
'''


def field(width: int, height: int) -> str:
    return f'<rect x="0" y="0" width="{width}" height="{height}" fill="url(#dots)" opacity="0.55"/>'


def corners(width: int, height: int, inset: int = 18) -> str:
    x2 = width - inset
    y2 = height - inset
    arm = 16
    return f'''
  <path d="M{inset} {inset + arm} V{inset} H{inset + arm}" fill="none" stroke="{ACCENT}" stroke-width="1.6" stroke-linecap="round"/>
  <path d="M{x2 - arm} {inset} H{x2} V{inset + arm}" fill="none" stroke="{ACCENT}" stroke-width="1.6" stroke-linecap="round"/>
  <path d="M{inset} {y2 - arm} V{y2} H{inset + arm}" fill="none" stroke="{ACCENT}" stroke-width="1.6" stroke-linecap="round"/>
  <path d="M{x2 - arm} {y2} H{x2} V{y2 - arm}" fill="none" stroke="{ACCENT}" stroke-width="1.6" stroke-linecap="round"/>
'''


def kicker(x: int, y: int, text: str) -> str:
    return (
        f'<text x="{x}" y="{y}" fill="{ACCENT}" font-family="{FONT}" '
        f'font-size="12" font-weight="700" letter-spacing="1.8">{text}</text>'
    )


def title(x: int, y: int, text: str, size: int = 28) -> str:
    return (
        f'<text x="{x}" y="{y}" fill="{INK}" font-family="{FONT}" '
        f'font-size="{size}" font-weight="700">{text}</text>'
    )


def copy(x: int, y: int, text: str, size: int = 15, fill: str = MUTED, weight: str = "400") -> str:
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-family="{FONT}" '
        f'font-size="{size}" font-weight="{weight}">{text}</text>'
    )


def heading_block(kicker_text: str, heading: str, size: int = 28) -> str:
    return f'''
  <rect x="40" y="30" width="18" height="18" rx="4" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="1"/>
  <rect x="45" y="35" width="8" height="8" rx="1.5" fill="{ACCENT}"/>
  {kicker(68, 44, kicker_text)}
  {title(40, 82, heading, size)}
  <line x1="40" y1="98" x2="700" y2="98" stroke="{LINE}" stroke-width="1"/>
  <line x1="712" y1="98" x2="860" y2="98" stroke="{ACCENT}" stroke-width="1.6"/>
  <circle cx="706" cy="98" r="3.2" fill="{ACCENT}"/>
'''


def icon_badge(x: int, y: int, kind: str) -> str:
    paths = {
        "years": '<circle cx="11" cy="11" r="6.2" fill="none" stroke="current" stroke-width="1.4"/><path d="M11 7.4 V11 L13.6 12.6" fill="none" stroke="current" stroke-width="1.4" stroke-linecap="round"/>',
        "projects": '<rect x="5" y="6" width="12" height="10" rx="1.6" fill="none" stroke="current" stroke-width="1.4"/><path d="M8 6 V4.8 H14 V6" fill="none" stroke="current" stroke-width="1.4"/>',
        "domains": '<circle cx="11" cy="11" r="2.2" fill="current"/><circle cx="11" cy="11" r="6.2" fill="none" stroke="current" stroke-width="1.3"/>',
        "stacks": '<path d="M5.5 8.5 L11 5.5 L16.5 8.5 L11 11.5 Z" fill="none" stroke="current" stroke-width="1.3"/><path d="M5.5 12 L11 15 L16.5 12" fill="none" stroke="current" stroke-width="1.3"/>',
        "role": '<circle cx="11" cy="8.2" r="2.4" fill="none" stroke="current" stroke-width="1.3"/><path d="M6.2 16.2 C6.8 13.4 15.2 13.4 15.8 16.2" fill="none" stroke="current" stroke-width="1.3"/>',
        "health": '<path d="M11 16.2 C7 13.2 5.4 10.6 5.4 8.4 C5.4 6.6 6.8 5.4 8.5 5.4 C9.6 5.4 10.5 6 11 6.8 C11.5 6 12.4 5.4 13.5 5.4 C15.2 5.4 16.6 6.6 16.6 8.4 C16.6 10.6 15 13.2 11 16.2 Z" fill="none" stroke="current" stroke-width="1.3"/>',
        "studio": '<rect x="5.2" y="8" width="11.6" height="8.2" rx="1.4" fill="none" stroke="current" stroke-width="1.3"/><path d="M8 8 V6.2 H14 V8" fill="none" stroke="current" stroke-width="1.3"/>',
        "study": '<path d="M4.8 9.2 L11 6.2 L17.2 9.2 L11 12.2 Z" fill="none" stroke="current" stroke-width="1.3"/><path d="M7.2 10.6 V14.2 C8.4 15.2 13.6 15.2 14.8 14.2 V10.6" fill="none" stroke="current" stroke-width="1.3"/>',
    }
    glyph = paths.get(kind, paths["domains"]).replace("current", ACCENT)
    return f'''
  <circle cx="{x + 11}" cy="{y + 11}" r="13" fill="{ACCENT_SOFT}"/>
  <g transform="translate({x} {y})">{glyph}</g>
'''


def card(x: int, y: int, w: int, h: int, accent: str = ACCENT) -> str:
    return f'''
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{SURFACE}" stroke="{LINE}" stroke-width="1" filter="url(#soft)"/>
  <rect x="{x + w - 28}" y="{y + 10}" width="16" height="{h - 20}" fill="url(#hatch)" opacity="0.9"/>
  <rect x="{x}" y="{y + 14}" width="4" height="{h - 28}" rx="2" fill="{accent}"/>
  <circle cx="{x + 18}" cy="{y + 16}" r="2.2" fill="{accent}"/>
'''


def pill(x: float, y: float, text: str, width: float) -> str:
    return f'''
  <rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="30" rx="8" fill="{SURFACE}" stroke="{LINE}" stroke-width="1"/>
  <circle cx="{x + 12:.1f}" cy="{y + 15:.1f}" r="2.4" fill="{ACCENT}"/>
  <text x="{x + width / 2 + 4:.1f}" y="{y + 20:.1f}" text-anchor="middle" fill="{ACCENT_DEEP}" font-family="{FONT}" font-size="12" font-weight="700">{text}</text>
'''


def header() -> str:
    body = field(900, 372) + corners(900, 372) + f'''
  <rect x="36" y="36" width="6" height="300" rx="3" fill="{ACCENT}"/>
  <rect x="58" y="40" width="126" height="30" rx="8" fill="{SURFACE}" stroke="{LINE}" stroke-width="1" filter="url(#soft)"/>
  <circle cx="74" cy="55" r="3.2" fill="{ACCENT}"/>
  <text x="126" y="60" text-anchor="middle" fill="{ACCENT_DEEP}" font-family="{FONT}" font-size="12" font-weight="700">AI Engineer</text>

  <text x="58" y="128" fill="{INK}" font-family="{FONT}" font-size="50" font-weight="700">Muhammad</text>
  <text x="58" y="184" fill="{ACCENT}" font-family="{FONT}" font-size="50" font-weight="700">Junaid</text>
  {copy(58, 222, "I build systems that listen, see, and act.", 18, INK, "600")}
  <line x1="58" y1="240" x2="150" y2="240" stroke="{ACCENT}" stroke-width="2" stroke-linecap="round"/>
  <circle cx="162" cy="240" r="3" fill="{TEAL}"/>
  <line x1="174" y1="240" x2="248" y2="240" stroke="{LINE}" stroke-width="1.4"/>

  <rect x="58" y="258" width="78" height="26" rx="7" fill="{SURFACE}" stroke="{LINE}" stroke-width="1"/>
  <text x="97" y="276" text-anchor="middle" fill="{MUTED}" font-family="{FONT}" font-size="11" font-weight="700">Karachi</text>
  <rect x="144" y="258" width="118" height="26" rx="7" fill="{SURFACE}" stroke="{LINE}" stroke-width="1"/>
  <text x="203" y="276" text-anchor="middle" fill="{MUTED}" font-family="{FONT}" font-size="11" font-weight="700">Open to AI roles</text>
  <rect x="270" y="258" width="168" height="26" rx="7" fill="{SURFACE}" stroke="{LINE}" stroke-width="1"/>
  <text x="354" y="276" text-anchor="middle" fill="{MUTED}" font-family="{FONT}" font-size="11" font-weight="700">MS AI, NED University</text>
  {copy(58, 316, "Full-stack developer  ·  Fintech, health AI, and agents", 13, MUTED)}

  <rect x="628" y="78" width="196" height="196" rx="18" fill="{SURFACE}" stroke="{LINE}" stroke-width="1" filter="url(#soft)"/>
  <rect x="640" y="90" width="172" height="172" rx="12" fill="url(#hatch)"/>
  <path d="M652 118 H678 M770 118 H796 M652 118 V138 M796 118 V138 M652 236 H678 M770 236 H796 M652 216 V236 M796 216 V236" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>
  <text x="724" y="186" text-anchor="middle" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" font-family="Segoe UI, Arial, Helvetica, sans-serif" font-size="64" font-weight="700" letter-spacing="-1">MJ</text>
  <line x1="688" y1="204" x2="760" y2="204" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/>
  <circle cx="652" cy="292" r="3" fill="{ACCENT}"/>
  <circle cx="664" cy="292" r="3" fill="{TEAL}"/>
  <circle cx="676" cy="292" r="3" fill="{LINE}"/>
'''
    return svg_wrap(900, 372, body, "Muhammad Junaid — AI Engineer")


def about() -> str:
    stats = [
        (40, "4+", "Years experience", "years"),
        (250, "29+", "Projects shipped", "projects"),
        (460, "6", "AI domains", "domains"),
        (670, "12+", "Tech stacks", "stacks"),
    ]
    tiles = []
    for x, num, label, kind in stats:
        tiles.append(f'''
  {card(x, 168, 190, 96, ACCENT)}
  {icon_badge(x + 16, 180, kind)}
  <text x="{x + 52}" y="204" fill="{ACCENT}" font-family="{FONT}" font-size="26" font-weight="700">{num}</text>
  {copy(x + 18, 240, label, 13, MUTED)}
''')
    body = field(900, 292) + heading_block("ABOUT", "Engineering intelligence that ships.") + f'''
  {copy(40, 128, "Production systems for RAG, autonomous agents, voice automation,", 15, INK)}
  {copy(40, 150, "and computer vision. Fintech AI, health AI, and an MS in AI at NED.", 15, INK)}
  {''.join(tiles)}
'''
    return svg_wrap(900, 292, body, "About Muhammad Junaid")


def now() -> str:
    cards = [
        (40, "Role", "AI Engineer", "Encore Pay  ·  Fintech", "role"),
        (250, "Health AI", "Associate AI Dev", "Bizaffix  ·  RAG and agents", "health"),
        (460, "Studio", "Team Lead", "Bluexech AI  ·  Delivery", "studio"),
        (670, "Study", "MS in AI", "NED University", "study"),
    ]
    parts = []
    for x, k, t, s, kind in cards:
        parts.append(f'''
  {card(x, 122, 190, 124, ACCENT)}
  {icon_badge(x + 16, 136, kind)}
  {copy(x + 50, 154, k, 12, ACCENT, "700")}
  {copy(x + 16, 188, t, 16, INK, "700")}
  {copy(x + 16, 212, s, 12, MUTED)}
''')
    body = field(900, 274) + heading_block("CURRENTLY", "What I am building now") + "".join(parts)
    return svg_wrap(900, 274, body, "Currently")


def expertise() -> str:
    pillars = [
        (40, "01", "Artificial Intelligence", "LLMs, RAG, agents, vision, RL"),
        (250, "02", "Backend Engineering", "Python, FastAPI, APIs, vectors"),
        (460, "03", "Frontend and Product", "React, TypeScript, product UI"),
        (670, "04", "AI Infrastructure", "OpenAI, Groq, Ollama, n8n"),
    ]
    items = []
    for x, num, heading, sub in pillars:
        items.append(f'''
  {card(x, 122, 190, 116, ACCENT)}
  {copy(x + 16, 154, num, 12, ACCENT, "700")}
  {copy(x + 16, 180, heading, 14, INK, "700")}
  {copy(x + 16, 204, sub, 12, MUTED)}
''')
    labels = ["Python", "TypeScript", "React", "FastAPI", "PyTorch", "OpenAI", "RAG", "Vision", "Voice", "n8n"]
    x = 40.0
    chips = []
    for label in labels:
        w = 28 + len(label) * 7.2
        chips.append(pill(x, 256, label, w))
        x += w + 6
    body = field(900, 312) + heading_block("EXPERTISE", "One stack from model to product") + "".join(items) + "".join(chips)
    return svg_wrap(900, 312, body, "Expertise and stack")


def work() -> str:
    projects = [
        ("01", "GestureCam AI", "Control a camera with hand gestures in real time.", "MediaPipe  ·  JavaScript  ·  WebRTC"),
        ("02", "BluePilot", "Voice assistant for desktop tasks in English or Urdu.", "Python  ·  SpeechRecognition  ·  edge-tts"),
        ("03", "BlueSight", "Vision and voice health assistant for educational demos.", "Flask  ·  Groq  ·  Whisper"),
        ("04", "Fuel Route API", "Plans US routes and cheaper fuel stops along the way.", "Django REST  ·  OpenRouteService  ·  Leaflet"),
        ("05", "Raxha Docs", "Document editor with save, import, and email sharing.", "Next.js  ·  TipTap  ·  Prisma"),
        ("06", "AI Note Summarizer", "Turns notes, PDFs, and Word files into short summaries.", "Python  ·  Streamlit  ·  PyMuPDF"),
    ]
    cards = []
    for i, (num, name, desc, stack) in enumerate(projects):
        col = i % 2
        row = i // 2
        x = 40 + col * 420
        y = 122 + row * 128
        cards.append(f'''
  {card(x, y, 400, 116, ACCENT)}
  <rect x="{x + 16}" y="{y + 16}" width="28" height="28" rx="8" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="1"/>
  <text x="{x + 30}" y="{y + 35}" text-anchor="middle" fill="{ACCENT_DEEP}" font-family="{FONT}" font-size="11" font-weight="700">{num}</text>
  {copy(x + 54, y + 35, name, 17, INK, "700")}
  {copy(x + 18, y + 66, desc, 13, MUTED)}
  {copy(x + 18, y + 92, stack, 12, TEAL, "700")}
''')
    body = field(900, 528) + heading_block("PROJECTS", "Work with product and market value") + "".join(cards)
    return svg_wrap(900, 528, body, "Projects")


def journey() -> str:
    roles = [
        ("2026 — Now", "AI Engineer", "Encore Pay  ·  Dubai, remote", True),
        ("2026 — Now", "Associate AI Developer", "Bizaffix  ·  Austin, remote", True),
        ("2026 — Now", "Team Lead", "Bluexech AI  ·  Client delivery", True),
        ("2025 — 2026", "Associate Python Developer", "Aerial Teknology  ·  Odoo / APIs", False),
        ("2024 — 2025", "Jr. Full Stack Developer", "iTANZ  ·  Django, Flask, React", False),
        ("2023 — 2024", "Frontend Web Developer", "Logic Saint  ·  React, Next.js", False),
    ]
    rows = []
    for i, (when, role, org, live) in enumerate(roles):
        y = 136 + i * 36
        rows.append(f'''
  <circle cx="58" cy="{y - 4}" r="7" fill="{ACCENT if live else SURFACE}" stroke="{ACCENT if live else LINE}" stroke-width="1.5"/>
  <circle cx="58" cy="{y - 4}" r="2.4" fill="{SURFACE if live else ACCENT}"/>
  {copy(78, y, when, 12, MUTED, "600")}
  {copy(210, y, role, 14, INK, "700")}
  {copy(500, y, org, 13, MUTED)}
''')
    body = field(900, 472) + heading_block("JOURNEY", "Experience, study, and credentials") + f'''
  <line x1="58" y1="124" x2="58" y2="320" stroke="{LINE}" stroke-width="2"/>
  {''.join(rows)}
  {card(40, 348, 820, 96, TEAL)}
  {icon_badge(56, 362, "study")}
  {copy(92, 378, "MS Artificial Intelligence   ·   NED University   ·   2025–2027", 14, INK, "700")}
  {copy(92, 402, "BS Computer Science   ·   SMIU   ·   2020–2024", 14, INK)}
  {copy(60, 428, "Azure AI Fundamentals   ·   Google Cloud AI   ·   ORCID 0009-0005-5645-6562", 12, MUTED)}
'''
    return svg_wrap(900, 472, body, "Journey")


def services() -> str:
    items = [
        ("01", "AI Development", "Custom products around real workflows"),
        ("02", "AI Agents", "Decision flows that keep moving"),
        ("03", "Computer Vision", "Detection, monitoring, analysis"),
        ("04", "Generative AI", "Assistants grounded in your data"),
        ("05", "Automation", "Support, ops, and reporting loops"),
        ("06", "Machine Learning", "Forecasting scoped for operations"),
    ]
    cards = []
    for i, (num, heading, sub) in enumerate(items):
        col = i % 3
        row = i // 3
        x = 40 + col * 280
        y = 122 + row * 100
        cards.append(f'''
  {card(x, y, 264, 86, ACCENT)}
  {copy(x + 18, y + 36, num, 12, ACCENT, "700")}
  {copy(x + 46, y + 36, heading, 15, INK, "700")}
  {copy(x + 18, y + 62, sub, 12, MUTED)}
''')
    body = field(900, 336) + heading_block("SERVICES", "What I can build for teams") + "".join(cards)
    return svg_wrap(900, 336, body, "Services")


def band(kicker_text: str, heading: str, title_text: str) -> str:
    body = field(900, 128) + corners(900, 128, 14) + heading_block(kicker_text, heading, 26)
    return svg_wrap(900, 128, body, title_text)


def divider() -> str:
    dots = "".join(
        f'<circle cx="{120 + i * 18}" cy="20" r="1.5" fill="{PATTERN}"/>' for i in range(14)
    ) + "".join(
        f'<circle cx="{548 + i * 18}" cy="20" r="1.5" fill="{PATTERN}"/>' for i in range(14)
    )
    body = f'''
  <line x1="70" y1="20" x2="360" y2="20" stroke="url(#fade)" stroke-width="1.6" stroke-linecap="round"/>
  {dots}
  <rect x="418" y="12" width="16" height="16" rx="3" transform="rotate(45 426 20)" fill="{ACCENT_SOFT}" stroke="{ACCENT}" stroke-width="1.2"/>
  <circle cx="426" cy="20" r="3" fill="{ACCENT}"/>
  <circle cx="448" cy="20" r="2.2" fill="{TEAL}"/>
  <line x1="470" y1="20" x2="830" y2="20" stroke="url(#fade)" stroke-width="1.6" stroke-linecap="round"/>
'''
    return svg_wrap(900, 40, body, "Divider")


LINK_ICONS = {
    "github": (
        '<path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 '
        "0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695"
        "-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99"
        ".105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225"
        "-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405"
        "c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605"
        "-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57"
        'A12.02 12.02 0 0 0 24 12c0-6.63-5.37-12-12-12z"/>'
    ),
    "linkedin": (
        '<path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 '
        "2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 "
        "5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.128 2.062 2.062 0 0 1 0 4.128zM7.119 20.452H3.555V9h3.564v11.452z"
        "M22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729"
        'C24 .774 23.2 0 22.222 0h.003z"/>'
    ),
    "orcid": (
        '<path d="M12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zM7.369 4.378c.525 0 .947.431.947.947'
        "s-.422.947-.947.947a.95.95 0 0 1-.947-.947c0-.525.422-.947.947-.947zm-.722 3.038h1.444v10.041H6.647V7.416zm3.562 0h3.9"
        "c3.712 0 5.344 2.653 5.344 5.025 0 2.578-2.016 5.025-5.325 5.025h-3.919V7.416zm1.444 1.303v7.444h2.297c3.272 0 "
        '4.022-2.484 4.022-3.722 0-1.847-1.184-3.722-3.947-3.722h-2.372z"/>'
    ),
    "email": (
        '<path d="M2 5.5A2.5 2.5 0 0 1 4.5 3h15A2.5 2.5 0 0 1 22 5.5v13a2.5 2.5 0 0 1-2.5 2.5h-15A2.5 2.5 0 0 1 2 18.5v-13zm2.2.7 '
        "7.1 5.2a1.2 1.2 0 0 0 1.4 0l7.1-5.2H4.2zm15.3 1.7-6.3 4.6a3.2 3.2 0 0 1-3.8 0L3.1 7.9V18.5c0 .6.5 1.1 1.1 1.1h15.6"
        'c.6 0 1.1-.5 1.1-1.1V7.9z"/>'
    ),
}


def inset_chip(label: str, value: str = "") -> str:
    text = f"{label}   {value}" if value else label
    width = max(136, int(50 + len(text) * 7.4))
    height = 52
    body = f'''
  <rect x="4" y="5" width="{width - 8}" height="{height - 12}" rx="12" fill="{SURFACE}" stroke="{LINE}" stroke-width="1" filter="url(#soft)"/>
  <rect x="4" y="16" width="4" height="20" rx="2" fill="{ACCENT}"/>
  <circle cx="20" cy="27" r="2.4" fill="{TEAL}"/>
  <text x="{width / 2 + 6:.1f}" y="32" text-anchor="middle" fill="{ACCENT_DEEP}" font-family="{FONT}" font-size="13" font-weight="700">{text}</text>
'''
    return svg_wrap(width, height, body, text)


def link_box(label: str, icon_key: str) -> str:
    icon = LINK_ICONS[icon_key]
    body = f'''
  <rect x="4" y="5" width="148" height="50" rx="12" fill="{SURFACE}" stroke="{LINE}" stroke-width="1" filter="url(#soft)"/>
  <rect x="4" y="16" width="4" height="28" rx="2" fill="{ACCENT}"/>
  <rect x="132" y="12" width="12" height="36" fill="url(#hatch)"/>
  <g transform="translate(22 21) scale(0.72)" fill="{ACCENT}">{icon}</g>
  <text x="48" y="35" fill="{INK}" font-family="{FONT}" font-size="13" font-weight="700">{label}</text>
'''
    return svg_wrap(156, 60, body, label)


def footer() -> str:
    body = field(900, 164) + corners(900, 164, 16) + heading_block("NOTE", "A model in a notebook isn't a product.", 26) + f'''
  {copy(40, 128, "Real impact happens when AI leaves the lab and enters the workflow.", 14, MUTED)}
  <circle cx="40" cy="146" r="2.4" fill="{ACCENT}"/>
  <circle cx="52" cy="146" r="2.4" fill="{TEAL}"/>
  <circle cx="64" cy="146" r="2.4" fill="{LINE}"/>
'''
    return svg_wrap(900, 164, body, "Footer")


def metric_tile(x: int, y: int, w: int, num: str, label: str) -> str:
    return f'''
  {card(x, y, w, 78, ACCENT)}
  <text x="{x + 16}" y="{y + 38}" fill="{ACCENT}" font-family="{FONT}" font-size="24" font-weight="700">{num}</text>
  {copy(x + 16, y + 62, label, 12, MUTED)}
'''


def lang_bar(y: int, name: str, pct: float, color: str) -> str:
    width = 620 * (pct / 33.20)
    return f'''
  {copy(40, y, name, 13, INK, "700")}
  <rect x="168" y="{y - 12}" width="620" height="14" rx="7" fill="{SURFACE}" stroke="{LINE}" stroke-width="1"/>
  <rect x="168" y="{y - 12}" width="{width:.1f}" height="14" rx="7" fill="{color}"/>
  {copy(802, y, f"{pct:.2f}%", 12, MUTED, "700")}
'''


def metrics() -> str:
    overview = [
        (40, "26", "Public repos"),
        (320, "86", "Stars earned"),
        (600, "6", "Forks received"),
        (40, "4", "Followers"),
        (320, "110", "Contributions"),
        (600, "2023", "Building since"),
    ]
    activity = [
        (40, "54", "Commits, last year"),
        (250, "6", "Pull requests"),
        (460, "1", "Issues opened"),
        (670, "3", "Repos contributed"),
        (40, "0", "Current streak"),
        (250, "3", "Longest streak"),
        (460, "1", "Following"),
        (670, "4", "GitHub Pages"),
    ]
    overview_svg = "".join(metric_tile(x, 196 if i < 3 else 286, 260, num, label) for i, (x, num, label) in enumerate(overview))
    activity_svg = "".join(
        metric_tile(x, 428 if i < 4 else 518, 190, num, label) for i, (x, num, label) in enumerate(activity)
    )
    languages = [
        (668, "JavaScript", 33.20, "#C46B2C"),
        (700, "Python", 27.04, "#D4925A"),
        (732, "HTML", 16.89, "#2F6F73"),
        (764, "CSS", 14.27, "#E0A36A"),
        (796, "TypeScript", 8.59, "#8A4516"),
    ]
    lang_svg = "".join(lang_bar(y, name, pct, color) for y, name, pct, color in languages)
    mix = [
        (40, "8", "Python repos"),
        (250, "6", "JavaScript repos"),
        (460, "6", "HTML repos"),
        (670, "24", "Original repos"),
    ]
    mix_svg = "".join(metric_tile(x, 876, 190, num, label) for x, num, label in mix)
    body = field(900, 1000) + heading_block("GITHUB", "Extended metrics", 26) + f'''
  {copy(40, 124, "Public snapshot across profile, activity, languages, and repositories.", 13, MUTED)}
  {kicker(40, 180, "OVERVIEW")}
  {overview_svg}
  {kicker(40, 388, "ACTIVITY")}
  {copy(148, 388, "Last-year work, streaks, and publishing.", 12, MUTED)}
  {activity_svg}
  {copy(40, 612, "Longest streak ran Aug 9 – Aug 11. Current streak is 0 days.", 12, MUTED)}
  {kicker(40, 644, "LANGUAGES")}
  {copy(160, 644, "Share of code across public repositories.", 12, MUTED)}
  {lang_svg}
  {kicker(40, 840, "REPOSITORIES")}
  {copy(176, 840, "Primary language on original public repos, plus 2 forks.", 12, MUTED)}
  {mix_svg}
  {copy(40, 972, "1 TypeScript repo and 3 repos without a primary language are included in the 24 original repos.", 12, MUTED)}
'''
    return svg_wrap(900, 1000, body, "Extended GitHub metrics")


def recolor_snake(src: Path, dest: Path, dark: bool = False) -> None:
    text = src.read_text(encoding="utf-8")
    if dark:
        root = ":root{--cb:#8B93A8;--cs:#F0C9A0;--ce:#30363D;--c0:#30363D;--c1:#C46B2C;--c2:#E0A36A;--c3:#F0C9A0;--c4:#FFF4E8}"
        bg = "none"
        stroke = "1.3px"
    else:
        root = ":root{--cb:#C4B4A6;--cs:#C46B2C;--ce:#E7D9CC;--c0:#E7D9CC;--c1:#E8C4A4;--c2:#D4925A;--c3:#C46B2C;--c4:#8A4516}"
        bg = "none"
        stroke = "1.3px"
    text = re.sub(r":root\{[^}]+\}", root, text, count=1)
    text = re.sub(r"stroke-width:[0-9.]+px", f"stroke-width:{stroke}", text, count=1)
    text = text.replace("shape-rendering:geometricPrecision", "shape-rendering:crispEdges")
    text = re.sub(r'\sstyle="background:[^"]*"', "", text, count=1)
    board = f'<rect id="board" x="-16" y="-32" width="880" height="192" rx="18" fill="{bg}"/>'
    if 'id="board"' in text:
        text = re.sub(r'<rect id="board"[^/]*/>', board, text, count=1)
    else:
        text = text.replace("<desc>", board + "<desc>", 1)
    dest.write_text(text, encoding="utf-8")


def strip_theme_defs(text: str) -> str:
    return re.sub(
        r"<defs>\s*<linearGradient id=\"accent\".*?</defs>",
        "",
        text,
        count=1,
        flags=re.S,
    )


def restyle_light(text: str) -> str:
    replacements = {
        "#E6EAF1": "#FFFFFF",
        "#e6eaf1": "#FFFFFF",
        "#DDE3EE": "#FFFFFF",
        "#F5F7FC": "#FFFFFF",
        "#1F3FBF": "#C46B2C",
        "#1f3fbf": "#C46B2C",
        "#6C4DFF": "#C46B2C",
        "#8B7CFF": "#C46B2C",
        "#2C3344": "#1C1917",
        "#141824": "#1C1917",
        "#171A21": "#1C1917",
        "#1B2430": "#1C1917",
        "#1F2328": "#1C1917",
        "#6D7688": "#6F675F",
        "#667085": "#6F675F",
        "#5C6170": "#6F675F",
        "#5C6778": "#6F675F",
        "#656D76": "#6F675F",
        "#D5DBE6": "#E4D9CE",
        "#E6EAF2": "#E4D9CE",
        "#e6eaf2": "#E4D9CE",
        "#B7BFCE": "#E4D9CE",
        "#E4E8EF": "#E4D9CE",
        "#e4e8ef": "#E4D9CE",
        "#D0D7DE": "#E4D9CE",
    }
    text = strip_theme_defs(text)
    text = text.replace(' filter="url(#soft)"', "").replace(" filter='url(#soft)'", "")
    text = text.replace(' filter="url(#inset)"', "").replace(' filter="url(#raised)"', "")
    text = text.replace(" filter='url(#inset)'", "").replace(" filter='url(#raised)'", "")
    for old, new in replacements.items():
        text = text.replace(old, new)
    if 'id="soft"' not in text:
        text = re.sub(r"(<svg\b[^>]*>)", r"\1<defs>" + THEME_DEFS + "</defs>", text, count=1)
    if 'data-testid="card-bg"' in text:
        text = text.replace('data-testid="card-bg"', 'data-testid="card-bg" filter="url(#soft)"', 1)
        if 'stroke="#E4D9CE"' not in text:
            text = text.replace('stroke="none"', 'stroke="#E4D9CE"', 1)
    text = re.sub(
        r"<rect fill='#FFFFFF' rx='18'[^/]*/>",
        "<rect fill='#FFFFFF' rx='18' stroke='#E4D9CE' stroke-width='1' filter='url(#soft)' x='0.5' y='0.5' width='494' height='194'/>",
        text,
        count=1,
    )
    return text


def restyle_dark(text: str) -> str:
    text = strip_theme_defs(text)
    replacements = {
        "#FFFFFF": "#161B22",
        "#1C1917": "#F3EEE8",
        "#6F675F": "#B0A79E",
        "#E4D9CE": "#3A332E",
        "#C46B2C": "#E0A36A",
        'fill="white"': 'fill="#161B22"',
        "fill='white'": "fill='#161B22'",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    text = text.replace("<rect width='495' height='195' fill='#161B22'/>", "<rect width='495' height='195' fill='white'/>")
    text = text.replace('<rect width="495" height="195" fill="#161B22"/>', '<rect width="495" height="195" fill="white"/>')
    apply(DARK)
    if 'id="soft"' not in text:
        text = re.sub(r"(<svg\b[^>]*>)", r"\1<defs>" + THEME_DEFS + "</defs>", text, count=1)
    apply(LIGHT)
    return text


def restyle_cards() -> None:
    apply(LIGHT)
    for name in ("stats.svg", "top-langs.svg", "streak.svg"):
        path = ASSETS / name
        if not path.exists():
            continue
        light = restyle_light(path.read_text(encoding="utf-8"))
        path.write_text(light, encoding="utf-8")
        dark_name = name.replace(".svg", "-dark.svg")
        (ASSETS / dark_name).write_text(restyle_dark(light), encoding="utf-8")
        print("restyled", name, "and", dark_name)


def generated_files() -> dict:
    return {
        "header.svg": header(),
        "panel-about.svg": about(),
        "panel-now.svg": now(),
        "panel-expertise.svg": expertise(),
        "panel-work.svg": work(),
        "panel-journey.svg": journey(),
        "panel-services.svg": services(),
        "panel-activity.svg": band("ACTIVITY", "GitHub stats, languages, and streak", "Activity"),
        "panel-connect.svg": band("CONNECT", "Let's build something that ships", "Connect"),
        "panel-snake.svg": band("CONTRIBUTION SNAKE", "Watch the grid clear", "Contribution snake"),
        "divider.svg": divider(),
        "footer.svg": footer(),
        "link-github.svg": link_box("GitHub", "github"),
        "link-linkedin.svg": link_box("LinkedIn", "linkedin"),
        "link-orcid.svg": link_box("ORCID", "orcid"),
        "link-email.svg": link_box("Email", "email"),
        "chip-visitors.svg": inset_chip("visitors", "36"),
        "chip-followers.svg": inset_chip("followers", "4"),
        "chip-open.svg": inset_chip("open to AI roles"),
        "chip-study.svg": inset_chip("MS AI  ·  NED University"),
        "tag-gesturecam.svg": inset_chip("GestureCam AI"),
        "tag-bluepilot.svg": inset_chip("BluePilot"),
        "tag-bluesight.svg": inset_chip("BlueSight"),
        "tag-fuel.svg": inset_chip("Fuel Route API"),
        "tag-raxha.svg": inset_chip("Raxha Docs"),
        "tag-notes.svg": inset_chip("Note Summarizer"),
    }


def main() -> None:
    for theme in (LIGHT, DARK):
        apply(theme)
        suffix = theme["suffix"]
        for name, content in generated_files().items():
            dest = ASSETS / name.replace(".svg", f"{suffix}.svg")
            dest.write_text(content, encoding="utf-8")
            print("wrote", dest.name)
        metrics_name = "github-metrics.svg" if not suffix else "github-metrics-dark.svg"
        (ROOT / metrics_name).write_text(metrics(), encoding="utf-8")
        print("wrote", metrics_name)

    light_src = ASSETS / "snake.svg"
    dark_src = ASSETS / "snake-dark.svg"
    if light_src.exists():
        recolor_snake(light_src, light_src, dark=False)
        print("wrote snake.svg")
    if dark_src.exists():
        recolor_snake(dark_src, dark_src, dark=True)
        print("wrote snake-dark.svg")
    restyle_cards()
    publish_versioned_assets()


def versioned_path(path: Path) -> Path:
    return path.with_name(f"{path.stem}-{ASSET_VERSION}{path.suffix}")


def publish_versioned_assets() -> None:
    sources = [
        path
        for path in ASSETS.glob("*.svg")
        if f"-{ASSET_VERSION}" not in path.stem and path.name not in {"tag-dino.svg", "github-metrics-live.svg"}
    ]
    sources.extend([ROOT / "github-metrics.svg", ROOT / "github-metrics-dark.svg"])
    for src in sources:
        if not src.exists():
            continue
        dest = versioned_path(src)
        dest.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
        print("versioned", dest.name)


if __name__ == "__main__":
    main()
