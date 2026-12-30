# Append hero CSS
part = '''
/* ───────────────── Hero Canvas ───────────────── */
.hero-canvas-wrapper {{
  position: relative;
  width: 100%;
  height: 420px;
  border-bottom: 1px solid var(--border-color);
  overflow: hidden;
}}
@media (max-width: 768px) {{ .hero-canvas-wrapper {{ height: 360px; }} }}

#blueprintCanvas {{
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  display: block;
  z-index: 1;
}}

.hero-overlay {{
  position: absolute;
  inset: 0;
  z-index: 2;
  display: flex;
  flex-direction: column;
  padding: 24px;
}}
@media (max-width: 768px) {{ .hero-overlay {{ padding: 16px; }} }}

/* Top Bar */
.hero-top-bar {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 12px;
}}

.institution-badge {{
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--accent-blue);
  background: var(--accent-blue-soft);
  border: 1px solid rgba(56, 189, 248, 0.3);
  padding: 6px 12px;
  border-radius: 999px;
}}
.institution-badge img {{ height: 22px; width: auto; }}
@media (max-width: 480px) {{ .institution-badge span {{ display: none; }} }}

.btn-submit-hero {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, var(--accent-blue), var(--accent-blue-hover));
  color: #080B12;
  font-size: 0.85rem;
  font-weight: 700;
  padding: 10px 18px;
  border-radius: var(--radius-md);
  border: none;
  cursor: pointer;
  transition: transform var(--transition), box-shadow var(--transition), filter var(--transition);
  box-shadow: 0 4px 16px rgba(56, 189, 248, 0.3);
  flex-shrink: 0;
}}
.btn-submit-hero:hover {{
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(56, 189, 248, 0.45);
  filter: brightness(1.08);
}}
.btn-submit-hero:focus-visible {{ outline: 2px solid var(--accent-blue); outline-offset: 2px; }}

/* Kicker */
.hero-kicker {{
  font-size: 0.8rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--text-secondary);
  margin-bottom: 6px;
}}

/* Headline */
.hero-headline {{
  font-family: "Space Grotesk", sans-serif;
  font-size: clamp(1.75rem, 3.5vw, 2.75rem);
  font-weight: 700;
  letter-spacing: -0.02em;
  text-transform: uppercase;
  color: var(--text-primary);
  line-height: 1.15;
  margin-bottom: 10px;
}}

/* Metadata Row */
.hero-meta {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px 16px;
  font-size: 0.85rem;
  color: var(--text-secondary);
  font-weight: 500;
}}
.hero-meta .dot {{ color: var(--text-muted); }}
@media (max-width: 480px) {{
  .hero-meta {{ font-size: 0.78rem; }}
  .hero-meta .dot {{ display: none; }}
  .hero-meta span {{ width: 100%; }}
}}
'''

with open('d:\\Code\\Mechanics_mam\\app.py', 'a', encoding='utf-8') as f:
    f.write(part)
print('Hero CSS appended')