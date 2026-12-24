import base64
import html
import json
import os
import urllib.request
from collections import Counter
from pathlib import Path

USER = os.environ.get("GH_USER", "emrullah-enis-ctnky")
TOKEN = os.environ.get("GH_TOKEN", "")


def req_json(url: str, payload: dict | None = None):
    headers = {
        "User-Agent": "terminal-profile-suite",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(
        url,
        data=data,
        headers=headers,
        method="POST" if payload is not None else "GET",
    )
    with urllib.request.urlopen(request, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def detect_mime(raw: bytes) -> str:
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if raw.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        return "image/webp"
    return "image/png"


def term_frame(width: int, height: int, title: str, cmd: str, body: str, footer_cmd: str = "") -> str:
    esc_title = html.escape(title)
    esc_cmd = html.escape(cmd)
    if footer_cmd:
        footer = (
            f'<text class="mono" x="24" y="{height - 20}">'
            f'<tspan fill="#58a6ff">~</tspan><tspan fill="#d2a8ff"> ❯ </tspan>'
            f'<tspan class="dim">{html.escape(footer_cmd)}</tspan>'
            f'<tspan class="cur">█</tspan></text>'
        )
    else:
        footer = (
            f'<text class="mono" x="24" y="{height - 20}">'
            f'<tspan fill="#58a6ff">~</tspan><tspan fill="#d2a8ff"> ❯ </tspan>'
            f'<tspan class="cur">█</tspan></text>'
        )

    # KDE Breeze Dark sağ üst pencere tuşları (minimize, maximize, close)
    btn_min_x = width - 78
    btn_max_x = width - 52
    btn_cls_x = width - 26

    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {width} {height}" width="100%" role="img" aria-label="{esc_title}">
  <defs>
    <clipPath id="profileClip">
      <circle cx="138" cy="224" r="94"/>
    </clipPath>
    <radialGradient id="avatarBg" cx="50%" cy="45%" r="55%">
      <stop offset="0%" stop-color="#123859"/>
      <stop offset="68%" stop-color="#081a2d"/>
      <stop offset="100%" stop-color="#040b14"/>
    </radialGradient>
    <linearGradient id="beskar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#334155"/>
      <stop offset="20%" stop-color="#94a3b8"/>
      <stop offset="38%" stop-color="#475569"/>
      <stop offset="56%" stop-color="#bae6fd"/>
      <stop offset="76%" stop-color="#334155"/>
      <stop offset="92%" stop-color="#7dd3fc"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
    <linearGradient id="crestGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#334155"/>
      <stop offset="45%" stop-color="#e0f2fe"/>
      <stop offset="75%" stop-color="#64748b"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
    <linearGradient id="cheekL" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1e293b"/>
      <stop offset="55%" stop-color="#64748b"/>
      <stop offset="100%" stop-color="#bae6fd"/>
    </linearGradient>
    <linearGradient id="cheekR" x1="1" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1e293b"/>
      <stop offset="55%" stop-color="#64748b"/>
      <stop offset="100%" stop-color="#bae6fd"/>
    </linearGradient>
    <linearGradient id="visorShine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#020408"/>
      <stop offset="62%" stop-color="#05080f"/>
      <stop offset="78%" stop-color="#1e293b"/>
      <stop offset="100%" stop-color="#020408"/>
    </linearGradient>
  </defs>
  <style>
    .win {{ fill: #14181c; stroke: #31363b; stroke-width: 1.5; }}
    .bar {{ fill: #232629; }}
    .title {{ fill: #eff0f1; font: 500 12.5px "Noto Sans", "JetBrains Mono", ui-sans-serif, system-ui, sans-serif; opacity: 0.88; }}
    .kde-icon {{ stroke: #eff0f1; stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; fill: none; opacity: 0.78; }}
    .kde-close-bg {{ fill: #31363b; opacity: 0.55; }}
    .mono {{ font: 400 13.5px "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #e6edf3; }}
    .bold {{ font: 700 13.5px "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #e6edf3; }}
    .k {{ fill: #00e5a3; font-weight: 700; }}
    .k2 {{ fill: #3daee9; font-weight: 700; }}
    .k3 {{ fill: #d2a8ff; font-weight: 700; }}
    .dim {{ fill: #8b949e; }}
    .ok {{ fill: #3fb950; font-weight: 700; }}
    .warn {{ fill: #d29922; font-weight: 700; }}
    .red {{ fill: #da4453; font-weight: 700; }}
    .tree {{ fill: #484f58; }}
    .cur {{ fill: #e6edf3; animation: b 1.1s steps(1) infinite; }}
    @keyframes b {{ 50% {{ opacity: 0; }} }}
  </style>

  <!-- KDE Breeze Dark pencere gövdesi -->
  <rect class="win" x="1" y="1" width="{width - 2}" height="{height - 2}" rx="6"/>
  <path class="bar" d="M7 1H{width - 7}A6 6 0 0 1 {width - 1} 7V34H1V7A6 6 0 0 1 7 1Z"/>
  <line x1="1" y1="34" x2="{width - 1}" y2="34" stroke="#3daee9" stroke-width="1" opacity="0.35"/>

  <!-- Sol üst: Konsole / terminal ikonu -->
  <g transform="translate(14, 10)">
    <rect x="0" y="0" width="16" height="14" rx="2" fill="#1b1e20" stroke="#7f8c8d" stroke-width="1.1"/>
    <polyline points="3.5,4.5 6.5,7 3.5,9.5" fill="none" stroke="#3daee9" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
    <line x1="8.5" y1="9.5" x2="12" y2="9.5" stroke="#eff0f1" stroke-width="1.2" stroke-linecap="round"/>
  </g>

  <!-- Orta: Pencere başlığı -->
  <text class="title" x="{width // 2}" y="22" text-anchor="middle">{esc_title}</text>

  <!-- Sağ üst: KDE Breeze pencere kontrol tuşları (küçült, büyüt, kapat) -->
  <g>
    <!-- Minimize (V / chevron veya düz çizgi — Breeze tarzı aşağı chevron) -->
    <polyline class="kde-icon" points="{btn_min_x - 4.5},15.5 {btn_min_x},20 {btn_min_x + 4.5},15.5"/>
    <!-- Maximize (yukarı chevron / kare — Breeze tarzı yukarı chevron) -->
    <polyline class="kde-icon" points="{btn_max_x - 4.5},19.5 {btn_max_x},15 {btn_max_x + 4.5},19.5"/>
    <!-- Close (yuvarlak hafif zemin + X) -->
    <circle class="kde-close-bg" cx="{btn_cls_x}" cy="17.5" r="8"/>
    <line class="kde-icon" x1="{btn_cls_x - 3.5}" y1="14" x2="{btn_cls_x + 3.5}" y2="21"/>
    <line class="kde-icon" x1="{btn_cls_x + 3.5}" y1="14" x2="{btn_cls_x - 3.5}" y2="21"/>
  </g>

  <text class="mono" x="24" y="66"><tspan fill="#3daee9">~</tspan><tspan fill="#d2a8ff"> ❯ </tspan><tspan class="bold">{esc_cmd}</tspan></text>
  {body}
  {footer}
</svg>
"""


def helmet_svg() -> str:
    return """<g transform="translate(34, 116)">
  <circle cx="104" cy="108" r="96" fill="url(#avatarBg)" stroke="#2b4257" stroke-width="2"/>
  <rect x="36" y="84" width="12" height="58" rx="3" fill="url(#crestGrad)" stroke="#0f172a" stroke-width="1.2"/>
  <rect x="160" y="84" width="12" height="58" rx="3" fill="url(#crestGrad)" stroke="#0f172a" stroke-width="1.2"/>
  <rect x="41" y="138" width="6" height="24" rx="2" fill="#475569"/>
  <rect x="161" y="138" width="6" height="24" rx="2" fill="#475569"/>
  <path d="M46 96 C46 44, 72 26, 104 26 C136 26, 162 44, 162 96 L158 164 C157 174, 149 180, 138 182 L117 185 L114 114 L94 114 L91 185 L70 182 C59 180, 51 174, 50 164 Z"
        fill="url(#beskar)" stroke="#0f172a" stroke-width="1.8"/>
  <path d="M42 84 L166 84 L164 97 L44 97 Z" fill="url(#beskar)" stroke="#0f172a" stroke-width="1.4"/>
  <path d="M94 22 C94 18, 114 18, 114 22 L113 84 C113 88, 95 88, 95 84 Z"
        fill="url(#crestGrad)" stroke="#0f172a" stroke-width="1.4"/>
  <path d="M51 112 C69 124, 83 148, 90 184 L70 182 C58 179, 51 172, 50 162 Z"
        fill="url(#cheekL)" opacity="0.88" stroke="#1e293b" stroke-width="1"/>
  <path d="M157 112 C139 124, 125 148, 118 184 L138 182 C150 179, 157 172, 158 162 Z"
        fill="url(#cheekR)" opacity="0.88" stroke="#1e293b" stroke-width="1"/>
  <path d="M46 97 L162 97 L157 110 C140 113, 124 114, 117 116 L114 185 L94 185 L91 116 C84 114, 68 113, 51 110 Z"
        fill="url(#visorShine)" stroke="#0f172a" stroke-width="1.4"/>
</g>"""


def profile_avatar_svg(icon_path: Path) -> str:
    if not icon_path.is_file():
        print(f"[WARN] {icon_path} not found, falling back to vector helmet.")
        return helmet_svg()

    raw = icon_path.read_bytes()
    mime = detect_mime(raw)
    b64 = base64.b64encode(raw).decode("ascii")
    data_uri = f"data:{mime};base64,{b64}"
    print(f"[OK] Embedded {icon_path} ({mime}, {len(raw)} bytes)")

    return f"""<g>
  <circle cx="138" cy="224" r="97" fill="#081a2d" stroke="#2b4257" stroke-width="2.5"/>
  <image href="{data_uri}" xlink:href="{data_uri}" x="44" y="130" width="188" height="188" preserveAspectRatio="xMidYMid slice" clip-path="url(#profileClip)"/>
  <circle cx="138" cy="224" r="94" fill="none" stroke="#31363b" stroke-width="1.5"/>
</g>"""


def main():
    out = Path("assets")
    out.mkdir(exist_ok=True)

    user = req_json(f"https://api.github.com/users/{USER}")
    repos = req_json(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed")
    repo_list = repos if isinstance(repos, list) else []

    public_repos = user.get("public_repos", len(repo_list))
    followers = user.get("followers", 0)
    stars = sum(r.get("stargazers_count", 0) for r in repo_list)
    excluded_repos = {USER.lower(), "profile-conf"}
    project_repos = [
        r for r in repo_list
        if r.get("name") and r["name"].lower() not in excluded_repos
    ]
    last_repo = project_repos[0]["name"][:24] if project_repos else "n/a"

    lang_counts = Counter(
        r["language"] for r in repo_list if r.get("language") and not r.get("fork")
    )
    top_langs = ", ".join(lang for lang, _ in lang_counts.most_common(5)) or "Kotlin, C++, Python, GDScript, Java"

    contribs = "n/a"
    if TOKEN:
        try:
            gql = req_json(
                "https://api.github.com/graphql",
                {
                    "query": "query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{totalContributions}}}}",
                    "variables": {"l": USER},
                },
            )
            contribs = str(
                gql["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
            )
        except Exception:
            contribs = "n/a"

    # 1) NEOFETCH TERMINAL
    neo_rows = [
        ("Name",      "Emrullah Enis Çetinkaya"),
        ("Education", "Computer Engineering @ Turkish-German University (TAÜ)"),
        ("OS",        "CachyOS · Debian · Windows"),
        ("Shell",     "fish · bash (KDE / GNOME)"),
        ("Org",       "Founder & Leader @ Software-Guardians"),
        ("YouTube",   "Content Creator @ Teknoloji Muhafızı"),
        ("GitHub",    f"{public_repos} public repos · ★ {stars} · {followers} followers"),
        ("Activity",  f"{contribs} contributions (1y) · latest: {last_repo}"),
    ]
    neo_body = (
        profile_avatar_svg(out / "profile_icon.png")
        + '<g transform="translate(270, 102)">'
        + f'<text class="bold" y="0"><tspan class="k">{html.escape(USER)}</tspan>@cachyos</text>'
        + '<text class="dim mono" y="18">----------------------------------------------------------</text>'
        + "".join(
            f'<text class="mono" y="{44 + i * 25}">'
            f'<tspan class="k">{html.escape(k)}: </tspan>{html.escape(v)}</text>'
            for i, (k, v) in enumerate(neo_rows)
        )
        + """<g transform="translate(0, 248)">
          <rect x="0" y="0" width="26" height="13" rx="2" fill="#232629"/>
          <rect x="28" y="0" width="26" height="13" rx="2" fill="#da4453"/>
          <rect x="56" y="0" width="26" height="13" rx="2" fill="#3fb950"/>
          <rect x="84" y="0" width="26" height="13" rx="2" fill="#d29922"/>
          <rect x="112" y="0" width="26" height="13" rx="2" fill="#3daee9"/>
          <rect x="140" y="0" width="26" height="13" rx="2" fill="#bc8cff"/>
          <rect x="168" y="0" width="26" height="13" rx="2" fill="#00e5a3"/>
          <rect x="196" y="0" width="26" height="13" rx="2" fill="#eff0f1"/>
        </g></g>"""
    )
    neo_svg = term_frame(960, 405, "enis@cachyos: ~ — Konsole", "neofetch", neo_body)

    # 2) ABOUT & PROJECTS TERMINAL
    about_lines = [
        ("EDUCATION", "Computer Engineering student at Turkish-German University (TAÜ)", "k2"),
        ("ANDROID  ", "Modern Android apps utilizing Kotlin, ViewBinding, MVVM & Hilt", "ok"),
        ("LEXIONA  ", "Creator of Lexiona — AI-driven English learning app (Google Play)", "k"),
        ("CVCRAFT  ", "Creator of CVCraft — AI-powered CV & resume builder (Google Play)", "k"),
        ("BACKEND  ", "Backend architectures & automations, including n8n Telegram bots", "warn"),
        ("GAMEDEV  ", "Game Developer crafting experiences with Godot Engine (GDScript)", "k3"),
        ("NATIVE   ", "Experienced in C++ and Qt Framework desktop/native development", "red"),
        ("OS / ENV ", "CachyOS & Debian (KDE/GNOME, Fish) + Windows dual-boot", "k"),
        ("COMMUNITY", "Founder @ Software-Guardians · YouTube Creator @ Teknoloji Muhafızı", "k2"),
    ]
    about_body = '<g transform="translate(24, 102)">' + "".join(
        f'<text class="mono" y="{i * 27}">'
        f'<tspan class="{cls}" xml:space="preserve">[{html.escape(tag)}] </tspan>'
        f'<tspan>{html.escape(desc)}</tspan></text>'
        for i, (tag, desc, cls) in enumerate(about_lines)
    ) + "</g>"
    about_svg = term_frame(
        960,
        385,
        "enis@cachyos: ~/profile — Konsole",
        "cat ~/about.md",
        about_body,
        'echo "Transforming ideas into reality with code."',
    )

    # 3) TECH ARSENAL TREE TERMINAL
    tree_rows = [
        '<tspan class="k2">~/tech-arsenal</tspan>',
        '<tspan class="tree">├── </tspan><tspan class="k">languages/</tspan>',
        '<tspan class="tree">│   ├── </tspan><tspan class="bold">Kotlin</tspan><tspan class="dim">      MVVM &amp; Hilt Architecture</tspan>',
        '<tspan class="tree">│   ├── </tspan><tspan class="bold">C++</tspan><tspan class="dim">         High-Performance Applications</tspan>',
        '<tspan class="tree">│   ├── </tspan><tspan class="bold">Python</tspan><tspan class="dim">      AI &amp; n8n Automation</tspan>',
        '<tspan class="tree">│   ├── </tspan><tspan class="bold">Java</tspan><tspan class="dim">        Enterprise Solutions</tspan>',
        '<tspan class="tree">│   └── </tspan><tspan class="bold">GDScript</tspan><tspan class="dim">    Godot Engine Game Development</tspan>',
        '<tspan class="tree">├── </tspan><tspan class="k">frameworks-and-tools/</tspan>',
        '<tspan class="tree">│   └── </tspan><tspan>Android Studio · Qt Framework · IntelliJ IDEA · Git · Bash</tspan>',
        '<tspan class="tree">└── </tspan><tspan class="k">operating-systems/</tspan>',
        '<tspan class="tree">    └── </tspan><tspan>CachyOS · Debian · Linux (KDE/GNOME, Fish) · Windows</tspan>',
    ]
    arsenal_body = (
        '<g transform="translate(24, 100)">'
        + "".join(
            f'<text class="mono" y="{i * 24}" xml:space="preserve">{row}</text>'
            for i, row in enumerate(tree_rows)
        )
        + f'<text class="mono dim" y="286">3 directories · GitHub top languages: {html.escape(top_langs)}</text>'
        + "</g>"
    )
    arsenal_svg = term_frame(
        960,
        435,
        "enis@cachyos: ~/tech-arsenal — Konsole",
        "tree -L 2 ~/tech-arsenal",
        arsenal_body,
    )

    (out / "term-neofetch.svg").write_text(neo_svg, encoding="utf-8")
    (out / "term-about.svg").write_text(about_svg, encoding="utf-8")
    (out / "term-arsenal.svg").write_text(arsenal_svg, encoding="utf-8")


if __name__ == "__main__":
    main()
