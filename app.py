"""
Engineering Mechanics Simulation Repository — Streamlit Portal
AISSMS College of Engineering, Pune — Dept. of Engineering Sciences & Humanities
AY 2026–27 (Sem-I) • Coordinator: Mrs. M. A. D'Cruz
"""
import base64
import json
import logging
import math
import re
from pathlib import Path
from typing import Optional, Tuple
from urllib.parse import urlparse

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Engineering Mechanics Simulation Repository | AISSMS COE",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent
PROJECTS_PATH = BASE_DIR / "projects.json"

SYLLABUS_UNITS = [
    {"id": "Unit I", "title": "Force systems and its resultants", "hours": "6 Hours"},
    {"id": "Unit II", "title": "Equilibrium", "hours": "6 Hours"},
    {"id": "Unit III", "title": "Friction and Trusses", "hours": "6 Hours"},
    {"id": "Unit IV", "title": "Kinematics of particle", "hours": "6 Hours"},
    {"id": "Unit V", "title": "Kinetics of particle", "hours": "6 Hours"},
]

FALLBACK_PROJECTS = [
    {
        "unit": "Unit I",
        "title": "[Sample Demo] Resultant of Concurrent & General Force System",
        "topic": "Force Systems",
        "subtopic": "Resolution & Composition / Varignon's Theorem",
        "academicYear": "AY 2026-27",
        "description": (
            "Resolves multiple coplanar forces into orthogonal components, computes the resultant "
            "magnitude and angle, and verifies Varignon's theorem of moments."
        ),
        "team": "Sample Student 1 (26CE001), Sample Student 2 (26CE002), Sample Student 3 (26CE003)",
        "guide": "Mrs. M. A. D'Cruz",
        "liveUrl": "#",
        "repoUrl": "#",
        "featured": True,
    },
    {
        "unit": "Unit II",
        "title": "[Sample Demo] Coplanar Force System — Resultant & Moment Calculator",
        "topic": "Equilibrium",
        "subtopic": "Conditions of Static Equilibrium",
        "academicYear": "AY 2026-27",
        "description": (
            "Interactive vector addition and Varignon's theorem visualizer for resolving concurrent "
            "and non-concurrent coplanar force systems with step-by-step equilibrium checks."
        ),
        "team": "Sample Student 10 (26CE010), Sample Student 11 (26CE011), Sample Student 12 (26CE012)",
        "guide": "Mrs. M. A. D'Cruz",
        "liveUrl": "#",
        "repoUrl": "#",
        "featured": True,
    },
    {
        "unit": "Unit III",
        "title": "Ladder Friction — Interactive 2D Equilibrium Solver",
        "topic": "Friction",
        "subtopic": "Ladder Friction & Impending Motion",
        "academicYear": "AY 2026-27",
        "description": (
            "Symbolic static equilibrium solver and interactive Free Body Diagram generator "
            "for ladder friction numericals using Python, SymPy, Matplotlib, and Streamlit."
        ),
        "team": "Adarsh Vijapure (26PAI003), Aaryan Dhonde (26AI002), Adwait Satkar (26AI006)",
        "guide": "Mrs. M. A. D'Cruz",
        "liveUrl": "https://ladder-friction.streamlit.app",
        "repoUrl": "https://github.com/adarshvijapure/Ladder-Friction",
        "featured": True,
    },
    {
        "unit": "Unit IV",
        "title": "[Sample Demo] Projectile & Curvilinear Motion — Trajectory Simulator",
        "topic": "Kinematics",
        "subtopic": "Projectile on Horizontal & Inclined Planes",
        "academicYear": "AY 2026-27",
        "description": (
            "Plots parabolic trajectories, velocity vectors, and normal-tangential acceleration "
            "components for particles launched on horizontal and inclined planes."
        ),
        "team": "Sample Student 28 (26ET028), Sample Student 29 (26ET029), Sample Student 30 (26ET030)",
        "guide": "Mrs. M. A. D'Cruz",
        "liveUrl": "#",
        "repoUrl": "#",
        "featured": True,
    },
    {
        "unit": "Unit V",
        "title": "[Sample Demo] Newton's Second Law & Equation of Motion",
        "topic": "Kinetics",
        "subtopic": "D'Alembert's Principle & Connected Bodies",
        "academicYear": "AY 2026-27",
        "description": (
            "Solves coupled pulley-block acceleration and cable tensions using F = ma and "
            "D'Alembert's dynamic equilibrium inertial force vectors."
        ),
        "team": "Sample Student 37 (26ME037), Sample Student 38 (26ME038), Sample Student 39 (26ME039)",
        "guide": "Mrs. M. A. D'Cruz",
        "liveUrl": "#",
        "repoUrl": "#",
        "featured": True,
    },
]


def inject_global_chrome_css() -> None:
    """Hide Streamlit chrome and enforce edge-to-edge Slate + Sand #14181F canvas."""
    st.markdown(
        """
        <style>
          html, body, [data-testid="stAppViewContainer"], .stApp {
            background-color: #14181F !important;
            color: #D5DAE1 !important;
            margin: 0 !important;
            padding: 0 !important;
          }
          header[data-testid="stHeader"],
          [data-testid="stToolbar"],
          [data-testid="stDecoration"],
          #MainMenu,
          footer {
            display: none !important;
            visibility: hidden !important;
            height: 0 !important;
          }
          [data-testid="stMainBlockContainer"],
          .main .block-container {
            padding: 0 !important;
            max-width: 100% !important;
          }
          iframe[title="streamlit_components_v1.html"],
          [data-testid="stIFrame"] {
            display: block !important;
            width: 100% !important;
            border: none !important;
          }
        </style>
        """,
        unsafe_allow_html=True,
    )


_CONTROL_CHAR_RE = re.compile(r"[\x00-\x1f\x7f]")
_MAX_LOGO_BYTES = 2 * 1024 * 1024


def sanitize_url(raw: object) -> str:
    """Allow only http/https URLs without control characters; return '#' otherwise."""
    if not isinstance(raw, str):
        return "#"
    cleaned = raw.strip()
    if not cleaned or cleaned == "#" or _CONTROL_CHAR_RE.search(cleaned):
        return "#"
    try:
        parsed = urlparse(cleaned)
    except ValueError:
        return "#"
    if parsed.scheme.lower() in ("http", "https") and parsed.netloc:
        return cleaned
    return "#"


def safe_js_json(obj: object) -> str:
    """Serialize JSON safely for inline <script> injection."""
    return (
        json.dumps(obj, ensure_ascii=True)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )


def load_projects() -> Tuple[list, Optional[str]]:
    """Load student simulation records from projects.json with syntax-error fallback."""
    if not PROJECTS_PATH.exists():
        return FALLBACK_PROJECTS, "projects.json not found — displaying built-in fallback entries."
    try:
        raw = PROJECTS_PATH.read_text(encoding="utf-8")
        data = json.loads(raw)
        if not isinstance(data, list):
            return FALLBACK_PROJECTS, "projects.json must contain a JSON array — displaying fallback entries."
        normalized = []
        for item in data:
            if not isinstance(item, dict):
                continue
            entry = dict(item)
            entry["liveUrl"] = sanitize_url(entry.get("liveUrl"))
            entry["repoUrl"] = sanitize_url(entry.get("repoUrl"))
            normalized.append(entry)
        return normalized, None
    except json.JSONDecodeError as exc:
        return (
            FALLBACK_PROJECTS,
            f"Syntax error in projects.json (line {exc.lineno}, col {exc.colno}) — displaying fallback entries.",
        )
    except OSError as exc:
        logging.warning("Failed to read projects.json: %s", exc)
        return FALLBACK_PROJECTS, "Could not read projects.json — displaying fallback entries."


def load_logo_data_uri() -> Optional[str]:
    """Return base64 data URI for assets/college_logo.(png|jpg|jpeg) if present and safe."""
    assets_dir = BASE_DIR / "assets"
    try:
        resolved_dir = assets_dir.resolve()
    except OSError:
        return None
    for ext, mime in (("png", "image/png"), ("jpg", "image/jpeg"), ("jpeg", "image/jpeg")):
        candidate = assets_dir / f"college_logo.{ext}"
        try:
            resolved_file = candidate.resolve()
            if (
                resolved_file.is_relative_to(resolved_dir)
                and resolved_file.is_file()
                and resolved_file.stat().st_size <= _MAX_LOGO_BYTES
            ):
                encoded = base64.b64encode(resolved_file.read_bytes()).decode("ascii")
                return f"data:{mime};base64,{encoded}"
        except OSError:
            continue
    return None


def build_portal_html(projects: list, logo_uri: Optional[str], load_error: Optional[str]) -> str:
    """Build the self-contained interactive HTML/CSS/JS portal for st.components.v1.html."""
    projects_json = safe_js_json(projects)
    units_json = safe_js_json(SYLLABUS_UNITS)
    error_json = safe_js_json(load_error)

    if logo_uri:
        brand_badge_html = (
            f'<div class="brand-pill">'
            f'<img src="{logo_uri}" alt="AISSMS COE Logo" class="brand-logo-img" />'
            f'<span>AISSMS COLLEGE OF ENGINEERING, PUNE</span>'
            f'</div>'
        )
    else:
        brand_badge_html = (
            '<div class="brand-pill">'
            '<span class="brand-monogram">AISSMS COE</span>'
            '<span class="brand-divider"></span>'
            '<span>AISSMS COLLEGE OF ENGINEERING, PUNE</span>'
            '</div>'
        )

    template = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link
    href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap"
    rel="stylesheet"
  />
  <style>
    :root {
      --bg: #14181F;
      --surface: #1C222B;
      --surface-hover: #252D38;
      --border: #2E3744;
      --text: #D5DAE1;
      --text-muted: #98A2B0;
      --accent: #7F9DB9;
      --on-accent: #14181F;
      --teal: #7FA89B;
      --on-teal: #14181F;
      --action: #C9A66B;
      --action-hover: #D6B67F;
      --on-action: #14181F;
      --force: #C87D6B;
      --reaction: #7FA89B;
      --body: #D5DAE1;
      --guide: #98A2B0;
      --grid-line: rgba(127, 157, 185, 0.12);
      --accent-soft: rgba(127, 157, 185, 0.14);
      --teal-soft: rgba(127, 168, 155, 0.14);
      --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
    }

    :root[data-theme="light"] {
      --bg: #F2F4F7;
      --surface: #FFFFFF;
      --surface-hover: #E8ECF1;
      --border: #CBD3DC;
      --text: #1B222C;
      --text-muted: #4E5A68;
      --accent: #365875;
      --on-accent: #FFFFFF;
      --teal: #2F6B5D;
      --on-teal: #FFFFFF;
      --action: #C9A66B;
      --action-hover: #D6B67F;
      --on-action: #1B222C;
      --force: #A34E3A;
      --reaction: #2F6B5D;
      --body: #1B222C;
      --guide: #4E5A68;
      --grid-line: rgba(54, 88, 117, 0.10);
      --accent-soft: rgba(54, 88, 117, 0.10);
      --teal-soft: rgba(47, 107, 93, 0.10);
    }

    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background-color: var(--bg);
      color: var(--text);
      line-height: 1.55;
      overflow-x: hidden;
      -webkit-font-smoothing: antialiased;
      transition: background-color 200ms ease, color 200ms ease;
    }

    a { color: inherit; text-decoration: none; }
    button, input { font-family: inherit; }

    .container {
      width: 100%;
      max-width: 1240px;
      margin: 0 auto;
      padding: 0 24px;
    }

    /* Warning Banner */
    .json-warning {
      display: none;
      background: var(--surface);
      border-bottom: 1px solid var(--force);
      color: var(--force);
      font-size: 0.84rem;
      padding: 10px 24px;
      text-align: center;
    }
    .json-warning.visible { display: block; }

    /* 1. Interactive CAD Blueprint Hero */
    .hero-section {
      position: relative;
      background-color: var(--bg);
      border-bottom: 1px solid var(--border);
      overflow: hidden;
      padding-bottom: 40px;
    }

    #blueprintCanvas {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 0;
    }

    .hero-vignette {
      position: absolute;
      inset: 0;
      background: radial-gradient(circle at 75% 18%, transparent 15%, var(--bg) 88%);
      opacity: 0.78;
      pointer-events: none;
      z-index: 1;
    }

    .hero-content {
      position: relative;
      z-index: 2;
    }

    .top-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding: 22px 0 26px;
      flex-wrap: wrap;
    }

    .top-bar-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .brand-pill {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: var(--surface);
      border: 1px solid var(--border);
      padding: 7px 14px;
      border-radius: 999px;
      font-size: 0.76rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      color: var(--text);
    }

    .brand-logo-img {
      height: 22px;
      width: auto;
      border-radius: 4px;
      object-fit: contain;
    }

    .brand-monogram {
      color: var(--accent);
      font-family: "Space Grotesk", sans-serif;
      font-weight: 700;
    }

    .brand-divider {
      width: 1px;
      height: 12px;
      background: var(--border);
    }

    .btn-theme-toggle {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 14px;
      font-size: 0.84rem;
      font-weight: 600;
      cursor: pointer;
      transition: transform 180ms var(--ease-out), border-color 180ms ease, background-color 180ms ease;
    }

    .btn-theme-toggle:hover {
      transform: translateY(-1px);
      border-color: var(--accent);
      background: var(--surface-hover);
    }

    .btn-submit {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--action);
      color: var(--on-action);
      border: 1px solid var(--action);
      border-radius: 10px;
      padding: 10px 18px;
      font-size: 0.86rem;
      font-weight: 700;
      cursor: pointer;
      transition: transform 180ms var(--ease-out), box-shadow 180ms var(--ease-out), background-color 180ms var(--ease-out);
      box-shadow: 0 6px 20px rgba(201, 166, 107, 0.22);
    }

    .btn-submit:hover {
      transform: translateY(-1px);
      background: var(--action-hover);
      box-shadow: 0 8px 26px rgba(201, 166, 107, 0.34);
    }

    .hero-header {
      max-width: 920px;
      padding-bottom: 30px;
    }

    .hero-kicker {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-size: 0.78rem;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--accent);
      margin-bottom: 10px;
    }

    .hero-kicker::before {
      content: "";
      width: 22px;
      height: 2px;
      background: var(--accent);
      border-radius: 2px;
    }

    .hero-title {
      font-family: "Space Grotesk", sans-serif;
      font-size: clamp(1.9rem, 4vw, 3.05rem);
      font-weight: 700;
      line-height: 1.08;
      letter-spacing: -0.02em;
      text-transform: uppercase;
      color: var(--text);
      margin-bottom: 14px;
    }

    .hero-meta {
      display: inline-flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 10px 14px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 16px;
      font-size: 0.86rem;
      color: var(--text-muted);
    }

    .hero-meta strong {
      color: var(--text);
      font-weight: 600;
    }

    .meta-sep {
      color: var(--action);
      font-weight: 700;
    }

    /* 2. Stacked Unit-Wise Featured Simulation Strips */
    .featured-intro-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 18px;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border);
    }

    .section-eyebrow {
      font-family: "Space Grotesk", sans-serif;
      font-size: 0.84rem;
      font-weight: 700;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: var(--text-muted);
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }

    .eyebrow-dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: var(--action);
    }

    .featured-hint {
      font-size: 0.78rem;
      color: var(--text-muted);
    }

    .units-stack {
      display: flex;
      flex-direction: column;
      gap: 32px;
    }

    .unit-section {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .unit-header-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px 16px;
    }

    .unit-title-group {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
    }

    .unit-badge {
      font-family: "Space Grotesk", sans-serif;
      font-size: 0.74rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--accent);
      background: var(--accent-soft);
      border: 1px solid var(--accent);
      padding: 4px 10px;
      border-radius: 6px;
    }

    .unit-title-text {
      font-family: "Space Grotesk", sans-serif;
      font-size: 1.06rem;
      font-weight: 700;
      color: var(--text);
      letter-spacing: -0.01em;
    }

    .unit-meta-right {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
      font-size: 0.8rem;
      color: var(--text-muted);
    }

    .unit-meta-count {
      background: var(--surface);
      border: 1px solid var(--border);
      padding: 3px 10px;
      border-radius: 999px;
      font-weight: 500;
    }

    .unit-strip {
      display: flex;
      gap: 12px;
      height: 300px;
      width: 100%;
      overflow-x: auto;
      overflow-y: hidden;
      scrollbar-width: thin;
      scrollbar-color: var(--border) transparent;
      padding-bottom: 2px;
    }

    .unit-strip::-webkit-scrollbar {
      height: 6px;
    }
    .unit-strip::-webkit-scrollbar-thumb {
      background: var(--border);
      border-radius: 999px;
    }

    .featured-panel {
      position: relative;
      flex: 1 0 72px;
      min-width: 72px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      overflow: hidden;
      cursor: pointer;
      transition: flex 560ms var(--ease-out), border-color 300ms ease, box-shadow 300ms ease, background-color 220ms ease;
      display: flex;
    }

    .featured-panel.is-active {
      flex: 4.5 0 460px;
      border-color: var(--accent);
      box-shadow: 0 14px 32px rgba(20, 24, 31, 0.28);
    }

    .featured-panel.is-featured-real.is-active {
      border-color: var(--action);
    }

    .unit-empty {
      width: 100%;
      min-height: 112px;
      border: 1px dashed var(--border);
      border-radius: 14px;
      background: var(--surface);
      display: flex;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 20px;
      font-size: 0.86rem;
      color: var(--text-muted);
    }

    /* Collapsed View */
    .acc-collapsed {
      position: absolute;
      inset: 0;
      padding: 16px 10px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      opacity: 1;
      transition: opacity 200ms ease;
      pointer-events: none;
    }

    .featured-panel.is-active .acc-collapsed {
      opacity: 0;
      visibility: hidden;
    }

    .acc-index {
      font-family: "Space Grotesk", sans-serif;
      font-size: 0.92rem;
      font-weight: 700;
      color: var(--accent);
    }

    .acc-vertical-topic {
      writing-mode: vertical-rl;
      transform: rotate(180deg);
      font-size: 0.74rem;
      font-weight: 700;
      letter-spacing: 0.11em;
      text-transform: uppercase;
      color: var(--text-muted);
      white-space: nowrap;
    }

    .acc-short-title {
      font-size: 0.7rem;
      color: var(--text-muted);
      text-align: center;
      max-width: 100%;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    /* Expanded View */
    .acc-expanded {
      width: 100%;
      height: 100%;
      padding: 20px 24px;
      display: grid;
      grid-template-columns: 1.3fr 0.85fr;
      gap: 18px;
      align-items: center;
      opacity: 0;
      visibility: hidden;
      transform: translateY(6px);
      transition: opacity 300ms var(--ease-out) 70ms, transform 300ms var(--ease-out) 70ms;
      pointer-events: none;
    }

    .featured-panel.is-active .acc-expanded {
      opacity: 1;
      visibility: visible;
      transform: translateY(0);
      pointer-events: auto;
    }

    .acc-info {
      display: flex;
      flex-direction: column;
      gap: 8px;
      min-width: 0;
    }

    .acc-badges {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .acc-num-badge {
      font-family: "Space Grotesk", sans-serif;
      font-size: 0.74rem;
      font-weight: 700;
      color: var(--accent);
      background: var(--accent-soft);
      border: 1px solid var(--border);
      padding: 3px 8px;
      border-radius: 6px;
    }

    .topic-badge {
      font-size: 0.73rem;
      font-weight: 600;
      color: var(--teal);
      background: var(--teal-soft);
      border: 1px solid var(--border);
      padding: 3px 10px;
      border-radius: 999px;
    }

    .unit-card-badge {
      font-family: "Space Grotesk", sans-serif;
      font-size: 0.71rem;
      font-weight: 700;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      color: var(--accent);
      background: var(--accent-soft);
      border: 1px solid var(--border);
      padding: 3px 8px;
      border-radius: 6px;
    }

    .featured-badge {
      font-size: 0.69rem;
      font-weight: 700;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      color: var(--on-action);
      background: var(--action);
      border: 1px solid var(--action);
      padding: 3px 8px;
      border-radius: 999px;
    }

    .acc-title {
      font-family: "Space Grotesk", sans-serif;
      font-size: 1.2rem;
      font-weight: 700;
      line-height: 1.22;
      color: var(--text);
    }

    .acc-subtopic {
      font-size: 0.76rem;
      font-weight: 600;
      color: var(--teal);
    }

    .acc-desc {
      font-size: 0.85rem;
      color: var(--text-muted);
      display: -webkit-box;
      -webkit-line-clamp: 2;
      line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }

    .acc-team {
      font-size: 0.8rem;
      color: var(--text-muted);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .acc-team strong { color: var(--text); font-weight: 600; }

    .acc-actions {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-top: 2px;
    }

    .acc-schematic {
      height: 100%;
      max-height: 245px;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 12px;
    }

    .acc-schematic svg {
      width: 100%;
      height: 100%;
      max-height: 205px;
    }

    /* 3. Directory Controls & Bento Grid */
    .directory-section {
      padding: 36px 0 56px;
    }

    .directory-heading-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 14px;
    }

    .directory-heading {
      font-family: "Space Grotesk", sans-serif;
      font-size: 1.05rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--text);
    }

    .controls-panel {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px 20px;
      margin-bottom: 24px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .controls-top {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }

    .search-box {
      position: relative;
      flex: 1 1 320px;
      max-width: 580px;
    }

    .search-icon {
      position: absolute;
      left: 14px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-muted);
      pointer-events: none;
    }

    .search-input {
      width: 100%;
      background: var(--bg);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 11px 38px 11px 40px;
      font-size: 0.9rem;
      transition: border-color 180ms ease, box-shadow 180ms ease;
    }

    .search-input::placeholder { color: var(--text-muted); }

    .search-input:focus {
      outline: none;
      border-color: var(--accent);
      box-shadow: 0 0 0 3px var(--accent-soft);
    }

    .search-clear {
      position: absolute;
      right: 10px;
      top: 50%;
      transform: translateY(-50%);
      background: transparent;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      padding: 4px;
      border-radius: 6px;
      display: none;
      align-items: center;
      justify-content: center;
    }
    .search-clear.visible { display: inline-flex; }
    .search-clear:hover { color: var(--text); background: var(--surface-hover); }

    .stats-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: var(--bg);
      border: 1px solid var(--border);
      padding: 7px 14px;
      border-radius: 999px;
      font-size: 0.85rem;
      color: var(--text-muted);
      white-space: nowrap;
    }

    .stats-pill strong { color: var(--text); }

    .filter-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
      padding-top: 12px;
      border-top: 1px solid var(--border);
    }

    .filter-label {
      font-size: 0.76rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--text-muted);
      margin-right: 4px;
    }

    .filter-pill {
      background: var(--bg);
      color: var(--text-muted);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 6px 14px;
      font-size: 0.84rem;
      font-weight: 500;
      cursor: pointer;
      transition: all 180ms ease;
    }

    .filter-pill:hover {
      color: var(--text);
      border-color: var(--accent);
      background: var(--surface-hover);
    }

    .filter-pill.active {
      background: var(--accent);
      color: var(--on-accent);
      border-color: var(--accent);
      font-weight: 600;
    }

    /* Bento Cards */
    .bento-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
      gap: 20px;
    }

    .bento-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 14px;
      transition: transform 220ms var(--ease-out), border-color 220ms ease, background-color 220ms ease, box-shadow 220ms ease;
    }

    .bento-card:hover {
      transform: translateY(-4px);
      background: var(--surface-hover);
      border-color: var(--accent);
      box-shadow: 0 14px 32px rgba(20, 24, 31, 0.25);
    }

    .bento-card.is-featured {
      border-color: var(--action);
    }

    .card-badges {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 10px;
    }

    .badge-group {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .ay-tag {
      font-size: 0.74rem;
      font-weight: 500;
      color: var(--text-muted);
      background: var(--bg);
      border: 1px solid var(--border);
      padding: 3px 9px;
      border-radius: 6px;
    }

    .card-title {
      font-family: "Space Grotesk", sans-serif;
      font-size: 1.1rem;
      font-weight: 700;
      line-height: 1.32;
      color: var(--text);
      margin-bottom: 5px;
    }

    .card-subtopic {
      font-size: 0.76rem;
      font-weight: 600;
      color: var(--teal);
      margin-bottom: 7px;
    }

    .card-desc {
      font-size: 0.87rem;
      color: var(--text-muted);
      display: -webkit-box;
      -webkit-line-clamp: 2;
      line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }

    .card-meta {
      display: flex;
      flex-direction: column;
      gap: 7px;
      padding-top: 12px;
      border-top: 1px solid var(--border);
      font-size: 0.83rem;
    }

    .meta-row {
      display: flex;
      align-items: flex-start;
      gap: 8px;
      color: var(--text-muted);
    }

    .meta-label { color: var(--text-muted); font-weight: 500; }
    .meta-val { color: var(--text); font-weight: 500; }

    .card-actions {
      display: grid;
      grid-template-columns: 1fr auto;
      gap: 10px;
    }

    .btn-card {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 9px 14px;
      border-radius: 9px;
      font-size: 0.84rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 180ms ease;
    }

    .btn-launch {
      background: var(--action);
      color: var(--on-action);
      border: 1px solid var(--action);
      font-weight: 700;
    }

    .btn-launch:hover { background: var(--action-hover); transform: translateY(-1px); }

    .btn-source {
      background: var(--bg);
      color: var(--text);
      border: 1px solid var(--border);
    }

    .btn-source:hover { border-color: var(--accent); color: var(--accent); }

    .empty-state {
      display: none;
      text-align: center;
      padding: 52px 20px;
      background: var(--surface);
      border: 1px dashed var(--border);
      border-radius: 14px;
    }
    .empty-state.visible { display: block; }
    .empty-state h3 { font-family: "Space Grotesk", sans-serif; margin-bottom: 6px; }
    .empty-state p { color: var(--text-muted); font-size: 0.9rem; margin-bottom: 16px; }

    /* Modal */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(20, 24, 31, 0.78);
      backdrop-filter: blur(6px);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 20px;
      z-index: 100;
    }
    .modal-backdrop.open { display: flex; }

    .modal-dialog {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      width: 100%;
      max-width: 560px;
      padding: 26px;
      box-shadow: 0 24px 64px rgba(0, 0, 0, 0.45);
    }

    .modal-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 14px;
    }

    .modal-title {
      font-family: "Space Grotesk", sans-serif;
      font-size: 1.25rem;
      font-weight: 700;
      color: var(--text);
    }

    .modal-close {
      background: var(--bg);
      border: 1px solid var(--border);
      color: var(--text-muted);
      width: 32px;
      height: 32px;
      border-radius: 8px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
    .modal-close:hover { color: var(--text); border-color: var(--accent); }

    .modal-list {
      list-style: none;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px 16px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin: 14px 0;
      font-size: 0.87rem;
      color: var(--text);
    }

    .modal-list li {
      display: flex;
      gap: 10px;
      align-items: flex-start;
    }

    .step-num {
      width: 20px;
      height: 20px;
      border-radius: 50%;
      background: var(--accent-soft);
      color: var(--accent);
      font-size: 0.74rem;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      margin-top: 2px;
    }

    .template-preview {
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 12px;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.76rem;
      color: var(--text-muted);
      white-space: pre-wrap;
      line-height: 1.45;
    }

    .modal-footer {
      display: flex;
      flex-wrap: wrap;
      justify-content: flex-end;
      gap: 10px;
      margin-top: 18px;
    }

    .toast {
      position: fixed;
      bottom: 22px;
      right: 22px;
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
      border-left: 4px solid var(--accent);
      padding: 11px 16px;
      border-radius: 10px;
      font-size: 0.85rem;
      box-shadow: 0 10px 28px rgba(0, 0, 0, 0.35);
      opacity: 0;
      transform: translateY(10px);
      pointer-events: none;
      transition: opacity 200ms ease, transform 200ms ease;
      z-index: 120;
    }
    .toast.visible { opacity: 1; transform: translateY(0); }

    .site-footer {
      border-top: 1px solid var(--border);
      padding: 20px 0 28px;
      text-align: center;
      font-size: 0.82rem;
      color: var(--text-muted);
    }

    /* Mobile & Tablet Responsive */
    @media (max-width: 900px) {
      .unit-strip {
        flex-direction: column;
        height: auto;
        overflow-x: visible;
      }
      .featured-panel {
        flex: none !important;
        min-width: 0;
        min-height: 70px;
      }
      .acc-collapsed {
        position: relative;
        flex-direction: row;
        padding: 15px 18px;
      }
      .acc-vertical-topic {
        writing-mode: horizontal-tb;
        transform: none;
      }
      .acc-short-title {
        max-width: 55%;
      }
      .featured-panel.is-active .acc-collapsed {
        display: none;
      }
      .acc-expanded {
        display: none;
        grid-template-columns: 1fr;
        padding: 18px;
      }
      .featured-panel.is-active .acc-expanded {
        display: grid;
        opacity: 1;
        visibility: visible;
        transform: none;
      }
      .acc-schematic {
        max-height: 165px;
      }
    }

    @media (max-width: 600px) {
      .container { padding: 0 16px; }
      .bento-grid { grid-template-columns: 1fr; }
      .card-actions { grid-template-columns: 1fr; }
      .top-bar-actions { width: 100%; }
      .btn-theme-toggle, .btn-submit { flex: 1; justify-content: center; }
    }

    /* Print Support */
    @media print {
      :root {
        --bg: #FFFFFF;
        --surface: #FFFFFF;
        --surface-hover: #F2F4F7;
        --border: #CBD3DC;
        --text: #1B222C;
        --text-muted: #4E5A68;
        --accent: #365875;
        --on-accent: #FFFFFF;
        --teal: #2F6B5D;
        --on-teal: #FFFFFF;
        --action: #C9A66B;
        --action-hover: #D6B67F;
        --on-action: #1B222C;
        --force: #A34E3A;
        --reaction: #2F6B5D;
        --body: #1B222C;
        --guide: #4E5A68;
        --grid-line: rgba(54, 88, 117, 0.08);
        --accent-soft: rgba(54, 88, 117, 0.08);
        --teal-soft: rgba(47, 107, 93, 0.08);
      }

      body { background: #FFFFFF !important; color: #1B222C !important; }
      #blueprintCanvas, .hero-vignette, .top-bar-actions, .featured-hint,
      .controls-panel, .modal-backdrop, .toast { display: none !important; }
      .unit-strip { height: auto !important; overflow: visible !important; }
      .unit-section, .bento-card { break-inside: avoid; }
    }
  </style>
</head>
<body>
  <div id="jsonWarning" class="json-warning" role="alert"></div>

  <section class="hero-section">
    <canvas id="blueprintCanvas" aria-hidden="true"></canvas>
    <div class="hero-vignette" aria-hidden="true"></div>

    <div class="container hero-content">
      <div class="top-bar">
        __BRAND_BADGE__
        <div class="top-bar-actions">
          <button type="button" id="themeToggleBtn" class="btn-theme-toggle" aria-pressed="false" title="Switch between Slate + Sand Dark and Projector Light Mode">
            <span id="themeToggleIcon" aria-hidden="true">&#9728;</span>
            <span id="themeToggleLabel">Projector Light</span>
          </button>
          <button type="button" id="openModalBtn" class="btn-submit">
            + Submit Simulation
          </button>
        </div>
      </div>

      <div class="hero-header">
        <div class="hero-kicker">Dept. of Engineering Sciences &amp; Humanities</div>
        <h1 class="hero-title">Engineering Mechanics Simulation Repository</h1>
        <div class="hero-meta">
          <span>Academic Year: <strong>2026&ndash;27 (Sem-I)</strong></span>
          <span class="meta-sep">&bull;</span>
          <span>Course: <strong>First-Year Engineering Mechanics</strong></span>
          <span class="meta-sep">&bull;</span>
          <span>Coordinator: <strong>Mrs. M. A. D'Cruz</strong></span>
        </div>
      </div>

      <div class="featured-intro-row">
        <span class="section-eyebrow">
          <span class="eyebrow-dot" aria-hidden="true"></span>
          Featured Simulations &bull; Syllabus Units I&ndash;V
        </span>
        <span class="featured-hint">Hover or tap any panel within a unit to inspect its schematic</span>
      </div>

      <div id="unitsStack" class="units-stack" aria-label="Unit-wise featured student simulations"></div>
    </div>
  </section>

  <main class="container directory-section">
    <div class="directory-heading-row">
      <h2 class="directory-heading">All Student Submissions</h2>
    </div>

    <section class="controls-panel" aria-label="Search and filter simulations">
      <div class="controls-top">
        <div class="search-box">
          <svg class="search-icon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <circle cx="11" cy="11" r="8" />
            <path d="m21 21-4.3-4.3" />
          </svg>
          <input
            type="search"
            id="searchInput"
            class="search-input"
            placeholder="Search by unit, topic, subtopic, project title, student name, roll no. (e.g. 26PAI003), or guide..."
            aria-label="Search simulations"
            autocomplete="off"
          />
          <button type="button" id="clearSearchBtn" class="search-clear" aria-label="Clear search">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M18 6 6 18M6 6l12 12" />
            </svg>
          </button>
        </div>

        <div class="stats-pill" aria-live="polite">
          Showing <strong id="visibleCount">0</strong> of <strong id="totalCount">0</strong> simulations
        </div>
      </div>

      <div class="filter-row" role="group" aria-label="Filter by syllabus unit">
        <span class="filter-label">Syllabus Unit:</span>
        <button type="button" class="filter-pill active" data-unit="All">All</button>
        <button type="button" class="filter-pill" data-unit="Unit I">Unit I</button>
        <button type="button" class="filter-pill" data-unit="Unit II">Unit II</button>
        <button type="button" class="filter-pill" data-unit="Unit III">Unit III</button>
        <button type="button" class="filter-pill" data-unit="Unit IV">Unit IV</button>
        <button type="button" class="filter-pill" data-unit="Unit V">Unit V</button>
      </div>
    </section>

    <div id="bentoGrid" class="bento-grid"></div>

    <div id="emptyState" class="empty-state">
      <h3>No matching simulations found</h3>
      <p>Try clearing your search query or selecting another syllabus unit.</p>
      <button type="button" id="resetFiltersBtn" class="btn-card btn-source">Reset Filters</button>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container">
      AISSMS College of Engineering, Pune &bull; Dept. of Engineering Sciences &amp; Humanities &bull; Coordinated by Mrs. M. A. D'Cruz
    </div>
  </footer>

  <!-- Submission Protocol Modal -->
  <div id="submitModal" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modalTitle" aria-hidden="true">
    <div class="modal-dialog">
      <div class="modal-header">
        <h2 id="modalTitle" class="modal-title">Student Simulation Submission Protocol</h2>
        <button type="button" id="closeModalBtn" class="modal-close" aria-label="Close modal">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M18 6 6 18M6 6l12 12" />
          </svg>
        </button>
      </div>
      <p style="font-size: 0.89rem; color: var(--text-muted);">
        Deploy your simulation on <strong>Streamlit Community Cloud</strong> or <strong>GitHub Pages</strong>, then share the details below with <strong>Mrs. M. A. D'Cruz</strong>:
      </p>
      <ul class="modal-list">
        <li><span class="step-num">1</span><span><strong>Unit, Topic &amp; Title:</strong> Specify Unit I&ndash;V, subtopic, and project title.</span></li>
        <li><span class="step-num">2</span><span><strong>Live Simulation URL:</strong> Public link to your running web/Streamlit app.</span></li>
        <li><span class="step-num">3</span><span><strong>GitHub Repository URL:</strong> Public source code link.</span></li>
        <li><span class="step-num">4</span><span><strong>Team &amp; Roll Numbers:</strong> Full names and roll numbers (e.g., <code>Name (26PAI003)</code>).</span></li>
      </ul>
      <div id="submissionTemplate" class="template-preview">Unit: (Unit I / Unit II / Unit III / Unit IV / Unit V)
Project Title: 
Topic &amp; Subtopic: 
Team Members &amp; Roll Nos.: 
Faculty Guide: Mrs. M. A. D'Cruz
Live Simulation URL: https://...
GitHub Repo URL: https://github.com/...
Short Description (1-2 lines): </div>
      <div class="modal-footer">
        <button type="button" id="copyFormatBtn" class="btn-card btn-launch">Copy Submission Format</button>
        <button type="button" id="modalDoneBtn" class="btn-card btn-source">Close</button>
      </div>
    </div>
  </div>

  <div id="toast" class="toast" role="status" aria-live="polite"></div>

  <script>
    const RAW_PROJECTS = __PROJECTS_JSON__;
    const PROJECTS = Array.isArray(RAW_PROJECTS)
      ? RAW_PROJECTS.filter((p) => p && typeof p === "object")
      : [];
    const SYLLABUS_UNITS = __UNITS_JSON__;
    const LOAD_ERROR = __ERROR_JSON__;

    const UNIT_TITLE_MAP = Object.fromEntries(SYLLABUS_UNITS.map((u) => [u.id, u.title]));

    if (LOAD_ERROR) {
      const warnEl = document.getElementById("jsonWarning");
      warnEl.textContent = LOAD_ERROR;
      warnEl.classList.add("visible");
    }

    function escapeHtml(val) {
      return String(val ?? "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
    }

    function sanitizeUrl(raw) {
      const val = String(raw ?? "").trim();
      if (!val || val === "#" || /[\x00-\x1f\x7f]/.test(val)) return "#";
      try {
        const parsed = new URL(val);
        return parsed.protocol === "https:" || parsed.protocol === "http:" ? parsed.href : "#";
      } catch {
        return "#";
      }
    }

    function showToast(msg) {
      const toast = document.getElementById("toast");
      toast.textContent = msg;
      toast.classList.add("visible");
      clearTimeout(window.__toastTimer);
      window.__toastTimer = setTimeout(() => toast.classList.remove("visible"), 3000);
    }

    function getSchematicSVG(project) {
      const text = [project.title, project.topic, project.subtopic].join(" ").toLowerCase();

      if (text.includes("centroid")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Composite Centroid Diagram">
            <line x1="36" y1="22" x2="36" y2="164" stroke="var(--accent)" stroke-width="1.8"/>
            <line x1="26" y1="154" x2="230" y2="154" stroke="var(--accent)" stroke-width="1.8"/>
            <rect x="64" y="52" width="124" height="82" stroke="var(--body)" stroke-width="2.4" fill="var(--accent)" fill-opacity="0.08"/>
            <circle cx="150" cy="84" r="20" stroke="var(--force)" stroke-width="2" stroke-dasharray="4 3" fill="var(--bg)"/>
            <line x1="36" y1="95" x2="114" y2="95" stroke="var(--force)" stroke-width="1.6" stroke-dasharray="3 3"/>
            <line x1="114" y1="95" x2="114" y2="154" stroke="var(--force)" stroke-width="1.6" stroke-dasharray="3 3"/>
            <circle cx="114" cy="95" r="5" fill="var(--force)"/>
            <text x="120" y="90" fill="var(--force)" font-size="11" font-family="Space Grotesk, sans-serif">G(x&#772;, y&#772;)</text>
            <text x="72" y="168" fill="var(--accent)" font-size="10" font-family="Inter, sans-serif">x&#772;</text>
            <text x="20" y="100" fill="var(--accent)" font-size="10" font-family="Inter, sans-serif">y&#772;</text>
          </svg>`;
      }

      if (text.includes("moment of inertia") || text.includes("inertia")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Moment of Inertia I-Section">
            <path d="M74 38 H186 V56 H142 V134 H186 V152 H74 V134 H118 V56 H74 Z" stroke="var(--body)" stroke-width="2.3" fill="var(--accent)" fill-opacity="0.08"/>
            <line x1="40" y1="95" x2="220" y2="95" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4"/>
            <line x1="130" y1="20" x2="130" y2="170" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4"/>
            <line x1="45" y1="152" x2="215" y2="152" stroke="var(--force)" stroke-width="1.6"/>
            <line x1="196" y1="95" x2="196" y2="152" stroke="var(--force)" stroke-width="1.8"/>
            <circle cx="130" cy="95" r="4" fill="var(--force)"/>
            <text x="202" y="128" fill="var(--force)" font-size="11" font-family="Space Grotesk, sans-serif">d</text>
            <text x="206" y="90" fill="var(--accent)" font-size="10" font-family="Inter, sans-serif">X-X</text>
            <text x="135" y="29" fill="var(--accent)" font-size="10" font-family="Inter, sans-serif">Y-Y</text>
          </svg>`;
      }

      if (text.includes("beam") || text.includes("support")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Simply Supported Beam">
            <rect x="40" y="96" width="180" height="14" rx="2" stroke="var(--body)" stroke-width="2.2" fill="var(--accent)" fill-opacity="0.10"/>
            <polygon points="52,110 40,132 64,132" stroke="var(--reaction)" stroke-width="2" fill="none"/>
            <circle cx="208" cy="121" r="10" stroke="var(--reaction)" stroke-width="2" fill="none"/>
            <line x1="30" y1="133" x2="230" y2="133" stroke="var(--guide)" stroke-width="1.6"/>
            <line x1="110" y1="42" x2="110" y2="92" stroke="var(--force)" stroke-width="2.5"/>
            <polygon points="110,95 105,86 115,86" fill="var(--force)"/>
            <rect x="140" y="64" width="60" height="32" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="3 3" fill="var(--accent)" fill-opacity="0.08"/>
            <text x="115" y="54" fill="var(--force)" font-size="11" font-family="Inter, sans-serif">W</text>
            <text x="155" y="58" fill="var(--accent)" font-size="10" font-family="Inter, sans-serif">UDL</text>
            <text x="45" y="152" fill="var(--reaction)" font-size="10" font-family="Inter, sans-serif">RA</text>
            <text x="200" y="152" fill="var(--reaction)" font-size="10" font-family="Inter, sans-serif">RB</text>
          </svg>`;
      }

      if (text.includes("ladder")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Ladder Friction FBD">
            <line x1="40" y1="20" x2="40" y2="160" stroke="var(--accent)" stroke-width="2"/>
            <line x1="32" y1="160" x2="230" y2="160" stroke="var(--accent)" stroke-width="2"/>
            <line x1="40" y1="45" x2="175" y2="160" stroke="var(--body)" stroke-width="4" stroke-linecap="round"/>
            <line x1="40" y1="45" x2="88" y2="45" stroke="var(--reaction)" stroke-width="2"/>
            <line x1="175" y1="160" x2="175" y2="112" stroke="var(--reaction)" stroke-width="2"/>
            <line x1="175" y1="160" x2="128" y2="160" stroke="var(--force)" stroke-width="2.5"/>
            <line x1="108" y1="102" x2="108" y2="144" stroke="var(--force)" stroke-width="2" stroke-dasharray="4 3"/>
            <path d="M142 160 A33 33 0 0 0 150 138" stroke="var(--accent)" stroke-width="1.5"/>
            <text x="128" y="146" fill="var(--accent)" font-size="11" font-family="Space Grotesk, sans-serif">&#952;</text>
            <text x="92" y="49" fill="var(--reaction)" font-size="11" font-family="Inter, sans-serif">Nw</text>
            <text x="180" y="118" fill="var(--reaction)" font-size="11" font-family="Inter, sans-serif">Nf</text>
            <text x="114" y="132" fill="var(--force)" font-size="11" font-family="Inter, sans-serif">W</text>
          </svg>`;
      }

      if (text.includes("belt")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Belt Friction Pulley">
            <circle cx="130" cy="78" r="38" stroke="var(--accent)" stroke-width="2.5" fill="var(--accent)" fill-opacity="0.08"/>
            <circle cx="130" cy="78" r="6" fill="var(--body)"/>
            <line x1="92" y1="78" x2="92" y2="158" stroke="var(--force)" stroke-width="2.5"/>
            <line x1="168" y1="78" x2="168" y2="146" stroke="var(--reaction)" stroke-width="2.5"/>
            <path d="M106 54 A32 32 0 0 1 154 54" stroke="var(--force)" stroke-width="1.6" stroke-dasharray="3 3"/>
            <text x="126" y="46" fill="var(--force)" font-size="11" font-family="Space Grotesk, sans-serif">&#952;</text>
            <text x="68" y="148" fill="var(--force)" font-size="11" font-family="Inter, sans-serif">T1</text>
            <text x="176" y="142" fill="var(--reaction)" font-size="11" font-family="Inter, sans-serif">T2</text>
          </svg>`;
      }

      if (text.includes("inclined") || text.includes("cone") || text.includes("friction")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Inclined Plane Friction">
            <polygon points="36,154 220,154 220,66" stroke="var(--accent)" stroke-width="2" fill="var(--accent)" fill-opacity="0.06"/>
            <g transform="translate(132,102) rotate(-25.5)">
              <rect x="-22" y="-22" width="44" height="24" stroke="var(--body)" stroke-width="2.2" fill="var(--body)" fill-opacity="0.08"/>
              <line x1="0" y1="-10" x2="48" y2="-10" stroke="var(--force)" stroke-width="2.2"/>
              <line x1="0" y1="-10" x2="0" y2="-52" stroke="var(--reaction)" stroke-width="2"/>
            </g>
            <line x1="132" y1="98" x2="132" y2="146" stroke="var(--force)" stroke-width="2" stroke-dasharray="3 3"/>
            <text x="62" y="148" fill="var(--accent)" font-size="11" font-family="Space Grotesk, sans-serif">&#945;</text>
            <text x="137" y="140" fill="var(--force)" font-size="10" font-family="Inter, sans-serif">W</text>
          </svg>`;
      }

      if (text.includes("truss")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Plane Truss Method of Joints">
            <polygon points="40,145 130,50 220,145" stroke="var(--accent)" stroke-width="2.5" fill="none"/>
            <line x1="130" y1="50" x2="130" y2="145" stroke="var(--reaction)" stroke-width="2"/>
            <line x1="85" y1="98" x2="130" y2="145" stroke="var(--guide)" stroke-width="1.8"/>
            <line x1="175" y1="98" x2="130" y2="145" stroke="var(--guide)" stroke-width="1.8"/>
            <circle cx="40" cy="145" r="4.5" fill="var(--body)"/>
            <circle cx="130" cy="50" r="4.5" fill="var(--force)"/>
            <circle cx="220" cy="145" r="4.5" fill="var(--body)"/>
            <circle cx="130" cy="145" r="4" fill="var(--accent)"/>
            <line x1="130" y1="18" x2="130" y2="44" stroke="var(--force)" stroke-width="2.2"/>
            <text x="138" y="30" fill="var(--force)" font-size="11" font-family="Inter, sans-serif">P</text>
          </svg>`;
      }

      if (text.includes("rectilinear")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Rectilinear Motion Graphs">
            <line x1="36" y1="24" x2="36" y2="156" stroke="var(--accent)" stroke-width="1.8"/>
            <line x1="30" y1="150" x2="230" y2="150" stroke="var(--accent)" stroke-width="1.8"/>
            <polyline points="36,150 96,74 166,74 222,126" stroke="var(--force)" stroke-width="2.4" fill="none"/>
            <path d="M36 150 Q128 110 222 44" stroke="var(--body)" stroke-width="2" stroke-dasharray="4 3" fill="none"/>
            <text x="180" y="42" fill="var(--body)" font-size="10" font-family="Inter, sans-serif">s-t</text>
            <text x="102" y="66" fill="var(--force)" font-size="10" font-family="Inter, sans-serif">v-t</text>
            <text x="220" y="164" fill="var(--accent)" font-size="10" font-family="Inter, sans-serif">t</text>
          </svg>`;
      }

      if (text.includes("normal") || text.includes("tangential")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Normal and Tangential Acceleration">
            <path d="M36 146 Q130 28 224 128" stroke="var(--body)" stroke-width="2.4" stroke-dasharray="5 4" fill="none"/>
            <circle cx="132" cy="78" r="5" fill="var(--force)"/>
            <line x1="132" y1="78" x2="188" y2="74" stroke="var(--reaction)" stroke-width="2.4"/>
            <line x1="132" y1="78" x2="136" y2="138" stroke="var(--force)" stroke-width="2.4"/>
            <text x="192" y="76" fill="var(--reaction)" font-size="11" font-family="Inter, sans-serif">at</text>
            <text x="142" y="138" fill="var(--force)" font-size="11" font-family="Inter, sans-serif">an = v&#178;/&#961;</text>
          </svg>`;
      }

      if (text.includes("projectile") || text.includes("kinematics")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Projectile Motion Trajectory">
            <line x1="26" y1="155" x2="236" y2="155" stroke="var(--accent)" stroke-width="1.8"/>
            <line x1="36" y1="25" x2="36" y2="165" stroke="var(--accent)" stroke-width="1.8"/>
            <path d="M36 155 Q130 22 222 155" stroke="var(--body)" stroke-width="2.5" stroke-dasharray="5 4" fill="none"/>
            <line x1="36" y1="155" x2="88" y2="95" stroke="var(--force)" stroke-width="2.5"/>
            <circle cx="130" cy="88" r="5" fill="var(--force)"/>
            <line x1="130" y1="88" x2="170" y2="88" stroke="var(--reaction)" stroke-width="2"/>
            <text x="90" y="92" fill="var(--force)" font-size="11" font-family="Inter, sans-serif">v0</text>
            <text x="174" y="92" fill="var(--reaction)" font-size="11" font-family="Inter, sans-serif">vx</text>
          </svg>`;
      }

      if (text.includes("work") || text.includes("energy")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Work-Energy Exchange">
            <line x1="34" y1="152" x2="226" y2="152" stroke="var(--accent)" stroke-width="1.8"/>
            <rect x="52" y="54" width="38" height="98" rx="4" fill="var(--reaction)" fill-opacity="0.22" stroke="var(--reaction)" stroke-width="2"/>
            <rect x="110" y="84" width="38" height="68" rx="4" fill="var(--force)" fill-opacity="0.22" stroke="var(--force)" stroke-width="2"/>
            <rect x="168" y="114" width="38" height="38" rx="4" fill="var(--body)" fill-opacity="0.14" stroke="var(--body)" stroke-width="2"/>
            <text x="58" y="46" fill="var(--reaction)" font-size="10" font-family="Inter, sans-serif">KE</text>
            <text x="116" y="76" fill="var(--force)" font-size="10" font-family="Inter, sans-serif">PE</text>
            <text x="172" y="106" fill="var(--body)" font-size="10" font-family="Inter, sans-serif">Wf</text>
          </svg>`;
      }

      if (text.includes("impulse") || text.includes("impact")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Impulse Momentum Impact">
            <line x1="26" y1="100" x2="234" y2="100" stroke="var(--guide)" stroke-width="1.5" stroke-dasharray="4 4"/>
            <circle cx="88" cy="100" r="24" stroke="var(--accent)" stroke-width="2.4" fill="var(--accent)" fill-opacity="0.12"/>
            <circle cx="172" cy="100" r="20" stroke="var(--force)" stroke-width="2.4" fill="var(--force)" fill-opacity="0.12"/>
            <line x1="36" y1="100" x2="62" y2="100" stroke="var(--accent)" stroke-width="2.4"/>
            <line x1="224" y1="100" x2="196" y2="100" stroke="var(--force)" stroke-width="2.4"/>
            <text x="78" y="104" fill="var(--body)" font-size="11" font-family="Inter, sans-serif">m1</text>
            <text x="162" y="104" fill="var(--body)" font-size="11" font-family="Inter, sans-serif">m2</text>
            <text x="122" y="64" fill="var(--guide)" font-size="11" font-family="Space Grotesk, sans-serif">e = 0.8</text>
          </svg>`;
      }

      if (text.includes("newton") || text.includes("kinetics") || text.includes("alembert")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Kinetics Newton Second Law">
            <line x1="30" y1="142" x2="230" y2="142" stroke="var(--accent)" stroke-width="2"/>
            <rect x="86" y="88" width="66" height="54" rx="4" stroke="var(--body)" stroke-width="2.4" fill="var(--accent)" fill-opacity="0.10"/>
            <line x1="152" y1="115" x2="210" y2="115" stroke="var(--force)" stroke-width="2.5"/>
            <line x1="86" y1="115" x2="40" y2="115" stroke="var(--reaction)" stroke-width="2.2" stroke-dasharray="4 3"/>
            <text x="110" y="119" fill="var(--body)" font-size="12" font-family="Inter, sans-serif">m</text>
            <text x="184" y="105" fill="var(--force)" font-size="11" font-family="Inter, sans-serif">F</text>
            <text x="44" y="105" fill="var(--reaction)" font-size="11" font-family="Inter, sans-serif">ma</text>
          </svg>`;
      }

      if (text.includes("equilibrium") || text.includes("three-force") || text.includes("lami")) {
        return `
          <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Concurrent Force Equilibrium">
            <line x1="30" y1="95" x2="230" y2="95" stroke="var(--guide)" stroke-width="1.5" stroke-dasharray="4 4"/>
            <line x1="130" y1="20" x2="130" y2="170" stroke="var(--guide)" stroke-width="1.5" stroke-dasharray="4 4"/>
            <circle cx="130" cy="95" r="5" fill="var(--body)"/>
            <line x1="130" y1="95" x2="205" y2="45" stroke="var(--force)" stroke-width="2.5"/>
            <line x1="130" y1="95" x2="62" y2="52" stroke="var(--reaction)" stroke-width="2.5"/>
            <line x1="130" y1="95" x2="130" y2="160" stroke="var(--guide)" stroke-width="2.2"/>
            <path d="M162 95 A32 32 0 0 0 156 77" stroke="var(--force)" stroke-width="1.5"/>
            <text x="168" y="83" fill="var(--force)" font-size="11" font-family="Space Grotesk, sans-serif">&#945;</text>
            <text x="196" y="39" fill="var(--force)" font-size="11" font-family="Inter, sans-serif">T1</text>
            <text x="48" y="48" fill="var(--reaction)" font-size="11" font-family="Inter, sans-serif">T2</text>
            <text x="136" y="162" fill="var(--guide)" font-size="11" font-family="Inter, sans-serif">W</text>
          </svg>`;
      }

      /* Default: Unit I Force Resolution & Resultant Vector */
      return `
        <svg viewBox="0 0 260 190" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Force Resolution & Resultant">
          <line x1="40" y1="150" x2="225" y2="150" stroke="var(--accent)" stroke-width="1.8"/>
          <line x1="56" y1="24" x2="56" y2="166" stroke="var(--accent)" stroke-width="1.8"/>
          <line x1="56" y1="150" x2="188" y2="56" stroke="var(--force)" stroke-width="2.6"/>
          <line x1="188" y1="56" x2="188" y2="150" stroke="var(--guide)" stroke-width="1.6" stroke-dasharray="4 3"/>
          <line x1="56" y1="56" x2="188" y2="56" stroke="var(--guide)" stroke-width="1.6" stroke-dasharray="4 3"/>
          <path d="M96 150 A40 40 0 0 0 88 127" stroke="var(--force)" stroke-width="1.5"/>
          <text x="102" y="138" fill="var(--force)" font-size="11" font-family="Space Grotesk, sans-serif">&#952;</text>
          <text x="134" y="88" fill="var(--force)" font-size="11" font-family="Inter, sans-serif">R</text>
          <text x="118" y="164" fill="var(--reaction)" font-size="10" font-family="Inter, sans-serif">Rx</text>
          <text x="34" y="96" fill="var(--reaction)" font-size="10" font-family="Inter, sans-serif">Ry</text>
        </svg>`;
    }

    /* Render 5 Stacked Unit-Wise Accordion Strips with Strictly Isolated Per-Unit State */
    function renderUnitStrips() {
      const stack = document.getElementById("unitsStack");

      stack.innerHTML = SYLLABUS_UNITS.map((unitObj) => {
        const unitProjects = PROJECTS.filter(
          (p) => p.featured && (p.unit || "").toLowerCase() === unitObj.id.toLowerCase()
        );
        const countLabel = `${unitProjects.length} ${unitProjects.length === 1 ? "Simulation" : "Simulations"}`;

        let stripBodyHtml = "";
        if (unitProjects.length === 0) {
          stripBodyHtml = `
            <div class="unit-empty">
              No featured simulations listed for ${escapeHtml(unitObj.id)} yet. Add entries with <code>"featured": true</code> in <code>projects.json</code>.
            </div>
          `;
        } else {
          stripBodyHtml = unitProjects
            .map((p, idx) => {
              const num = String(idx + 1).padStart(2, "0");
              const isDefault = idx === 0;
              const safeTitle = String(p?.title || "Untitled Simulation");
              const safeTopic = String(p?.topic || "Mechanics");
              const safeSubtopic = p?.subtopic ? String(p.subtopic) : "";
              const safeDesc = String(p?.description || "");
              const safeTeam = String(p?.team || "—");
              const safeLiveUrl = sanitizeUrl(p?.liveUrl);
              const isPlaceholder = safeLiveUrl === "#";
              const isReal = !isPlaceholder;
              const shortTitle = safeTitle.replace(/^\[Sample Demo\]\s*/i, "");
              const launchBtnHtml = isPlaceholder
                ? `<button type="button" class="btn-card btn-launch" data-placeholder="true">Launch Simulation &#8599;</button>`
                : `<a href="${escapeHtml(safeLiveUrl)}" target="_blank" rel="noopener noreferrer" class="btn-card btn-launch" data-placeholder="false">Launch Simulation &#8599;</a>`;

              return `
                <div class="featured-panel ${isDefault ? "is-active" : ""} ${isReal ? "is-featured-real" : ""}" tabindex="0" data-index="${idx}">
                  <div class="acc-collapsed">
                    <span class="acc-index">${num}</span>
                    <span class="acc-vertical-topic">${escapeHtml(safeTopic)}</span>
                    <span class="acc-short-title">${escapeHtml(shortTitle)}</span>
                  </div>
                  <div class="acc-expanded">
                    <div class="acc-info">
                      <div class="acc-badges">
                        <span class="acc-num-badge">${num}</span>
                        <span class="topic-badge">${escapeHtml(safeTopic)}</span>
                        ${isReal ? '<span class="featured-badge">Featured</span>' : ""}
                      </div>
                      <h3 class="acc-title">${escapeHtml(safeTitle)}</h3>
                      ${safeSubtopic ? `<div class="acc-subtopic">${escapeHtml(safeSubtopic)}</div>` : ""}
                      <p class="acc-desc">${escapeHtml(safeDesc)}</p>
                      <div class="acc-team"><strong>Team:</strong> ${escapeHtml(safeTeam)}</div>
                      <div class="acc-actions">
                        ${launchBtnHtml}
                      </div>
                    </div>
                    <div class="acc-schematic">${getSchematicSVG(p)}</div>
                  </div>
                </div>
              `;
            })
            .join("");
        }

        return `
          <section class="unit-section" aria-label="${escapeHtml(unitObj.id)} — ${escapeHtml(unitObj.title)}">
            <div class="unit-header-bar">
              <div class="unit-title-group">
                <span class="unit-badge">${escapeHtml(unitObj.id)}</span>
                <h2 class="unit-title-text">${escapeHtml(unitObj.title)}</h2>
              </div>
              <div class="unit-meta-right">
                <span class="unit-meta-count">${escapeHtml(unitObj.hours)} &bull; ${escapeHtml(countLabel)}</span>
                <span class="featured-hint">Hover or tap a panel to inspect schematic</span>
              </div>
            </div>
            <div class="unit-strip" data-unit="${escapeHtml(unitObj.id)}">
              ${stripBodyHtml}
            </div>
          </section>
        `;
      }).join("");

      /* Strictly isolate panel state inside each .unit-strip independently */
      document.querySelectorAll(".unit-strip").forEach((strip) => {
        const panels = strip.querySelectorAll(".featured-panel");
        if (panels.length === 0) return;

        function setActiveInStrip(targetPanel) {
          panels.forEach((el) => el.classList.remove("is-active"));
          if (targetPanel) {
            targetPanel.classList.add("is-active");
          }
        }

        /* Ensure panel 0 is active on load inside this strip */
        setActiveInStrip(panels[0]);

        panels.forEach((panel) => {
          panel.addEventListener("mouseenter", () => setActiveInStrip(panel));
          panel.addEventListener("focusin", () => setActiveInStrip(panel));
          panel.addEventListener("click", (e) => {
            if (!e.target.closest("a")) {
              setActiveInStrip(panel);
            }
          });
        });

        strip.addEventListener("mouseleave", () => {
          setActiveInStrip(panels[0]);
        });
      });
    }

    /* Directory State & Rendering */
    const state = { unit: "All", query: "" };
    const grid = document.getElementById("bentoGrid");
    const emptyState = document.getElementById("emptyState");
    const searchInput = document.getElementById("searchInput");
    const clearSearchBtn = document.getElementById("clearSearchBtn");
    const visibleCountEl = document.getElementById("visibleCount");
    const totalCountEl = document.getElementById("totalCount");
    const filterPills = document.querySelectorAll(".filter-pill");

    function syncIframeHeight() {
      try {
        if (window.frameElement) {
          window.frameElement.style.height = document.documentElement.scrollHeight + "px";
        }
      } catch (e) {}
    }

    function renderDirectory() {
      const q = state.query.trim().toLowerCase();
      const filtered = PROJECTS.filter((p) => {
        const unitMatch =
          state.unit === "All" ||
          (p.unit && p.unit.toLowerCase() === state.unit.toLowerCase());
        if (!unitMatch) return false;
        if (!q) return true;

        const unitTitle = p.unitTitle || UNIT_TITLE_MAP[p.unit] || "";
        const haystack = [
          p.unit,
          unitTitle,
          p.topic,
          p.subtopic,
          p.title,
          p.team,
          p.guide,
          p.description
        ]
          .join(" ")
          .toLowerCase();
        return haystack.includes(q);
      });

      totalCountEl.textContent = String(PROJECTS.length);
      visibleCountEl.textContent = String(filtered.length);

      if (filtered.length === 0) {
        grid.innerHTML = "";
        emptyState.classList.add("visible");
        syncIframeHeight();
        return;
      }

      emptyState.classList.remove("visible");
      grid.innerHTML = filtered
        .map((p) => {
          const safeTitle = String(p?.title || "Untitled Simulation");
          const safeTopic = String(p?.topic || "Mechanics");
          const safeSubtopic = p?.subtopic ? String(p.subtopic) : "";
          const safeDesc = String(p?.description || "");
          const safeTeam = String(p?.team || "—");
          const safeGuide = String(p?.guide || "Mrs. M. A. D'Cruz");
          const safeUnit = p?.unit ? String(p.unit) : "";
          const safeYear = String(p?.academicYear || "AY 2026-27");
          const safeLiveUrl = sanitizeUrl(p?.liveUrl);
          const safeRepoUrl = sanitizeUrl(p?.repoUrl);
          const livePlaceholder = safeLiveUrl === "#";
          const repoPlaceholder = safeRepoUrl === "#";
          const launchHtml = livePlaceholder
            ? `<button type="button" class="btn-card btn-launch" data-placeholder="true">Launch Simulation &#8599;</button>`
            : `<a href="${escapeHtml(safeLiveUrl)}" target="_blank" rel="noopener noreferrer" class="btn-card btn-launch" data-placeholder="false">Launch Simulation &#8599;</a>`;
          const sourceHtml = repoPlaceholder
            ? `<button type="button" class="btn-card btn-source" data-placeholder="true">Source Code</button>`
            : `<a href="${escapeHtml(safeRepoUrl)}" target="_blank" rel="noopener noreferrer" class="btn-card btn-source" data-placeholder="false">Source Code</a>`;
          return `
            <article class="bento-card ${p.featured && !livePlaceholder ? "is-featured" : ""}">
              <div>
                <div class="card-badges">
                  <div class="badge-group">
                    ${safeUnit ? `<span class="unit-card-badge">${escapeHtml(safeUnit)}</span>` : ""}
                    <span class="topic-badge">${escapeHtml(safeTopic)}</span>
                    ${p.featured && !livePlaceholder ? '<span class="featured-badge">Featured</span>' : ""}
                  </div>
                  <span class="ay-tag">${escapeHtml(safeYear)}</span>
                </div>
                <h3 class="card-title">${escapeHtml(safeTitle)}</h3>
                ${safeSubtopic ? `<div class="card-subtopic">${escapeHtml(safeSubtopic)}</div>` : ""}
                <p class="card-desc" title="${escapeHtml(safeDesc)}">${escapeHtml(safeDesc)}</p>
              </div>
              <div class="card-meta">
                <div class="meta-row"><span class="meta-label">Team:</span><span class="meta-val">${escapeHtml(safeTeam)}</span></div>
                <div class="meta-row"><span class="meta-label">Guide:</span><span class="meta-val">${escapeHtml(safeGuide)}</span></div>
              </div>
              <div class="card-actions">
                ${launchHtml}
                ${sourceHtml}
              </div>
            </article>
          `;
        })
        .join("");

      syncIframeHeight();
    }

    searchInput.addEventListener("input", (e) => {
      state.query = e.target.value;
      clearSearchBtn.classList.toggle("visible", state.query.length > 0);
      renderDirectory();
    });

    clearSearchBtn.addEventListener("click", () => {
      state.query = "";
      searchInput.value = "";
      clearSearchBtn.classList.remove("visible");
      searchInput.focus();
      renderDirectory();
    });

    filterPills.forEach((pill) => {
      pill.addEventListener("click", () => {
        state.unit = pill.dataset.unit || "All";
        filterPills.forEach((el) => el.classList.toggle("active", el === pill));
        renderDirectory();
      });
    });

    document.getElementById("resetFiltersBtn").addEventListener("click", () => {
      state.query = "";
      state.unit = "All";
      searchInput.value = "";
      clearSearchBtn.classList.remove("visible");
      filterPills.forEach((el) => el.classList.toggle("active", el.dataset.unit === "All"));
      renderDirectory();
    });

    document.body.addEventListener("click", (e) => {
      const btn = e.target.closest(".btn-card");
      if (btn && btn.dataset.placeholder === "true") {
        e.preventDefault();
        showToast("Sample Demo entry — update liveUrl / repoUrl in projects.json with a real student link.");
      }
    });

    /* Modal & Clipboard */
    const modal = document.getElementById("submitModal");
    const openModalBtn = document.getElementById("openModalBtn");
    const closeModalBtn = document.getElementById("closeModalBtn");
    const modalDoneBtn = document.getElementById("modalDoneBtn");
    const copyFormatBtn = document.getElementById("copyFormatBtn");

    function openModal() {
      modal.classList.add("open");
      modal.setAttribute("aria-hidden", "false");
      closeModalBtn.focus();
    }

    function closeModal() {
      modal.classList.remove("open");
      modal.setAttribute("aria-hidden", "true");
      openModalBtn.focus();
    }

    openModalBtn.addEventListener("click", openModal);
    closeModalBtn.addEventListener("click", closeModal);
    modalDoneBtn.addEventListener("click", closeModal);
    modal.addEventListener("click", (e) => {
      if (e.target === modal) closeModal();
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && modal.classList.contains("open")) closeModal();
    });

    copyFormatBtn.addEventListener("click", async () => {
      const text = document.getElementById("submissionTemplate").textContent;
      try {
        await navigator.clipboard.writeText(text);
        showToast("Submission template copied to clipboard!");
      } catch {
        const ta = document.createElement("textarea");
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand("copy");
        document.body.removeChild(ta);
        showToast("Submission template copied to clipboard!");
      }
    });

    /* Theme Toggle (Blueprint Navy Dark <-> Projector Light) */
    (function initThemeToggle() {
      const btn = document.getElementById("themeToggleBtn");
      const iconEl = document.getElementById("themeToggleIcon");
      const labelEl = document.getElementById("themeToggleLabel");

      function applyTheme(theme) {
        const isLight = theme === "light";
        if (isLight) {
          document.documentElement.setAttribute("data-theme", "light");
        } else {
          document.documentElement.removeAttribute("data-theme");
        }
        btn.setAttribute("aria-pressed", String(isLight));
        iconEl.innerHTML = isLight ? "&#9790;" : "&#9728;";
        labelEl.textContent = isLight ? "Studio Dark" : "Projector Light";
        if (typeof window.__redrawBlueprint === "function") {
          window.__redrawBlueprint();
        }
      }

      let saved = "dark";
      try {
        saved = localStorage.getItem("em_portal_theme") || "dark";
      } catch (e) {}
      applyTheme(saved);

      btn.addEventListener("click", () => {
        const next = document.documentElement.getAttribute("data-theme") === "light" ? "dark" : "light";
        try {
          localStorage.setItem("em_portal_theme", next);
        } catch (e) {}
        applyTheme(next);
      });
    })();

    /* Interactive CAD Blueprint Canvas */
    (function initBlueprintCanvas() {
      const canvas = document.getElementById("blueprintCanvas");
      const hero = canvas.parentElement;
      const ctx = canvas.getContext("2d");
      const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      const isTouch = window.matchMedia("(pointer: coarse)").matches;

      let width = 0;
      let height = 0;
      let dpr = Math.min(window.devicePixelRatio || 1, 2);
      let targetX = 0.72;
      let targetY = 0.18;
      let curX = 0.72;
      let curY = 0.18;
      let tick = 0;

      function readThemeTokens() {
        const cs = getComputedStyle(document.documentElement);
        return {
          gridLine: cs.getPropertyValue("--grid-line").trim() || "rgba(127, 157, 185, 0.12)",
          accent: cs.getPropertyValue("--accent").trim() || "#7F9DB9",
          force: cs.getPropertyValue("--force").trim() || "#C87D6B",
          reaction: cs.getPropertyValue("--reaction").trim() || "#7FA89B",
          guide: cs.getPropertyValue("--guide").trim() || "#98A2B0",
        };
      }

      function resize() {
        const rect = hero.getBoundingClientRect();
        width = rect.width;
        height = rect.height;
        canvas.width = Math.floor(width * dpr);
        canvas.height = Math.floor(height * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        syncIframeHeight();
      }

      if (!reducedMotion && !isTouch) {
        window.addEventListener("mousemove", (e) => {
          const rect = hero.getBoundingClientRect();
          if (rect.height <= 0) return;
          targetX = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
          targetY = Math.max(0, Math.min(1, (e.clientY - rect.top) / rect.height));
        });
      }

      function drawArrow(x1, y1, x2, y2, color, widthPx) {
        const angle = Math.atan2(y2 - y1, x2 - x1);
        const head = 8;
        ctx.strokeStyle = color;
        ctx.fillStyle = color;
        ctx.lineWidth = widthPx;
        ctx.beginPath();
        ctx.moveTo(x1, y1);
        ctx.lineTo(x2, y2);
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(x2, y2);
        ctx.lineTo(x2 - head * Math.cos(angle - Math.PI / 6), y2 - head * Math.sin(angle - Math.PI / 6));
        ctx.lineTo(x2 - head * Math.cos(angle + Math.PI / 6), y2 - head * Math.sin(angle + Math.PI / 6));
        ctx.closePath();
        ctx.fill();
      }

      function drawScene() {
        const tokens = readThemeTokens();
        ctx.clearRect(0, 0, width, height);

        const minor = 28;
        const major = minor * 4;
        ctx.lineWidth = 1;
        ctx.globalAlpha = 0.7;
        ctx.strokeStyle = tokens.gridLine;
        ctx.beginPath();
        for (let x = 0; x < width; x += minor) {
          ctx.moveTo(x, 0);
          ctx.lineTo(x, height);
        }
        for (let y = 0; y < height; y += minor) {
          ctx.moveTo(0, y);
          ctx.lineTo(width, y);
        }
        ctx.stroke();

        ctx.lineWidth = 1.25;
        ctx.globalAlpha = 1;
        ctx.beginPath();
        for (let x = 0; x < width; x += major) {
          ctx.moveTo(x, 0);
          ctx.lineTo(x, height);
        }
        for (let y = 0; y < height; y += major) {
          ctx.moveTo(0, y);
          ctx.lineTo(width, y);
        }
        ctx.stroke();

        const cx = width * 0.78;
        const cy = Math.min(180, height * 0.14);
        const tiltAngle = Math.atan2(curY * height - cy, curX * width - cx) * 0.22;

        ctx.save();
        ctx.translate(cx, cy);
        ctx.rotate(tiltAngle);

        ctx.globalAlpha = 0.35;
        ctx.strokeStyle = tokens.accent;
        ctx.lineWidth = 1.2;
        ctx.setLineDash([5, 5]);
        ctx.beginPath();
        ctx.moveTo(-130, 0);
        ctx.lineTo(130, 0);
        ctx.moveTo(0, -110);
        ctx.lineTo(0, 110);
        ctx.stroke();
        ctx.setLineDash([]);

        ctx.globalAlpha = 0.65;
        ctx.fillStyle = tokens.accent;
        ctx.font = "600 11px Space Grotesk, sans-serif";
        ctx.fillText("x", 136, 4);
        ctx.fillText("y", 5, -112);

        ctx.globalAlpha = 0.55;
        ctx.strokeStyle = tokens.force;
        ctx.lineWidth = 1.4;
        ctx.beginPath();
        ctx.arc(0, 0, 42, -0.78, 0);
        ctx.stroke();
        ctx.globalAlpha = 0.8;
        ctx.fillStyle = tokens.force;
        ctx.fillText("θ", 48, -14);

        ctx.globalAlpha = 0.82;
        drawArrow(0, 0, 92, -92, tokens.force, 2);
        ctx.globalAlpha = 0.75;
        drawArrow(0, 0, -78, -46, tokens.reaction, 1.8);
        ctx.globalAlpha = 0.55;
        drawArrow(0, 0, 20, 84, tokens.guide, 1.6);

        ctx.globalAlpha = 1;
        ctx.restore();
      }

      function renderFrame() {
        tick += 0.012;
        if (!reducedMotion) {
          if (isTouch) {
            targetX = 0.74 + Math.sin(tick * 0.7) * 0.08;
            targetY = 0.16 + Math.cos(tick * 0.5) * 0.05;
          }
          curX += (targetX - curX) * 0.06;
          curY += (targetY - curY) * 0.06;
        }
        drawScene();
        if (!reducedMotion) {
          requestAnimationFrame(renderFrame);
        }
      }

      window.__redrawBlueprint = drawScene;
      resize();
      window.addEventListener("resize", () => {
        resize();
        if (reducedMotion) drawScene();
      });
      if (typeof ResizeObserver !== "undefined") {
        new ResizeObserver(syncIframeHeight).observe(document.body);
      }
      renderFrame();
    })();

    renderUnitStrips();
    renderDirectory();
  </script>
</body>
</html>
"""
    replacements = {
        "__BRAND_BADGE__": brand_badge_html,
        "__PROJECTS_JSON__": projects_json,
        "__UNITS_JSON__": units_json,
        "__ERROR_JSON__": error_json,
    }
    pattern = re.compile("|".join(re.escape(k) for k in replacements))
    return pattern.sub(lambda m: replacements[m.group(0)], template)


def main() -> None:
    inject_global_chrome_css()
    projects, load_error = load_projects()
    logo_uri = load_logo_data_uri()
    portal_html = build_portal_html(projects, logo_uri, load_error)

    # Scale component height dynamically across 5 stacked unit strips + Bento directory rows
    num_units = len(SYLLABUS_UNITS)
    rows = max(1, math.ceil(len(projects) / 3))
    estimated_height = 420 + (num_units * 390) + 220 + (rows * 330) + 240
    components.html(portal_html, height=estimated_height, scrolling=False)


if __name__ == "__main__":
    main()
