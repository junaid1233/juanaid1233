"""Lumen neumorphism: muted surface, raised and inset depth."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

CANVAS = "#E6EAF1"
SURFACE = "#E6EAF1"
WELL = "#E6EAF1"
WELL_DEEP = "#DDE3EE"
WHITE = "#E6EAF1"
INK = "#2C3344"
MUTED = "#6D7688"
LINE = "#D5DBE6"
ACCENT = "#6C4DFF"
ACCENT_DEEP = "#4B2FE0"
ACCENT_SOFT = "#DDD6FF"
WASH = "#E6EAF1"
FONT = "Arial, Helvetica, sans-serif"

NEU_DEFS = '''
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#8B74FF"/>
      <stop offset="1" stop-color="#5A38F0"/>
    </linearGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#6C4DFF" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#6C4DFF" stop-opacity="1"/>
      <stop offset="1" stop-color="#6C4DFF" stop-opacity="0"/>
    </linearGradient>
    <filter id="raised" x="-40%" y="-40%" width="180%" height="180%" color-interpolation-filters="sRGB">
      <feGaussianBlur in="SourceAlpha" stdDeviation="5" result="blur"/>
      <feOffset in="blur" dx="7" dy="7" result="offDark"/>
      <feFlood flood-color="#B7BFCE" flood-opacity="0.95" result="darkColor"/>
      <feComposite in="darkColor" in2="offDark" operator="in" result="darkShadow"/>
      <feOffset in="blur" dx="-7" dy="-7" result="offLight"/>
      <feFlood flood-color="#FFFFFF" flood-opacity="0.95" result="lightColor"/>
      <feComposite in="lightColor" in2="offLight" operator="in" result="lightShadow"/>
      <feMerge>
        <feMergeNode in="darkShadow"/>
        <feMergeNode in="lightShadow"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="inset" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
      <feComponentTransfer in="SourceAlpha" result="inv">
        <feFuncA type="table" tableValues="1 0"/>
      </feComponentTransfer>
      <feGaussianBlur in="inv" stdDeviation="3.5" result="blur"/>
      <feOffset in="blur" dx="4" dy="4" result="offDark"/>
      <feFlood flood-color="#B7BFCE" flood-opacity="0.9" result="darkColor"/>
      <feComposite in="darkColor" in2="offDark" operator="in" result="darkRaw"/>
      <feComposite in="darkRaw" in2="SourceAlpha" operator="in" result="darkInner"/>
      <feOffset in="blur" dx="-4" dy="-4" result="offLight"/>
      <feFlood flood-color="#FFFFFF" flood-opacity="0.9" result="lightColor"/>
      <feComposite in="lightColor" in2="offLight" operator="in" result="lightRaw"/>
      <feComposite in="lightRaw" in2="SourceAlpha" operator="in" result="lightInner"/>
      <feMerge>
        <feMergeNode in="SourceGraphic"/>
        <feMergeNode in="darkInner"/>
        <feMergeNode in="lightInner"/>
      </feMerge>
    </filter>
'''


def svg_wrap(width: int, height: int, body: str, title: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{title}">
  <title>{title}</title>
  <defs>
    {NEU_DEFS}
  </defs>
  {body}
</svg>
'''


def shell(width: int, height: int, fill: str = SURFACE) -> str:
    return f'''
  <rect width="{width}" height="{height}" rx="28" fill="{CANVAS}"/>
  <rect x="16" y="16" width="{width - 32}" height="{height - 32}" rx="24" fill="{fill}" filter="url(#raised)"/>
'''


def kicker(x: int, y: int, text: str) -> str:
    return (
        f'<text x="{x}" y="{y}" fill="{ACCENT}" font-family="{FONT}" '
        f'font-size="12" font-weight="700" letter-spacing="1.6">{text}</text>'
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


def pill(x: float, y: float, text: str, width: float) -> str:
    return f'''
  <rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="30" rx="15" fill="{SURFACE}" filter="url(#raised)"/>
  <text x="{x + width / 2:.1f}" y="{y + 20:.1f}" text-anchor="middle" fill="{ACCENT_DEEP}" font-family="{FONT}" font-size="12" font-weight="700">{text}</text>
'''


def card(x: int, y: int, w: int, h: int) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{WELL}" filter="url(#inset)"/>'


def header() -> str:
    body = shell(900, 360) + f'''
  <rect x="40" y="40" width="118" height="28" rx="14" fill="{SURFACE}" filter="url(#inset)"/>
  <text x="99" y="59" text-anchor="middle" fill="{ACCENT_DEEP}" font-family="{FONT}" font-size="12" font-weight="700">AI Engineer</text>

  <text x="40" y="128" fill="{INK}" font-family="{FONT}" font-size="52" font-weight="700">Muhammad</text>
  <text x="40" y="186" fill="{ACCENT}" font-family="{FONT}" font-size="52" font-weight="700">Junaid</text>
  {copy(40, 228, "I build systems that listen, see, and act.", 18, INK, "600")}
  {copy(40, 258, "Full-stack developer  ·  Karachi  ·  Open to AI roles", 14, MUTED)}
  {copy(40, 304, "MS Artificial Intelligence, NED University", 13, MUTED)}

  <path d="M652 118 H678 M770 118 H796 M652 118 V138 M796 118 V138 M652 236 H678 M770 236 H796 M652 216 V236 M796 216 V236" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>
  <text x="724" y="186" text-anchor="middle" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" font-family="Segoe UI, Arial, Helvetica, sans-serif" font-size="64" font-weight="700" letter-spacing="-1">MJ</text>
  <line x1="688" y1="204" x2="760" y2="204" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/>
'''
    return svg_wrap(900, 360, body, "Muhammad Junaid — AI Engineer")


def about() -> str:
    stats = [
        (40, "4+", "Years experience"),
        (250, "29+", "Projects shipped"),
        (460, "6", "AI domains"),
        (670, "12+", "Tech stacks"),
    ]
    tiles = []
    for x, num, label in stats:
        tiles.append(f'''
  {card(x, 176, 190, 84)}
  <text x="{x + 18}" y="216" fill="{ACCENT}" font-family="{FONT}" font-size="28" font-weight="700">{num}</text>
  {copy(x + 18, 240, label, 13, MUTED)}
''')
    body = shell(900, 288) + f'''
  {kicker(40, 52, "ABOUT")}
  {title(40, 88, "Engineering intelligence that ships.")}
  {copy(40, 122, "Production systems for RAG, autonomous agents, voice automation,", 15, INK)}
  {copy(40, 146, "and computer vision. Fintech AI, health AI, and an MS in AI at NED.", 15, INK)}
  {''.join(tiles)}
'''
    return svg_wrap(900, 288, body, "About Muhammad Junaid")


def now() -> str:
    cards = [
        (40, "Role", "AI Engineer", "Encore Pay  ·  Fintech"),
        (250, "Health AI", "Associate AI Dev", "Bizaffix  ·  RAG and agents"),
        (460, "Studio", "Team Lead", "Bluexech AI  ·  Delivery"),
        (670, "Study", "MS in AI", "NED University"),
    ]
    parts = []
    for x, k, t, s in cards:
        parts.append(f'''
  {card(x, 112, 190, 112)}
  <rect x="{x + 16}" y="128" width="36" height="6" rx="3" fill="url(#accent)"/>
  {copy(x + 16, 158, k, 12, ACCENT, "700")}
  {copy(x + 16, 184, t, 16, INK, "700")}
  {copy(x + 16, 206, s, 12, MUTED)}
''')
    body = shell(900, 252) + f'''
  {kicker(40, 52, "CURRENTLY")}
  {title(40, 88, "What I am building now")}
  {''.join(parts)}
'''
    return svg_wrap(900, 252, body, "Currently")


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
  {card(x, 112, 190, 108)}
  {copy(x + 16, 140, num, 12, ACCENT, "700")}
  {copy(x + 16, 168, heading, 14, INK, "700")}
  {copy(x + 16, 192, sub, 12, MUTED)}
''')
    labels = ["Python", "TypeScript", "React", "FastAPI", "PyTorch", "OpenAI", "RAG", "Vision", "Voice", "n8n"]
    x = 40.0
    chips = []
    for label in labels:
        w = 28 + len(label) * 7.6
        chips.append(pill(x, 238, label, w))
        x += w + 8
    body = shell(900, 292) + f'''
  {kicker(40, 52, "EXPERTISE")}
  {title(40, 88, "One stack from model to product")}
  {''.join(items)}
  {''.join(chips)}
'''
    return svg_wrap(900, 292, body, "Expertise and stack")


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
        y = 112 + row * 124
        cards.append(f'''
  {card(x, y, 400, 112)}
  <circle cx="{x + 28}" cy="{y + 30}" r="12" fill="{ACCENT_SOFT}"/>
  <text x="{x + 28}" y="{y + 34}" text-anchor="middle" fill="{ACCENT_DEEP}" font-family="{FONT}" font-size="10" font-weight="700">{num}</text>
  {copy(x + 50, y + 35, name, 17, INK, "700")}
  {copy(x + 22, y + 64, desc, 13, MUTED)}
  {copy(x + 22, y + 90, stack, 12, ACCENT, "700")}
''')
    body = shell(900, 508) + f'''
  {kicker(40, 52, "PROJECTS")}
  {title(40, 88, "Work with product and market value")}
  {''.join(cards)}
'''
    return svg_wrap(900, 508, body, "Projects")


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
        y = 128 + i * 36
        rows.append(f'''
  <circle cx="58" cy="{y - 4}" r="7" fill="{ACCENT if live else SURFACE}" filter="url(#raised)"/>
  {copy(78, y, when, 12, MUTED, "600")}
  {copy(210, y, role, 14, INK, "700")}
  {copy(500, y, org, 13, MUTED)}
''')
    body = shell(900, 456) + f'''
  {kicker(40, 52, "JOURNEY")}
  {title(40, 88, "Experience, study, and credentials")}
  <line x1="58" y1="118" x2="58" y2="312" stroke="{LINE}" stroke-width="2"/>
  {''.join(rows)}
  {card(40, 340, 820, 88)}
  {copy(60, 372, "MS Artificial Intelligence   ·   NED University   ·   2025–2027", 14, INK, "700")}
  {copy(60, 396, "BS Computer Science   ·   SMIU   ·   2020–2024", 14, INK)}
  {copy(60, 418, "Azure AI Fundamentals   ·   Google Cloud AI   ·   ORCID 0009-0005-5645-6562", 12, MUTED)}
'''
    return svg_wrap(900, 456, body, "Journey")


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
        y = 112 + row * 96
        cards.append(f'''
  {card(x, y, 264, 82)}
  {copy(x + 18, y + 32, num, 12, ACCENT, "700")}
  {copy(x + 46, y + 32, heading, 15, INK, "700")}
  {copy(x + 18, y + 58, sub, 12, MUTED)}
''')
    body = shell(900, 324) + f'''
  {kicker(40, 52, "SERVICES")}
  {title(40, 88, "What I can build for teams")}
  {''.join(cards)}
'''
    return svg_wrap(900, 324, body, "Services")


def band(kicker_text: str, heading: str, title_text: str) -> str:
    body = shell(900, 120) + f'''
  {kicker(40, 52, kicker_text)}
  {title(40, 86, heading, 26)}
'''
    return svg_wrap(900, 120, body, title_text)


def divider() -> str:
    body = f'''
  <rect width="900" height="36" fill="{CANVAS}"/>
  <line x1="80" y1="18" x2="820" y2="18" stroke="url(#fade)" stroke-width="2" stroke-linecap="round"/>
  <circle cx="450" cy="18" r="5" fill="{ACCENT}"/>
'''
    return svg_wrap(900, 36, body, "Divider")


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
    width = max(128, int(42 + len(text) * 7.4))
    height = 52
    body = f'''
  <rect width="{width}" height="{height}" rx="16" fill="{CANVAS}"/>
  <rect x="5" y="5" width="{width - 10}" height="{height - 10}" rx="14" fill="{SURFACE}" filter="url(#inset)"/>
  <rect x="10" y="10" width="{width - 20}" height="{height - 20}" rx="11" fill="{WELL_DEEP}" filter="url(#inset)"/>
  <text x="{width / 2:.1f}" y="32" text-anchor="middle" fill="{ACCENT_DEEP}" font-family="{FONT}" font-size="13" font-weight="700">{text}</text>
'''
    return svg_wrap(width, height, body, text)


def link_box(label: str, icon_key: str) -> str:
    icon = LINK_ICONS[icon_key]
    body = f'''
  <rect width="156" height="60" rx="18" fill="{CANVAS}"/>
  <rect x="6" y="6" width="144" height="48" rx="16" fill="{SURFACE}" filter="url(#inset)"/>
  <rect x="12" y="12" width="132" height="36" rx="12" fill="{WELL_DEEP}" filter="url(#inset)"/>
  <g transform="translate(22 21) scale(0.72)" fill="{ACCENT}">{icon}</g>
  <text x="46" y="35" fill="{INK}" font-family="{FONT}" font-size="13" font-weight="700">{label}</text>
'''
    return svg_wrap(156, 60, body, label)


def footer() -> str:
    body = shell(900, 140) + f'''
  {kicker(40, 52, "NOTE")}
  {title(40, 88, "A model in a notebook isn't a product.", 26)}
  {copy(40, 116, "Real impact happens when AI leaves the lab and enters the workflow.", 14, MUTED)}
'''
    return svg_wrap(900, 140, body, "Footer")


def metric_tile(x: int, y: int, w: int, num: str, label: str) -> str:
    return f'''
  {card(x, y, w, 78)}
  <text x="{x + 16}" y="{y + 36}" fill="{ACCENT}" font-family="{FONT}" font-size="24" font-weight="700">{num}</text>
  {copy(x + 16, y + 60, label, 12, MUTED)}
'''


def lang_bar(y: int, name: str, pct: float, color: str) -> str:
    width = 620 * (pct / 33.20)
    return f'''
  {copy(40, y, name, 13, INK, "700")}
  <rect x="168" y="{y - 12}" width="620" height="14" rx="7" fill="{WELL}" filter="url(#inset)"/>
  <rect x="168" y="{y - 12}" width="{width:.1f}" height="14" rx="7" fill="{color}"/>
  {copy(802, y, f"{pct:.2f}%", 12, MUTED, "700")}
'''


def metrics_overview() -> str:
    overview = [
        (40, "26", "Public repos"),
        (320, "86", "Stars earned"),
        (600, "6", "Forks received"),
        (40, "4", "Followers"),
        (320, "110", "Contributions"),
        (600, "2023", "Building since"),
    ]
    tiles = "".join(metric_tile(x, 108 if i < 3 else 198, 260, num, label) for i, (x, num, label) in enumerate(overview))
    body = shell(900, 308) + f'''
  {kicker(40, 52, "OVERVIEW")}
  {title(40, 86, "Profile snapshot", 24)}
  {tiles}
'''
    return svg_wrap(900, 308, body, "Overview metrics")


def metrics_activity() -> str:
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
    tiles = "".join(metric_tile(x, 120 if i < 4 else 210, 190, num, label) for i, (x, num, label) in enumerate(activity))
    body = shell(900, 348) + f'''
  {kicker(40, 52, "ACTIVITY")}
  {title(40, 86, "Last-year work and streaks", 24)}
  {copy(40, 108, "Longest streak ran Aug 9 – Aug 11. Current streak is 0 days.", 12, MUTED)}
  {tiles}
'''
    return svg_wrap(900, 348, body, "Activity metrics")


def metrics_languages() -> str:
    languages = [
        (128, "JavaScript", 33.20, "#6C4DFF"),
        (160, "Python", 27.04, "#8B74FF"),
        (192, "HTML", 16.89, "#A894FF"),
        (224, "CSS", 14.27, "#C4B8FF"),
        (256, "TypeScript", 8.59, "#4B2FE0"),
    ]
    lang_svg = "".join(lang_bar(y, name, pct, color) for y, name, pct, color in languages)
    body = shell(900, 300) + f'''
  {kicker(40, 52, "LANGUAGES")}
  {title(40, 86, "Share of public code", 24)}
  {lang_svg}
'''
    return svg_wrap(900, 300, body, "Language metrics")


def metrics_repositories() -> str:
    mix = [
        (40, "8", "Python repos"),
        (250, "6", "JavaScript repos"),
        (460, "6", "HTML repos"),
        (670, "24", "Original repos"),
    ]
    tiles = "".join(metric_tile(x, 120, 190, num, label) for x, num, label in mix)
    body = shell(900, 248) + f'''
  {kicker(40, 52, "REPOSITORIES")}
  {title(40, 86, "Original repos and primary languages", 24)}
  {copy(40, 108, "Plus 2 forks. 1 TypeScript repo and 3 repos without a primary language are in the 24.", 12, MUTED)}
  {tiles}
'''
    return svg_wrap(900, 248, body, "Repository metrics")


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
        (668, "JavaScript", 33.20, "#6C4DFF"),
        (700, "Python", 27.04, "#8B74FF"),
        (732, "HTML", 16.89, "#A894FF"),
        (764, "CSS", 14.27, "#C4B8FF"),
        (796, "TypeScript", 8.59, "#4B2FE0"),
    ]
    lang_svg = "".join(lang_bar(y, name, pct, color) for y, name, pct, color in languages)
    mix = [
        (40, "8", "Python repos"),
        (250, "6", "JavaScript repos"),
        (460, "6", "HTML repos"),
        (670, "24", "Original repos"),
    ]
    mix_svg = "".join(metric_tile(x, 876, 190, num, label) for x, num, label in mix)
    body = shell(900, 1000) + f'''
  {kicker(40, 52, "GITHUB")}
  {title(40, 86, "Extended metrics", 26)}
  {copy(40, 112, "Public snapshot across profile, activity, languages, and repositories.", 13, MUTED)}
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
        root = ":root{--cb:#8B93A8;--cs:#C4B8FF;--ce:#2A3144;--c0:#2A3144;--c1:#8B78FF;--c2:#6C4DFF;--c3:#A894FF;--c4:#E8E2FF}"
        bg = "#141824"
        stroke = "1.3px"
    else:
        root = ":root{--cb:#8E97A8;--cs:#6C4DFF;--ce:#D5DBE6;--c0:#D5DBE6;--c1:#D4CCFF;--c2:#A894FF;--c3:#7A62FF;--c4:#4B2FE0}"
        bg = CANVAS
        stroke = "1.3px"
    text = re.sub(r":root\{[^}]+\}", root, text, count=1)
    text = re.sub(r"stroke-width:[0-9.]+px", f"stroke-width:{stroke}", text, count=1)
    text = text.replace("shape-rendering:geometricPrecision", "shape-rendering:crispEdges")
    text = re.sub(r'\sstyle="background:[^"]*"', "", text, count=1)
    if "<svg " in text:
        text = text.replace("<svg ", f'<svg style="background:{bg}" ', 1)
    board = f'<rect id="board" x="-16" y="-32" width="880" height="192" rx="18" fill="{bg}"/>'
    if 'id="board"' in text:
        text = re.sub(r'<rect id="board"[^/]*/>', board, text, count=1)
    else:
        text = text.replace("<desc>", board + "<desc>", 1)
    dest.write_text(text, encoding="utf-8")


def restyle_cards() -> None:
    replacements = {
        "#FFFFFF": SURFACE,
        "#ffffff": SURFACE,
        "#F5F7FC": SURFACE,
        "#1F3FBF": ACCENT,
        "#1f3fbf": ACCENT,
        "#141824": INK,
        "#171A21": INK,
        "#667085": MUTED,
        "#5C6170": MUTED,
        "#E6EAF2": LINE,
        "#e6eaf2": LINE,
    }
    for name in ("stats.svg", "top-langs.svg", "streak.svg"):
        path = ASSETS / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for old, new in replacements.items():
            text = text.replace(old, new)
        text = text.replace('rx="16"', 'rx="18"').replace("rx='16'", "rx='18'")
        text = text.replace('stroke="#D5DBE6"', 'stroke="none"')
        text = text.replace("stroke='#D5DBE6'", "stroke='none'")
        if 'id="inset"' not in text:
            text = re.sub(r"(<svg\b[^>]*>)", r"\1<defs>" + NEU_DEFS + "</defs>", text, count=1)
        if 'filter="url(#inset)"' not in text and "filter='url(#inset)'" not in text:
            text = text.replace('data-testid="card-bg"', 'data-testid="card-bg" filter="url(#inset)"')
            text = text.replace(
                "fill='#E6EAF1' rx='18'",
                "fill='#E6EAF1' rx='18' filter='url(#inset)'",
                1,
            )
        path.write_text(text, encoding="utf-8")
        print("restyled", name)


def main() -> None:
    files = {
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
    for name, content in files.items():
        (ASSETS / name).write_text(content, encoding="utf-8")
        print("wrote", name)
    (ROOT / "github-metrics.svg").write_text(metrics(), encoding="utf-8")
    print("wrote github-metrics.svg")

    light_src = ASSETS / "snake.svg"
    dark_src = ASSETS / "snake-dark.svg"
    if light_src.exists():
        recolor_snake(light_src, light_src, dark=False)
        print("wrote snake.svg")
    if dark_src.exists():
        recolor_snake(dark_src, dark_src, dark=True)
        print("wrote snake-dark.svg")
    restyle_cards()


if __name__ == "__main__":
    main()
