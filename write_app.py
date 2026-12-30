import json

# Read the HTML template from index.html and adapt it for Streamlit
with open('d:\\Code\\Mechanics_mam\\index.html', 'r', encoding='utf-8') as f:
    html_template = f.read()

# We'll build the app.py in parts
part1 = '''"""
Engineering Mechanics Simulation Repository — Streamlit Portal
AISSMS College of Engineering, Pune — Dept. of Engineering Sciences & Humanities
AY 2026–27 (Sem-I) • Coordinator: Mrs. M. A. D'Cruz
"""
import json
import base64
import os
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# ──────────────────────────────────────────────────────────────
# Page config — edge-to-edge, dark theme
# ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Engineering Mechanics Simulation Repository | AISSMS COE",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ──────────────────────────────────────────────────────────────
# Global CSS — hide Streamlit chrome, set dark bg, remove padding
# ──────────────────────────────────────────────────────────────
GLOBAL_CSS = """
<style>
    /* Hide Streamlit default chrome */
    #MainMenu, header[data-testid="stHeader"], footer, .stDeployButton,
    .stAppToolbar, [data-testid="stDecoration"] { display: none !important; }

    /* Remove all default padding/margins */
    .stApp { background: #080B12 !important; }
    .block-container { padding: 0 !important; margin: 0 !important; max-width: 100% !important; }
    .main .block-container { padding: 0 !important; }

    /* Ensure the embedded component fills viewport */
    .stHtmlFrame { overflow: hidden !important; }
    .stHtmlFrame > div { overflow: hidden !important; }
</style>
"""
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
# Load projects.json with graceful error handling
# ──────────────────────────────────────────────────────────────
def load_projects(json_path: Path) -> list:
    """Load projects from JSON file with fallback on parse error."""
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("projects.json must be a JSON array")
        return data
    except (json.JSONDecodeError, FileNotFoundError, ValueError) as e:
        st.error(f"⚠️ Failed to load projects.json: {e}. Using embedded fallback data.")
        return FALLBACK_PROJECTS


# ──────────────────────────────────────────────────────────────
# Fallback data (matches projects.json exactly)
# ──────────────────────────────────────────────────────────────
FALLBACK_PROJECTS = [
    {
        "title": "Ladder Friction — Interactive 2D Equilibrium Solver",
        "topic": "Friction",
        "academicYear": "AY 2026-27",
        "description": "Symbolic static equilibrium solver and interactive Free Body Diagram generator for ladder friction numericals using Python, SymPy, Matplotlib, and Streamlit.",
        "team": "Adarsh Vijapure (26PAI003), Aaryan Dhonde (26AI002), Adwait Satkar (26AI006)",
        "guide": "Mrs. M. A. D'Cruz",
        "liveUrl": "https://ladder-friction.streamlit.app",
        "repoUrl": "https://github.com/adarshvijapure/Ladder-Friction",
        "featured": True
    },
    {
        "title": "[Sample Demo] Coplanar Force System — Resultant & Moment Calculator",
        "topic": "Equilibrium",
        "academicYear": "AY 2026-27",
        "description": "Interactive vector addition and Varignon's theorem visualizer for resolving concurrent and non-concurrent coplanar force systems with step-by-step equilibrium checks.",
        "team": "Sample Student 1 (26CE001), Sample Student 2 (26CE002), Sample Student 3 (26CE003)",
        "guide": "Mrs. M. A. D'Cruz",
        "liveUrl": "#",
        "repoUrl": "#",
        "featured": False
    },
    {
        "title": "[Sample Demo] Plane Truss Analyzer — Method of Joints Visualizer",
        "topic": "Trusses",
        "academicYear": "AY 2026-27",
        "description": "Determines support reactions and axial member forces (tension and compression) in determinate Warren and Pratt trusses with color-coded load diagrams.",
        "team": "Sample Student 4 (26ME010), Sample Student 5 (26ME011), Sample Student 6 (26ME012)",
        "guide": "Mrs. M. A. D'Cruz",
        "liveUrl": "#",
        "repoUrl": "#",
        "featured": False
    },
    {
        "title": "[Sample Demo] Projectile & Curvilinear Motion — Trajectory Simulator",
        "topic": "Kinematics",
        "academicYear": "AY 2026-27",
        "description": "Plots parabolic trajectories, velocity vectors, and normal-tangential acceleration components for particles launched on horizontal and inclined planes.",
        "team": "Sample Student 7 (26ET021), Sample Student 8 (26ET022), Sample Student 9 (26ET023)",
        "guide": "Mrs. M. A. D'Cruz",
        "liveUrl": "#",
        "repoUrl": "#",
        "featured": False
    }
]


# ──────────────────────────────────────────────────────────────
# Load college logo as base64 if available
# ──────────────────────────────────────────────────────────────
def load_logo_base64() -> str:
    """Return base64 data URI for college logo, or empty string."""
    assets_dir = Path("assets")
    for ext in (".png", ".jpg", ".jpeg"):
        logo_path = assets_dir / f"college_logo{ext}"
        if logo_path.exists():
            try:
                with open(logo_path, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode("utf-8")
                mime = "image/jpeg" if ext in (".jpg", ".jpeg") else "image/png"
                return f"data:{mime};base64,{b64}"
            except Exception:
                pass
    return ""
'''

with open('d:\\Code\\Mechanics_mam\\app.py', 'w', encoding='utf-8') as f:
    f.write(part1)
print("Part 1 written")