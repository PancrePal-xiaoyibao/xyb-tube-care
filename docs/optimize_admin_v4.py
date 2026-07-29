#!/usr/bin/env python3
"""Final precise replacements"""
with open('admin-demo.html', 'r', encoding='utf-8') as f:
    content = f.read()

count = 0

pairs = [
    ('.detail-empty .empty-text { font-size: 14px; }',
     '.detail-empty .empty-text { font-size: 14px; font-weight: 500; color: var(--ink-tertiary); }'),

    ('''.task-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 14px; margin-bottom: 8px;
}''',
     '''.task-card {
  background: var(--surface); border: none; border-radius: var(--radius-16);
  padding: 14px 16px; margin-bottom: 8px;
  box-shadow: var(--shadow-xs);
}'''),

    ('.task-card .task-note { font-size: 13px; color: var(--ink); line-height: 1.4; }',
     '.task-card .task-note { font-size: 13px; color: var(--ink-secondary); line-height: 1.5; }'),

    ('.task-card .task-meta { font-size: 12px; color: var(--muted); margin-top: 4px; }',
     '.task-card .task-meta { font-size: 11px; color: var(--ink-tertiary); margin-top: 6px; }'),

    ('''.assessment-box {
  padding: 14px 16px; border-radius: var(--radius-12); margin-bottom: 12px;
  font-size: 13px; line-height: 1.6;
}''',
     '''.assessment-box {
  padding: 16px 20px; border-radius: var(--radius-24); margin-bottom: 14px;
  font-size: 13px; line-height: 1.65; border: none;
}'''),

    # add assessment-box color variants if they exist separately
    ('.assessment-box.green { background: var(--brand-soft); color: var(--accent); }',
     '.assessment-box.green { background: rgba(46,139,87,0.06); color: var(--success); }'),

    ('.assessment-box.yellow { background: var(--caution-soft); color: var(--caution); }',
     '.assessment-box.yellow { background: var(--caution-soft); color: var(--caution); }'),

    ('.assessment-box.red { background: var(--danger-soft); color: var(--danger); }',
     '.assessment-box.red { background: var(--danger-soft); color: var(--danger); }'),

    ('''.metric-pill {
  flex: 1; background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 12px; text-align: center;
}''',
     '''.metric-pill {
  flex: 1; background: rgba(0,0,0,0.02); border: none;
  border-radius: var(--radius-16); padding: 14px; text-align: center;
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('.metric-pill .mp-label { font-size: 12px; color: var(--muted); margin-bottom: 4px; }',
     '.metric-pill .mp-label { font-size: 11px; color: var(--ink-tertiary); margin-bottom: 6px; text-transform: uppercase; letter-spacing: 0.04em; font-weight: 500; }'),

    ('.metric-pill .mp-value { font-size: 18px; font-weight: 600; color: var(--ink); font-variant-numeric: tabular-nums; }',
     '.metric-pill .mp-value { font-size: 18px; font-weight: 600; color: var(--ink); font-variant-numeric: tabular-nums; font-family: var(--font-mono); }'),

    ('''.llm-panel {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); margin-bottom: 12px; overflow: hidden;
}''',
     '''.llm-panel {
  background: var(--surface); border: none; border-radius: var(--radius-24);
  margin-bottom: 16px; overflow: hidden; box-shadow: var(--shadow-xs);
}'''),

    ('''.llm-panel-header {
  background: linear-gradient(135deg, var(--accent), #0F4D3A);
  color: #fff; padding: 12px 16px; display: flex; align-items: center; gap: 8px;
  font-size: 14px; font-weight: 600;
}''',
     '''.llm-panel-header {
  background: linear-gradient(160deg, #176B52, #0F4D3A);
  color: #fff; padding: 14px 20px; display: flex; align-items: center; gap: 10px;
  font-size: 14px; font-weight: 600; font-family: var(--font-display); letter-spacing: -0.01em;
}'''),

    ('''.llm-insight {
  padding: 10px 14px; border-radius: var(--radius-8); font-size: 13px; line-height: 1.5;
  display: flex; gap: 10px; align-items: flex-start;
}''',
     '''.llm-insight {
  padding: 14px 16px; border-radius: var(--radius-16); font-size: 13px; line-height: 1.55;
  display: flex; gap: 12px; align-items: flex-start;
}'''),

    ('''.reminder-card {
  padding: 14px; border-radius: var(--radius-12); border: 1px solid var(--border);
  background: var(--surface); display: flex; gap: 12px; align-items: flex-start;
}''',
     '''.reminder-card {
  padding: 16px 20px; border-radius: var(--radius-24); border: none;
  background: var(--surface); display: flex; gap: 14px; align-items: flex-start;
  box-shadow: var(--shadow-xs); transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.reminder-card .rm-icon {
  width: 36px; height: 36px; border-radius: var(--radius-8);
  display: flex; align-items: center; justify-content: center; font-size: 18px; flex-shrink: 0;
}''',
     '''.reminder-card .rm-icon {
  width: 38px; height: 38px; border-radius: var(--radius-16);
  display: flex; align-items: center; justify-content: center; font-size: 16px; flex-shrink: 0;
}'''),

    ('.reminder-card .rm-desc { font-size: 13px; color: var(--muted); line-height: 1.4; }',
     '.reminder-card .rm-desc { font-size: 13px; color: var(--ink-secondary); line-height: 1.5; }'),

    ('''.reminder-card .rm-btn {
  padding: 6px 14px; border-radius: var(--radius-8); font-size: 12px; font-weight: 600;
  cursor: pointer; font-family: var(--font-stack); border: none;
}''',
     '''.reminder-card .rm-btn {
  padding: 8px 18px; border-radius: var(--radius-12); font-size: 12px; font-weight: 590;
  cursor: pointer; font-family: var(--font-stack); border: none;
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    # Add hover effects for buttons
    ('.btn-outline:hover { background: var(--brand-soft); }',
     '.btn-outline:hover { background: var(--accent-soft); border-color: var(--accent); }'),
]

for old, new in pairs:
    if old in content:
        content = content.replace(old, new)
        count += 1
    else:
        print(f"NOT FOUND: {old.split(chr(10))[0][:60]}")

print(f"\nApplied {count}/{len(pairs)} replacements")

with open('admin-demo.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Done!")
