# Engineering Mechanics Simulation Repository

**AISSMS College of Engineering, Pune**  
**Dept. of Engineering Sciences & Humanities**  
**Academic Year: 2026–27 (Sem-I) • Coordinator: Mrs. M. A. D'Cruz**

A production-ready **Streamlit** portal (`app.py`, `projects.json`, `requirements.txt`, `README.md`) designed to showcase First-Year Engineering Mechanics student simulations with an interactive CAD blueprint hero, expand-on-hover featured strip, and instant client-side search & topic filtering.

---

## 1. Local Testing

1. Install Streamlit (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```
2. Run the portal locally:
   ```bash
   streamlit run app.py
   ```
3. Open the local URL shown in your terminal (typically `http://localhost:8501`).

> **Optional College Logo:** Place `college_logo.png` (or `.jpg` / `.jpeg`) inside an `assets/` folder (`assets/college_logo.png`), and `app.py` will automatically embed it in the top-left header badge.

---

## 2. Adding New Student Teams (`projects.json`)

All simulation cards and featured panels are loaded from `projects.json`. To add a new team or replace a `[Sample Demo]` entry, append or edit an object in `projects.json`:

```json
{
  "title": "Project Title",
  "topic": "Friction",
  "academicYear": "AY 2026-27",
  "description": "Concise 1–2 line summary of the simulation.",
  "team": "Student 1 (Roll No), Student 2 (Roll No)",
  "guide": "Mrs. M. A. D'Cruz",
  "liveUrl": "https://your-app.streamlit.app",
  "repoUrl": "https://github.com/username/repo-name",
  "featured": false
}
```

- **Supported `topic` values:** `Friction`, `Equilibrium`, `Trusses`, `Kinematics`.
- **Featured Strip:** Up to 4 entries with `"featured": true` appear in the top expand-on-hover **Featured Simulations** strip.
- **Featured Ladder Friction URL:** Update `"liveUrl"` on the first entry in `projects.json` if the final Streamlit Community Cloud URL changes.

---

## 3. Deploying on Streamlit Community Cloud

1. **Create a GitHub Repository:**
   - Sign in to your GitHub account and create a new **Public** repository (e.g., `engineering-mechanics-portal`).
2. **Upload Portal Files:**
   - Upload `app.py`, `projects.json`, `requirements.txt`, and `README.md` (plus `assets/college_logo.png` if used) to the repository root and commit to `main`.
3. **Deploy on Streamlit Community Cloud:**
   - Visit [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
   - Click **New app**, select your repository, branch (`main`), and main file path (`app.py`).
   - Click **Deploy!** — your portal will be live in ~1–2 minutes. Any future commits to `projects.json` will update the live site automatically.
