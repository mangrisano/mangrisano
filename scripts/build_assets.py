#!/usr/bin/env python3
"""Generate dark & light terminal-green SVG assets for Michele Angrisano's GitHub profile README."""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

THEMES = {
    "dark": {
        "bg_start": "#070c09",
        "bg_end": "#0d1711",
        "surface": "#0b130e",
        "surface_alt": "#101e16",
        "border": "#1b3b28",
        "border_bright": "#27593c",
        "text_primary": "#e4ffe9",
        "text_secondary": "#7fbf96",
        "text_muted": "#4d8562",
        "accent": "#33ff66",
        "accent_soft": "#22c55e",
        "accent_dim": "#15803d",
        "pill_bg": "#112419",
        "pill_border": "#1f4730",
        "pill_text": "#6ee79c",
        "pill_accent_text": "#33ff66",
        "scanline": "#33ff66",
        "scanline_opacity": "0.035",
        "glow_opacity": "0.14",
        "dot_opacity": "0.22",
    },
    "light": {
        "bg_start": "#f3faf5",
        "bg_end": "#e6f4eb",
        "surface": "#f7fcf9",
        "surface_alt": "#edf7f1",
        "border": "#b8dec6",
        "border_bright": "#8bc9a3",
        "text_primary": "#0c2416",
        "text_secondary": "#2b5c3f",
        "text_muted": "#4f8063",
        "accent": "#0d8a3e",
        "accent_soft": "#16a34a",
        "accent_dim": "#0a6b30",
        "pill_bg": "#e4f4ea",
        "pill_border": "#b4dec4",
        "pill_text": "#166534",
        "pill_accent_text": "#0a5c2a",
        "scanline": "#0d8a3e",
        "scanline_opacity": "0.025",
        "glow_opacity": "0.10",
        "dot_opacity": "0.20",
    },
}


def typewriter_tspans(text: str, start_delay: float, char_step: float = 0.042) -> str:
    parts = []
    for idx, ch in enumerate(text):
        delay = start_delay + idx * char_step
        safe = "\u00a0" if ch == " " else escape(ch)
        parts.append(f'<tspan class="ch" style="animation-delay:{delay:.3f}s">{safe}</tspan>')
    return "".join(parts)


def build_header(mode: str) -> str:
    t = THEMES[mode]
    lines = [
        "> Passwordless MFA · FIDO2 · X.509 · eIDAS",
        "> Python · C++ · Go · TypeScript",
        "> Namirial SafeAccess & Namirial Sign",
    ]
    cycle = 10.5
    slot = cycle / len(lines)
    role_els = []
    for i, line in enumerate(lines):
        delay = i * slot
        cls = "role r0" if i == 0 else "role"
        spans = typewriter_tspans(line, delay, char_step=0.042)
        role_els.append(
            f'<text class="{cls}" style="animation-delay:{delay:.2f}s" x="72" y="218">'
            f'{spans}<tspan class="cur" style="animation-delay:{delay:.2f}s"> █</tspan></text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" role="img" aria-label="Michele Angrisano — Software Engineer at Namirial, PKI, Authentication and Digital Trust">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t['bg_start']}"/>
    <stop offset="1" stop-color="{t['bg_end']}"/>
  </linearGradient>
  <linearGradient id="rule" x1="0" x2="1">
    <stop offset="0" stop-color="{t['accent']}"/>
    <stop offset="1" stop-color="{t['accent_dim']}" stop-opacity="0.25"/>
  </linearGradient>
  <linearGradient id="glint" x1="0" x2="1">
    <stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/>
    <stop offset="0.5" stop-color="{t['text_primary']}" stop-opacity="0.9"/>
    <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.88" cy="0.22" r="0.55">
    <stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['glow_opacity']}"/>
    <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="dotfade" x1="0" x2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset="0.55" stop-color="#fff" stop-opacity="1"/>
  </linearGradient>
  <mask id="dotmask"><rect x="620" y="0" width="580" height="300" fill="url(#dotfade)"/></mask>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.15" fill="{t['accent']}"/>
  </pattern>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="1" fill="{t['scanline']}" fill-opacity="{t['scanline_opacity']}"/>
  </pattern>
  <clipPath id="clip"><rect x="1" y="1" width="1198" height="298" rx="16"/></clipPath>
  <clipPath id="ruleclip"><rect x="72" y="244" width="240" height="2.5" rx="1.25"/></clipPath>
</defs>
<style>
  .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace}}
  .sans{{font-family:system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
  .status{{font-size:12px;fill:{t['text_muted']};letter-spacing:1.2px}}
  .name{{font-size:56px;font-weight:700;fill:{t['text_primary']};letter-spacing:-1.4px}}
  .sub{{font-size:20px;fill:{t['text_secondary']};letter-spacing:-0.1px}}
  .role{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:18px;fill:{t['accent']};opacity:0;animation:role {cycle:.1f}s infinite}}
  .ch{{opacity:0;animation:ch {cycle:.1f}s infinite}}
  .cur{{opacity:0;animation:cur {cycle:.1f}s infinite}}
  .wm{{font-size:11px;fill:{t['accent']};opacity:0.14;letter-spacing:1px}}
  .pulse{{animation:pulse 3s ease-in-out infinite}}
  .glint{{animation:glint 3.8s ease-in-out infinite}}
  @keyframes role{{0%{{opacity:0}}1.5%,30%{{opacity:1}}33.3%,100%{{opacity:0}}}}
  @keyframes ch{{0%{{opacity:0}}0.4%,100%{{opacity:1}}}}
  @keyframes cur{{0%,14%{{opacity:0}}14.01%,19%{{opacity:1}}19.01%,24%{{opacity:0}}24.01%,29%{{opacity:1}}29.01%,100%{{opacity:0}}}}
  @keyframes pulse{{0%,100%{{opacity:0.35}}50%{{opacity:1}}}}
  @keyframes glint{{0%{{transform:translateX(-90px)}}65%,100%{{transform:translateX(270px)}}}}
  @media (prefers-reduced-motion:reduce){{.role,.ch,.cur,.pulse,.glint{{animation:none}}.ch{{opacity:1}}.r0{{opacity:1}}}}
</style>
<g clip-path="url(#clip)">
  <rect width="1200" height="300" fill="url(#bg)"/>
  <rect width="1200" height="300" fill="url(#glow)"/>
  <g mask="url(#dotmask)"><rect x="620" y="0" width="580" height="300" fill="url(#dots)" opacity="{t['dot_opacity']}"/></g>
  <rect width="1200" height="300" fill="url(#scan)"/>
  <rect x="0" y="0" width="1200" height="2.5" fill="url(#rule)"/>

  <!-- Minimal CRT status line -->
  <circle class="pulse" cx="78" cy="48" r="4" fill="{t['accent']}"/>
  <text class="mono status" x="92" y="52">TTY0 · NAPOLI, IT · TLS 1.3 · VERIFIED</text>

  <!-- Subtle X.509 cryptographic watermark on the right -->
  <text class="mono wm" x="858" y="88">-----BEGIN CERTIFICATE-----</text>
  <text class="mono wm" x="858" y="108">MIIBIjANBgkqhkiG9w0BAQEFAAOC</text>
  <text class="mono wm" x="858" y="128">AQ8AMIIBCgKCAQEA7vR4mK9xP2nL</text>
  <text class="mono wm" x="858" y="148">9dF2cQ8wX1mN6zK4vB7tJ3hG5yS0</text>
  <text class="mono wm" x="858" y="168">pL8qR2wE6nT1uV4xZ9cM3bN7kW5j</text>
  <text class="mono wm" x="858" y="188">aH4fD2gS9jK1lP6oI8uY3tR5eW2q</text>
  <text class="mono wm" x="858" y="208">-----END CERTIFICATE-----</text>

  <!-- Main typography -->
  <text class="sans name" x="72" y="128">Michele Angrisano</text>
  <text class="sans sub" x="72" y="168">Software Engineer @ Namirial — PKI, Authentication &amp; Digital Trust</text>

  {''.join(role_els)}

  <rect x="72" y="244" width="240" height="2.5" rx="1.25" fill="url(#rule)"/>
  <g clip-path="url(#ruleclip)"><rect class="glint" x="72" y="243" width="80" height="5" fill="url(#glint)"/></g>
</g>
<rect x="1" y="1" width="1198" height="298" rx="16" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
</svg>
'''


def build_cert_card(mode: str) -> str:
    t = THEMES[mode]
    rows = [
        ("Subject", "CN=Michele Angrisano, L=Napoli, C=IT"),
        ("Organization", "Namirial (2022–present)"),
        ("Products", "Namirial SafeAccess · Namirial Sign"),
        ("Stack", "Python · C++ · Go · TypeScript"),
        ("Domain", "PKI · FIDO2 · X.509 · TLS · eIDAS · CA"),
        ("Languages", "Italian (native) · English (professional)"),
    ]
    lines_svg = []
    lines_svg.append(
        f'<text class="l" x="32" y="88" xml:space="preserve">'
        f'<tspan fill="{t["accent"]}">Certificate:</tspan></text>'
    )
    for idx, (k, v) in enumerate(rows):
        y = 116 + idx * 27
        key_padded = f"{k + ':':<14}"
        lines_svg.append(
            f'<text class="l" x="32" y="{y}" xml:space="preserve">'
            f'    <tspan fill="{t["text_muted"]}">{escape(key_padded)}</tspan>'
            f'<tspan fill="{t["text_primary"]}">{escape(v)}</tspan></text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 282" width="820" height="282" role="img" aria-label="X.509 profile card for Michele Angrisano: Namirial SafeAccess and Namirial Sign, Python, C++, Go, TypeScript, PKI, FIDO2, X.509, TLS, eIDAS, CA">
<defs>
  <linearGradient id="bar" x1="0" x2="1">
    <stop offset="0" stop-color="{t['accent']}"/>
    <stop offset="1" stop-color="{t['accent_dim']}" stop-opacity="0.35"/>
  </linearGradient>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="1" fill="{t['scanline']}" fill-opacity="{t['scanline_opacity']}"/>
  </pattern>
  <clipPath id="clip"><rect x="1" y="1" width="818" height="280" rx="14"/></clipPath>
</defs>
<style>
  .l{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:15px}}
  .chrome{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:12px;fill:{t['text_muted']}}}
  .badge{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:11px;font-weight:600;fill:{t['accent']};letter-spacing:0.8px}}
</style>
<g clip-path="url(#clip)">
  <rect width="820" height="282" fill="{t['surface']}"/>
  <rect width="820" height="282" fill="url(#scan)"/>
  <rect x="0" y="0" width="820" height="2.5" fill="url(#bar)"/>
  <rect x="0" y="2.5" width="820" height="42" fill="{t['surface_alt']}"/>
  <line x1="0" y1="44.5" x2="820" y2="44.5" stroke="{t['border']}" stroke-width="1"/>
  <text class="chrome" x="24" y="28">$ openssl x509 -in michele.pem -noout -text</text>
  <rect x="708" y="13" width="88" height="22" rx="4" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
  <text class="badge" x="752" y="27.5" text-anchor="middle">VERIFIED</text>
  {''.join(lines_svg)}
</g>
<rect x="1" y="1" width="818" height="280" rx="14" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
</svg>
'''


def build_trust_chain(mode: str) -> str:
    t = THEMES[mode]
    nodes = [
        {
            "step": "ROOT · 01",
            "title": "Authentication & MFA",
            "org": "Namirial SafeAccess",
            "line1": "Passwordless FIDO2 & PKI login",
            "line2": "for enterprise workstations & web.",
            "stack": "Python · C++/Node · TypeScript",
        },
        {
            "step": "INTERMEDIATE · 02",
            "title": "Digital Signatures",
            "org": "Namirial Sign (eIDAS)",
            "line1": "Remote signing, CA infrastructure,",
            "line2": "and enterprise REST/SOAP APIs.",
            "stack": "Python · FastAPI · X.509 · CA",
        },
        {
            "step": "LEAF · 03",
            "title": "Security & TLS Tooling",
            "org": "Open Source",
            "line1": "PAdES signing, TLS inspection,",
            "line2": "monitoring, CVE tracking & CLIs.",
            "stack": "TypeScript · Python · C++20 · Go",
        },
    ]

    card_w = 356
    card_h = 186
    gap = 66
    y0 = 14
    xs = [0, card_w + gap, (card_w + gap) * 2]

    cards_svg = []
    for i, node in enumerate(nodes):
        x = xs[i]
        delay = i * 0.16
        cards_svg.append(
            f'<g class="node" style="animation-delay:{delay:.2f}s">'
            f'<rect x="{x + 1}" y="{y0 + 1}" width="{card_w - 2}" height="{card_h - 2}" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>'
            f'<rect x="{x + 1}" y="{y0 + 1}" width="{card_w - 2}" height="3" rx="1.5" fill="url(#bar)"/>'
            f'<text class="mono step" x="{x + 22}" y="{y0 + 30}">{escape(node["step"])}</text>'
            f'<text class="sans title" x="{x + 22}" y="{y0 + 60}">{escape(node["title"])}</text>'
            f'<text class="mono org" x="{x + 22}" y="{y0 + 82}">{escape(node["org"])}</text>'
            f'<text class="sans desc" x="{x + 22}" y="{y0 + 112}">{escape(node["line1"])}</text>'
            f'<text class="sans desc" x="{x + 22}" y="{y0 + 132}">{escape(node["line2"])}</text>'
            f'<line x1="{x + 22}" y1="{y0 + 150}" x2="{x + card_w - 22}" y2="{y0 + 150}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text class="mono stack" x="{x + 22}" y="{y0 + 170}">{escape(node["stack"])}</text>'
            f'</g>'
        )

    # Connectors between nodes (trust chain links)
    cy = y0 + card_h // 2
    links_svg = []
    for idx in range(2):
        x1 = xs[idx] + card_w + 6
        x2 = xs[idx + 1] - 8
        xm = (x1 + x2) / 2
        links_svg.append(
            f'<line x1="{x1}" y1="{cy}" x2="{x2}" y2="{cy}" stroke="{t["border_bright"]}" stroke-width="1.5" stroke-dasharray="4 4"/>'
            f'<path d="M{x2 - 6} {cy - 5} L{x2} {cy} L{x2 - 6} {cy + 5}" fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle class="sig" style="animation-delay:{idx * 1.4:.1f}s" cx="{xm:.1f}" cy="{cy}" r="3" fill="{t["accent"]}"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 214" width="1200" height="214" role="img" aria-label="Trust chain of engineering focus: 01 Authentication and MFA at Namirial SafeAccess, 02 Digital Signatures at Namirial Sign, 03 Security and TLS Tooling in Open Source">
<defs>
  <linearGradient id="bar" x1="0" x2="1">
    <stop offset="0" stop-color="{t['accent']}"/>
    <stop offset="1" stop-color="{t['accent_dim']}" stop-opacity="0.2"/>
  </linearGradient>
</defs>
<style>
  .sans{{font-family:system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
  .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace}}
  .step{{font-size:11px;fill:{t['text_muted']};letter-spacing:1.2px}}
  .title{{font-size:21px;font-weight:700;fill:{t['text_primary']};letter-spacing:-0.3px}}
  .org{{font-size:12.5px;fill:{t['accent']}}}
  .desc{{font-size:13.5px;fill:{t['text_secondary']}}}
  .stack{{font-size:11.5px;fill:{t['text_muted']}}}
  .node{{opacity:1}}
  .sig{{opacity:0.25;animation:sig 2.8s ease-in-out infinite}}
  @keyframes sig{{0%,100%{{opacity:0.2}}50%{{opacity:1}}}}
  @media (prefers-reduced-motion:reduce){{.sig{{animation:none;opacity:1}}}}
</style>
{''.join(links_svg)}
{''.join(cards_svg)}
</svg>
'''


PROJECTS = [
    {
        "slug": "node-pades",
        "num": "01",
        "name": "node-pades",
        "line1": "Zero-dependency PAdES (B-B to B-LTA) & PDF/A-safe",
        "line2": "PDF signing library with async signers & verification.",
        "tags": ["TYPESCRIPT", "PADES / EIDAS"],
    },
    {
        "slug": "eidas-csc",
        "num": "02",
        "name": "eidas-csc",
        "line1": "Zero-dependency CSC API v2 client for Node.js with",
        "line2": "QTSP remote signing & optional node-pades adapter.",
        "tags": ["TYPESCRIPT", "CSC V2 / EIDAS"],
    },
    {
        "slug": "certinspect",
        "num": "03",
        "name": "certinspect",
        "line1": "X.509/TLS certificate inspector: expiry, trust chain,",
        "line2": "OCSP/CRL revocation, weak crypto & Prometheus output.",
        "tags": ["PYTHON", "PKI / TLS"],
    },
    {
        "slug": "certminder",
        "num": "04",
        "name": "certminder",
        "line1": "Continuous TLS certificate monitor & alerter built on",
        "line2": "certinspect — scheduled checks, dedup & Slack/email.",
        "tags": ["PYTHON", "MONITORING"],
    },
    {
        "slug": "cvewatcher",
        "num": "05",
        "name": "cvewatcher",
        "line1": "Self-hosted NIST NVD vulnerability tracker matching",
        "line2": "software inventory against CVEs, with web dashboard.",
        "tags": ["PYTHON", "FASTAPI"],
    },
    {
        "slug": "jpick",
        "num": "06",
        "name": "jpick",
        "line1": "Minimal, jq-like JSON query CLI written in C++20.",
        "line2": "Focused, fast, and built for everyday pipelines.",
        "tags": ["C++20", "CLI"],
    },
    {
        "slug": "gaze",
        "num": "07",
        "name": "gaze",
        "line1": "Lightweight file-watcher CLI that re-runs commands",
        "line2": "whenever watched files change, like entr / watchexec.",
        "tags": ["GO", "CLI"],
    },
    {
        "slug": "hobble",
        "num": "08",
        "name": "hobble",
        "line1": "Fault-injection reverse proxy CLI: inject latency,",
        "line2": "HTTP errors, and dropped connections for testing.",
        "tags": ["GO", "RESILIENCE"],
    },
]


def build_project_card(proj: dict, mode: str) -> str:
    t = THEMES[mode]
    pills = []
    x = 28
    for idx, tag in enumerate(proj["tags"]):
        w = max(56, len(tag) * 8 + 22)
        color = t["pill_accent_text"] if idx == 0 else t["pill_text"]
        pills.append(
            f'<rect x="{x}" y="132" width="{w}" height="24" rx="5" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
            f'<text class="tag" x="{x + w / 2:.1f}" y="148" text-anchor="middle" fill="{color}">{escape(tag)}</text>'
        )
        x += w + 8

    aria = f"{proj['name']}: {proj['line1']} {proj['line2']}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 180" width="580" height="180" role="img" aria-label="{escape(aria)}">
<defs>
  <linearGradient id="bar" x1="0" x2="1">
    <stop offset="0" stop-color="{t['accent']}"/>
    <stop offset="1" stop-color="{t['accent_dim']}" stop-opacity="0.15"/>
  </linearGradient>
  <radialGradient id="glow" cx="1" cy="0" r="0.85">
    <stop offset="0" stop-color="{t['accent']}" stop-opacity="{t['glow_opacity']}"/>
    <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="1" fill="{t['scanline']}" fill-opacity="{t['scanline_opacity']}"/>
  </pattern>
  <clipPath id="clip"><rect x="1" y="1" width="578" height="178" rx="14"/></clipPath>
</defs>
<style>
  .sans{{font-family:system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
  .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace}}
  .num{{font-size:12px;fill:{t['text_muted']};letter-spacing:1px}}
  .name{{font-size:24px;font-weight:700;fill:{t['text_primary']};letter-spacing:-0.4px}}
  .desc{{font-size:14.5px;fill:{t['text_secondary']}}}
  .tag{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:11px;font-weight:600;letter-spacing:0.6px}}
  .arrow{{fill:none;stroke:{t['accent']};stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
</style>
<g clip-path="url(#clip)">
  <rect width="580" height="180" fill="{t['surface']}"/>
  <rect width="580" height="180" fill="url(#glow)"/>
  <rect width="580" height="180" fill="url(#scan)"/>
  <rect x="0" y="0" width="580" height="2.5" fill="url(#bar)"/>
</g>
<rect x="1" y="1" width="578" height="178" rx="14" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
<text class="mono num" x="28" y="34">{proj['num']}</text>
<text class="sans name" x="28" y="70">{escape(proj['name'])}</text>
<text class="sans desc" x="28" y="96">{escape(proj['line1'])}</text>
<text class="sans desc" x="28" y="116">{escape(proj['line2'])}</text>
{''.join(pills)}
<path class="arrow" d="M538 34 L552 20 M541 20 H552 V31"/>
</svg>
'''


def build_footer(mode: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 72" width="1200" height="72" role="img" aria-label="Open to talking PKI, authentication, digital trust, security tooling and backend systems">
<defs>
  <linearGradient id="bar" x1="0" x2="1">
    <stop offset="0" stop-color="{t['accent']}" stop-opacity="0.6"/>
    <stop offset="1" stop-color="{t['accent_dim']}" stop-opacity="0.1"/>
  </linearGradient>
  <clipPath id="clip"><rect x="1" y="1" width="1198" height="70" rx="12"/></clipPath>
</defs>
<style>
  .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:15px}}
  .blink{{animation:blink 1.2s steps(1) infinite}}
  @keyframes blink{{0%,50%{{opacity:1}}50.01%,100%{{opacity:0}}}}
  @media (prefers-reduced-motion:reduce){{.blink{{animation:none}}}}
</style>
<g clip-path="url(#clip)">
  <rect width="1200" height="72" fill="{t['surface']}"/>
  <rect x="0" y="0" width="1200" height="2" fill="url(#bar)"/>
  <text class="mono" x="32" y="42" xml:space="preserve"><tspan fill="{t['accent']}">$</tspan> <tspan fill="{t['text_secondary']}">echo "Open to talking PKI, authentication, digital trust &amp; backend systems"</tspan><tspan class="blink" fill="{t['accent']}"> █</tspan></text>
</g>
<rect x="1" y="1" width="1198" height="70" rx="12" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        (ASSETS / f"header-{mode}.svg").write_text(build_header(mode), encoding="utf-8")
        (ASSETS / f"cert-{mode}.svg").write_text(build_cert_card(mode), encoding="utf-8")
        (ASSETS / f"chain-{mode}.svg").write_text(build_trust_chain(mode), encoding="utf-8")
        (ASSETS / f"footer-{mode}.svg").write_text(build_footer(mode), encoding="utf-8")
        for proj in PROJECTS:
            (ASSETS / f"card-{proj['slug']}-{mode}.svg").write_text(
                build_project_card(proj, mode), encoding="utf-8"
            )
    print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
