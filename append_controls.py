# Append directory controls CSS
part = '''
/* ───────────────── Directory Controls ───────────────── */
.directory-section {{
  padding: 32px 24px 56px;
}}
@media (max-width: 768px) {{ .directory-section {{ padding: 24px 16px 48px; }} }}

.controls-panel {{
  background: var(--bg-card);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-lg);
  padding: 20px;
  margin-bottom: 24px;
  display: flex;
  flex-direction: column;
  gap: 18px;
}}

.controls-top {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}}

.search-wrapper {{
  position: relative;
  flex: 1 1 320px;
  max-width: 560px;
}}
.search-icon {{
  position: absolute;
  left: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
  pointer-events: none;
}}
.search-input {{
  width: 100%;
  background: var(--bg-primary);
  color: var(--text-primary);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 12px 42px 12px 42px;
  font-size: 0.925rem;
  transition: border-color var(--transition), box-shadow var(--transition);
}}
.search-input::placeholder {{ color: var(--text-muted); }}
.search-input:focus {{
  outline: none;
  border-color: var(--accent-blue);
  box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.16);
}}
.search-clear {{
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
}}
.search-clear.visible {{ display: inline-flex; }}
.search-clear:hover {{ color: var(--text-primary); background: var(--border-color); }}

.stats-bar {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 0.875rem;
  color: var(--text-secondary);
  white-space: nowrap;
}}
.stats-pill {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: var(--bg-primary);
  border: 1px solid var(--border-color);
  padding: 6px 12px;
  border-radius: 999px;
  font-weight: 500;
}}
.stats-pill strong {{ color: var(--text-primary); font-weight: 700; }}

.filter-row {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  padding-top: 8px;
  border-top: 1px solid rgba(30, 41, 66, 0.7);
}}
.filter-label {{
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--text-muted);
  margin-right: 4px;
}}
.filter-pill {{
  background: var(--bg-primary);
  color: var(--text-secondary);
  border: 1px solid var(--border-color);
  border-radius: 999px;
  padding: 6px 14px;
  font-size: 0.85rem;
  font-weight: 500;
  cursor: pointer;
  transition: all var(--transition);
}}
.filter-pill:hover {{
  color: var(--text-primary);
  border-color: var(--border-hover);
  background: rgba(30, 41, 66, 0.5);
}}
.filter-pill.active {{
  background: var(--accent-blue-soft);
  color: var(--accent-blue);
  border-color: rgba(56, 189, 248, 0.5);
  font-weight: 600;
}}
.filter-pill:focus-visible {{ outline: 2px solid var(--accent-blue); outline-offset: 2px; }}
'''

with open('d:\\Code\\Mechanics_mam\\app.py', 'a', encoding='utf-8') as f:
    f.write(part)
print('Controls CSS appended')