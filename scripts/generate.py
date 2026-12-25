"""Draws every SVG in assets/. Run: python scripts/generate.py
With GITHUB_TOKEN set, stats are live; without it, the snapshot below is used."""
import json, os, random, urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

USER = "basmala-laouari"
OUT = Path(__file__).resolve().parent.parent / "assets"
BLUE, PURPLE, CYAN, PINK, TEXT, MUTED = "#7aa2f7", "#9d7cd8", "#5ef2ff", "#d68cff", "#e6e9ff", "#9aa5ce"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

# repo, language, tagline (edit freely)
PROJECTS = [
    ("Glaukopis", "JavaScript", "academic social platform for Algerian students"),
    ("portfolio", "JavaScript", "my corner of the internet"),
    ("EL-SAHA-PROJECT", "PLSQL", "distributed Oracle database project"),
    ("MACHINE-LEARNING-PROJECTS", "Jupyter Notebook", "notebooks that learn things"),
    ("Agenda", "Java", "a Java project"),
    ("Back-With-The-Milk", "CSS", "he said he'd be right back"),
]

def stats():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return {"contributions": 524, "repositories": 25, "followers": 8, "weeks": []}
    q = """query($u:String!){user(login:$u){followers{totalCount}
      repositories(privacy:PUBLIC,ownerAffiliations:OWNER){totalCount}
      contributionsCollection{contributionCalendar{totalContributions
        weeks{contributionDays{contributionCount}}}}}}"""
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": q, "variables": {"u": USER}}).encode(),
        headers={"Authorization": f"bearer {token}"})
    u = json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]
    cal = u["contributionsCollection"]["contributionCalendar"]
    return {"contributions": cal["totalContributions"],
            "repositories": u["repositories"]["totalCount"],
            "followers": u["followers"]["totalCount"],
            "weeks": [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]}

def text(x, y, s, size=14, fill=TEXT, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{fill}" {extra}>{escape(str(s))}</text>'

def stars(w, h, n, seed):
    r = random.Random(seed)
    return "".join(
        f'<circle class="tw" style="animation-delay:-{r.random()*4:.1f}s" cx="{r.randint(8,w-8)}" cy="{r.randint(8,h-8)}" '
        f'r="{r.choice([.7,1,1.6])}" fill="{r.choice([TEXT,CYAN,PINK,BLUE])}"/>' for _ in range(n))

def svg(name, w, h, body):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
.tw{{animation:tw 4s ease-in-out infinite}}
.fl{{animation:fl 6s ease-in-out infinite}}
.blink{{animation:bl 5s infinite;transform-box:fill-box;transform-origin:center}}
@keyframes tw{{50%{{opacity:.15}}}}
@keyframes fl{{50%{{transform:translateY(-6px)}}}}
@keyframes bl{{0%,93%,100%{{transform:scaleY(1)}}96%{{transform:scaleY(.08)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0b1026"/><stop offset=".55" stop-color="#171743"/><stop offset="1" stop-color="#2a1650"/></linearGradient>
<linearGradient id="neon" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w}" y2="{h}"><stop stop-color="{CYAN}"/><stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
{body}
</svg>''', encoding="utf-8")

def panel(x, y, w, h, r=18):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#sky)" stroke="url(#neon)" stroke-width="1.5"/>'

def owl():
    eye = lambda x: (f'<circle cx="{x}" cy="112" r="34" fill="#0b1026" stroke="url(#neon)" stroke-width="3" filter="url(#glow)"/>'
                     f'<g class="blink"><circle cx="{x}" cy="112" r="19" fill="{CYAN}" filter="url(#glow)"/>'
                     f'<circle cx="{x}" cy="112" r="9" fill="#0b1026"/><circle cx="{x+6}" cy="105" r="3.5" fill="#fff"/></g>')
    return f'''<g class="fl">
<path d="M45 75 L38 25 L85 55 Q115 43 145 55 L192 25 L185 75 Q212 120 195 185 Q175 248 115 250 Q55 248 35 185 Q18 120 45 75Z" fill="#1d1b4d" stroke="url(#neon)" stroke-width="3" filter="url(#glow)"/>
<path d="M38 140 Q28 205 85 232 Q65 190 68 155Z M192 140 Q202 205 145 232 Q165 190 162 155Z" fill="{PURPLE}" opacity=".55"/>
{eye(77)}{eye(153)}
<path d="M104 132 L126 132 L115 160Z" fill="{PINK}" filter="url(#glow)"/>
<path d="M90 180 q8 9 16 0 q9 9 18 0 q8 9 16 0 M100 201 q7 9 15 0 q8 9 15 0 M108 221 q7 8 14 0" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linecap="round"/>
<path d="M82 248 v12 M94 250 v11 M136 250 v11 M148 248 v12 M10 262 H220" stroke="url(#neon)" stroke-width="5" stroke-linecap="round" fill="none"/>
</g>'''

def hero():
    svg("hero.svg", 900, 320,
        panel(1, 1, 898, 318, 22) + stars(900, 320, 70, 1) +
        '<circle cx="820" cy="68" r="30" fill="#e6e9ff" filter="url(#glow)"/><circle cx="808" cy="60" r="27" fill="#1b1847"/>'
        f'<g transform="translate(45,30)">{owl()}</g>' +
        text(330, 112, "hi, i'm", 18, MUTED) +
        text(328, 162, "basmala laouari", 46, "url(#neon)", 'font-weight="700"') +
        text(330, 200, "data science master's student @ USTO, Oran", 16) +
        text(330, 228, "sole developer of Glaukopis", 16, PINK) +
        text(330, 272, "> why? just because.....", 16, CYAN) +
        '<rect class="tw" x="577" y="258" width="9" height="17" fill="#5ef2ff"/>')

def stats_card(s):
    tiles = [("contributions / year", s["contributions"], CYAN), ("public repositories", s["repositories"], BLUE), ("followers", s["followers"], PINK)]
    weeks = s["weeks"]
    h = 250 if weeks else 160
    body = stars(900, h, 35, 2)
    for i, (label, val, col) in enumerate(tiles):
        x = 12 + i * 300
        body += (f'<g class="fl" style="animation-delay:-{i*2}s">' + panel(x, 16, 276, 122) +
                 text(x+138, 82, val, 44, col, 'text-anchor="middle" font-weight="700" filter="url(#glow)"') +
                 text(x+138, 114, label, 13, MUTED, 'text-anchor="middle"') + '</g>')
    if weeks:
        top = max(weeks) or 1
        step = 876 / len(weeks)
        for i, v in enumerate(weeks):
            bh = 4 + 64 * v / top
            body += f'<rect x="{12+i*step:.1f}" y="{236-bh:.1f}" width="{step-4:.1f}" height="{bh:.1f}" rx="3" fill="url(#neon)" opacity="{.3 if v == 0 else .9}"/>'
    svg("stats.svg", 900, h, body)

def project_card(i, repo, lang, tagline):
    col = [CYAN, PINK, BLUE][i % 3]
    svg(f"{repo}.svg", 440, 154,
        f'<g class="fl" style="animation-delay:-{i*1.1:.1f}s">' + panel(6, 12, 428, 130) +
        f'<g transform="translate(6,12)">{stars(428, 130, 12, i + 10)}</g>' +
        text(28, 52, repo, 18 if len(repo) < 22 else 16, col, 'font-weight="700"') +
        text(28, 82, tagline, 13 if len(tagline) < 45 else 11.5) +
        f'<circle cx="33" cy="115" r="6" fill="{col}" filter="url(#glow)"/>' +
        text(48, 120, lang, 13, MUTED) + text(412, 121, "↗", 20, col, 'text-anchor="end"') + '</g>')

hero()
stats_card(stats())
for i, p in enumerate(PROJECTS):
    project_card(i, *p)
