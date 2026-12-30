# Append accordion CSS and HTML structure
part = '''
/* ───────────────── Featured Accordion Strip ───────────────── */
.featured-strip {{
  position: relative;
  z-index: 10;
  margin-top: -60px;
  padding: 0 24px 32px;
}}
@media (max-width: 768px) {{ .featured-strip {{ margin-top: -20px; padding: 0 16px 24px; }} }}

.featured-label {{
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent-red);
  margin-bottom: 16px;
  padding-left: 4px;
}}

.featured-accordion {{
  display: flex;
  gap: 8px;
  height: 360px;
  border-radius: var(--radius-lg);
  overflow: hidden;
  background: var(--bg-card);
  border: 1px solid var(--border-color);
  box-shadow: var(--shadow-card);
}}
@media (max-width: 1024px) {{ .featured-accordion {{ height: 320px; }} }}
@media (max-width: 768px) {{
  .featured-accordion {{
    flex-direction: column;
    height: auto;
    min-height: 360px;
  }}
}}

.featured-panel {{
  flex: 1;
  position: relative;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  transition: flex var(--transition-slow), min-width var(--transition-slow);
  min-width: 0;
  background: var(--bg-card);
}}
.featured-panel:hover,
.featured-panel:focus-within,
.featured-panel.active {{
  flex: 4.5;
}}
@media (max-width: 768px) {{
  .featured-panel:hover,
  .featured-panel:focus-within,
  .featured-panel.active {{
    flex: 1;
    min-height: 380px;
  }}
}}

/* Panel 1 (Featured) open by default on desktop */
@media (min-width: 769px) {{
  .featured-panel:first-child {{ flex: 4.5; }}
  .featured-panel:not(:first-child) {{ flex: 1; }}
}}

.panel-collapsed {{
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 24px;
  text-align: center;
  cursor: pointer;
  transition: opacity var(--transition);
}}
.featured-panel.active .panel-collapsed,
.featured-panel:hover .panel-collapsed {{ opacity: 0; pointer-events: none; }}

.panel-index {{
  font-family: "Space Grotesk", sans-serif;
  font-size: 2.5rem;
  font-weight: 700;
  color: var(--accent-blue);
  opacity: 0.7;
  line-height: 1;
}}
.panel-topic {{
  writing-mode: vertical-rl;
  text-orientation: mixed;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--text-secondary);
  transform: rotate(180deg);
}}
.panel-title-short {{
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-primary);
  max-width: 100%;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}}

.panel-expanded {{
  position: absolute;
  inset: 0;
  padding: 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  opacity: 0;
  pointer-events: none;
  transition: opacity var(--transition-slow);
}}
.featured-panel.active .panel-expanded,
.featured-panel:hover .panel-expanded {{
  opacity: 1;
  pointer-events: auto;
}}
@media (max-width: 768px) {{
  .panel-expanded {{ opacity: 1; pointer-events: auto; }}
  .featured-panel:not(:first-child) .panel-expanded {{ opacity: 0; }}
  .featured-panel.active .panel-expanded {{ opacity: 1; }}
}}

.expanded-content {{
  display: flex;
  flex-direction: column;
  gap: 16px;
  flex: 1;
  overflow-y: auto;
  padding-right: 8px;
}}
.expanded-content::-webkit-scrollbar {{ width: 6px; }}
.expanded-content::-webkit-scrollbar-thumb {{ background: var(--border-hover); border-radius: 3px; }}

.schematic-wrapper {{
  width: 100%;
  aspect-ratio: 4 / 3;
  background: linear-gradient(180deg, rgba(56, 189, 248, 0.03), transparent);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  overflow: hidden;
  position: relative;
}}
.schematic-svg {{ width: 100%; height: 100%; display: block; }}

.expanded-title {{
  font-family: "Space Grotesk", sans-serif;
  font-size: 1.15rem;
  font-weight: 700;
  color: var(--text-primary);
  line-height: 1.3;
}}
.expanded-desc {{
  font-size: 0.88rem;
  color: var(--text-secondary);
  line-height: 1.55;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}}
.expanded-meta {{
  display: flex;
  flex-direction: column;
  gap: 8px;
  font-size: 0.8rem;
  color: var(--text-secondary);
}}
.meta-row {{
  display: flex;
  align-items: flex-start;
  gap: 8px;
}}
.meta-label {{ color: var(--text-muted); font-weight: 500; white-space: nowrap; }}
.meta-value {{ color: var(--text-primary); font-weight: 500; }}

.btn-launch-featured {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  width: 100%;
  background: linear-gradient(135deg, var(--accent-blue), var(--accent-blue-hover));
  color: #080B12;
  font-size: 0.88rem;
  font-weight: 700;
  padding: 12px 16px;
  border-radius: var(--radius-md);
  border: none;
  cursor: pointer;
  transition: transform var(--transition), box-shadow var(--transition), filter var(--transition);
  box-shadow: 0 4px 16px rgba(56, 189, 248, 0.3);
  margin-top: auto;
}}
.btn-launch-featured:hover {{
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(56, 189, 248, 0.45);
  filter: brightness(1.08);
}}
.btn-launch-featured:focus-visible {{ outline: 2px solid var(--accent-blue); outline-offset: 2px; }}
.btn-launch-featured:disabled {{
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
  box-shadow: none;
}}
'''

with open('d:\\Code\\Mechanics_mam\\app.py', 'a', encoding='utf-8') as f:
    f.write(part)
print('Accordion CSS appended')