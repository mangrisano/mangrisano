#!/usr/bin/env python3
"""Generate dark & light Nordic Frost SVG assets for Michele Angrisano's GitHub profile README."""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

THEMES = {
    "dark": {
        "bg_start": "#141921",
        "bg_end": "#1a212c",
        "surface": "#171d26",
        "surface_alt": "#1d2530",
        "border": "#2b3545",
        "text_primary": "#eceff4",
        "text_secondary": "#a4b2c4",
        "text_muted": "#8595a8",
        "accent": "#88c0d0",
        "accent_dim": "#4c7a8a",
        "pill_bg": "#1b2833",
        "pill_border": "#2f4759",
        "pill_text": "#b2d4de",
        "pill_accent_text": "#88c0d0",
    },
    "light": {
        "bg_start": "#f9fbfc",
        "bg_end": "#eef3f6",
        "surface": "#fbfdfe",
        "surface_alt": "#f0f5f8",
        "border": "#d2dfe6",
        "text_primary": "#1b242c",
        "text_secondary": "#435763",
        "text_muted": "#4d626e",
        "accent": "#2b5d73",
        "accent_dim": "#1f4557",
        "pill_bg": "#ebf3f6",
        "pill_border": "#c3d8e2",
        "pill_text": "#2f5a6e",
        "pill_accent_text": "#224e61",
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
            f'<text class="{cls}" style="animation-delay:{delay:.2f}s" x="72" y="210">'
            f'{spans}<tspan class="cur" style="animation-delay:{delay:.2f}s"> █</tspan></text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 280" width="1200" height="280" role="img" aria-label="Michele Angrisano — Software Engineer at Namirial, PKI, Authentication and Digital Trust">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t['bg_start']}"/>
    <stop offset="1" stop-color="{t['bg_end']}"/>
  </linearGradient>
  <linearGradient id="rule" x1="0" x2="1">
    <stop offset="0" stop-color="{t['accent']}"/>
    <stop offset="1" stop-color="{t['accent_dim']}" stop-opacity="0.2"/>
  </linearGradient>
  <clipPath id="clip"><rect x="1" y="1" width="1198" height="278" rx="16"/></clipPath>
</defs>
<style>
  .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace}}
  .sans{{font-family:'Helvetica Neue',Helvetica,'Segoe UI',Arial,sans-serif}}
  .status{{font-size:12px;fill:{t['text_muted']};letter-spacing:1.2px}}
  .name{{font-size:54px;font-weight:700;fill:{t['text_primary']};letter-spacing:-1.2px}}
  .sub{{font-size:20px;fill:{t['text_secondary']};letter-spacing:-0.1px}}
  .role{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:18px;fill:{t['accent']};opacity:0;animation:role {cycle:.1f}s infinite}}
  .ch{{opacity:0;animation:ch {cycle:.1f}s infinite}}
  .cur{{opacity:0;animation:cur {cycle:.1f}s infinite}}
  @keyframes role{{0%{{opacity:0}}1.5%,30%{{opacity:1}}33.3%,100%{{opacity:0}}}}
  @keyframes ch{{0%{{opacity:0}}0.4%,100%{{opacity:1}}}}
  @keyframes cur{{0%,14%{{opacity:0}}14.01%,19%{{opacity:1}}19.01%,24%{{opacity:0}}24.01%,29%{{opacity:1}}29.01%,100%{{opacity:0}}}}
  @media (prefers-reduced-motion:reduce){{.role,.ch,.cur{{animation:none}}.ch{{opacity:1}}.r0{{opacity:1}}}}
</style>
<g clip-path="url(#clip)">
  <rect width="1200" height="280" fill="url(#bg)"/>
  <rect x="0" y="0" width="1200" height="2.5" fill="url(#rule)"/>

  <circle cx="78" cy="48" r="3.5" fill="{t['accent']}"/>
  <text class="mono status" x="92" y="52">TTY0 · NAPOLI, IT · TLS 1.3 · VERIFIED</text>

  <text class="sans name" x="72" y="124">Michele Angrisano</text>
  <text class="sans sub" x="72" y="164">Software Engineer @ Namirial — PKI, Authentication &amp; Digital Trust</text>

  {''.join(role_els)}

  <rect x="72" y="236" width="180" height="2" rx="1" fill="url(#rule)"/>
</g>
<rect x="1" y="1" width="1198" height="278" rx="16" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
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
    <stop offset="1" stop-color="{t['accent_dim']}" stop-opacity="0.25"/>
  </linearGradient>
  <clipPath id="clip"><rect x="1" y="1" width="818" height="280" rx="14"/></clipPath>
</defs>
<style>
  .l{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:15px}}
  .chrome{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:12px;fill:{t['text_muted']}}}
  .badge{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:11px;font-weight:600;fill:{t['accent']};letter-spacing:0.8px}}
</style>
<g clip-path="url(#clip)">
  <rect width="820" height="282" fill="{t['surface']}"/>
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


FEATURED_PROJECT = {
    "slug": "cvewatcher",
    "num": "01",
    "name": "cvewatcher",
    "line1": "Self-hosted vulnerability monitoring — track software assets or import CycloneDX/SPDX SBOMs, match against NIST NVD & OSV.dev,",
    "line2": "prioritize with CISA KEV & EPSS intelligence, triage findings, and run background alerting with a no-build web dashboard.",
    "tags": ["PYTHON", "HINOKI", "NVD / OSV", "SBOM · KEV · EPSS", "SELF-HOSTED"],
}

PROJECTS = [
    {
        "slug": "node-pades",
        "num": "02",
        "name": "node-pades",
        "line1": "Zero-dependency PAdES (B-B to B-LTA) & PDF/A-safe",
        "line2": "PDF signing library with async signers & verification.",
        "tags": ["TYPESCRIPT", "PADES / EIDAS"],
    },
    {
        "slug": "eidas-csc",
        "num": "03",
        "name": "eidas-csc",
        "line1": "Zero-dependency CSC API v2 client for Node.js with",
        "line2": "QTSP remote signing & optional node-pades adapter.",
        "tags": ["TYPESCRIPT", "CSC V2 / EIDAS"],
    },
    {
        "slug": "certinspect",
        "num": "04",
        "name": "certinspect",
        "line1": "X.509/TLS certificate inspector: expiry, trust chain,",
        "line2": "OCSP/CRL revocation, weak crypto & Prometheus output.",
        "tags": ["PYTHON", "PKI / TLS"],
    },
    {
        "slug": "certminder",
        "num": "05",
        "name": "certminder",
        "line1": "Continuous TLS certificate monitor & alerter built on",
        "line2": "certinspect — scheduled checks, dedup & Slack/email.",
        "tags": ["PYTHON", "MONITORING"],
    },
]


def build_featured_card(proj: dict, mode: str) -> str:
    t = THEMES[mode]
    pills = []
    x = 28
    for idx, tag in enumerate(proj["tags"]):
        w = max(56, len(tag) * 8 + 22)
        color = t["pill_accent_text"] if idx < 2 else t["pill_text"]
        pills.append(
            f'<rect x="{x}" y="136" width="{w}" height="24" rx="5" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
            f'<text class="tag" x="{x + w / 2:.1f}" y="152" text-anchor="middle" fill="{color}">{escape(tag)}</text>'
        )
        x += w + 8

    aria = f"{proj['name']}: {proj['line1']} {proj['line2']}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 186" width="1180" height="186" role="img" aria-label="{escape(aria)}">
<defs>
  <linearGradient id="bar" x1="0" x2="1">
    <stop offset="0" stop-color="{t['accent']}"/>
    <stop offset="1" stop-color="{t['accent_dim']}" stop-opacity="0.2"/>
  </linearGradient>
  <clipPath id="clip"><rect x="1" y="1" width="1178" height="184" rx="14"/></clipPath>
</defs>
<style>
  .sans{{font-family:'Helvetica Neue',Helvetica,'Segoe UI',Arial,sans-serif}}
  .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace}}
  .num{{font-size:12px;fill:{t['text_muted']};letter-spacing:1px}}
  .name{{font-size:26px;font-weight:700;fill:{t['text_primary']};letter-spacing:-0.4px}}
  .desc{{font-size:14.5px;fill:{t['text_secondary']}}}
  .tag{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:11px;font-weight:600;letter-spacing:0.6px}}
  .arrow{{fill:none;stroke:{t['accent']};stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
</style>
<g clip-path="url(#clip)">
  <rect width="1180" height="186" fill="{t['surface']}"/>
  <rect x="0" y="0" width="1180" height="2.5" fill="url(#bar)"/>
</g>
<rect x="1" y="1" width="1178" height="184" rx="14" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
<text class="mono num" x="28" y="34"><tspan fill="{t['accent']}">FEATURED</tspan> · {proj['num']}</text>
<text class="sans name" x="28" y="72">{escape(proj['name'])}</text>
<text class="sans desc" x="28" y="98">{escape(proj['line1'])}</text>
<text class="sans desc" x="28" y="118">{escape(proj['line2'])}</text>
{''.join(pills)}
<path class="arrow" d="M1138 34 L1152 20 M1141 20 H1152 V31"/>
</svg>
'''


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
  <clipPath id="clip"><rect x="1" y="1" width="578" height="178" rx="14"/></clipPath>
</defs>
<style>
  .sans{{font-family:'Helvetica Neue',Helvetica,'Segoe UI',Arial,sans-serif}}
  .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace}}
  .num{{font-size:12px;fill:{t['text_muted']};letter-spacing:1px}}
  .name{{font-size:24px;font-weight:700;fill:{t['text_primary']};letter-spacing:-0.4px}}
  .desc{{font-size:14.5px;fill:{t['text_secondary']}}}
  .tag{{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace;font-size:11px;font-weight:600;letter-spacing:0.6px}}
  .arrow{{fill:none;stroke:{t['accent']};stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
</style>
<g clip-path="url(#clip)">
  <rect width="580" height="180" fill="{t['surface']}"/>
  <rect x="0" y="0" width="580" height="2" fill="url(#bar)"/>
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


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        (ASSETS / f"header-{mode}.svg").write_text(build_header(mode), encoding="utf-8")
        (ASSETS / f"cert-{mode}.svg").write_text(build_cert_card(mode), encoding="utf-8")
        (ASSETS / f"card-{FEATURED_PROJECT['slug']}-{mode}.svg").write_text(
            build_featured_card(FEATURED_PROJECT, mode), encoding="utf-8"
        )
        for proj in PROJECTS:
            (ASSETS / f"card-{proj['slug']}-{mode}.svg").write_text(
                build_project_card(proj, mode), encoding="utf-8"
            )
    print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
