#!/usr/bin/env python3
"""Apply Apple-inspired design optimization v2 - use actual current content"""
import re

with open('admin-demo.html', 'r', encoding='utf-8') as f:
    content = f.read()

count = 0

# Replacements based on ACTUAL current content
pairs = [
    # === ALERT CARDS ===
    ('''.alert-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius-12);
  padding: 14px; margin-bottom: 6px; cursor: pointer;
  transition: all 0.15s; position: relative;
}
.alert-card:hover { border-color: var(--accent); box-shadow: var(--shadow-card); }
.alert-card.active { border-color: var(--accent); box-shadow: 0 0 0 1px var(--accent); }''',
     '''.alert-card {
  background: var(--surface); border: none; border-radius: var(--radius-16);
  padding: 14px 16px; margin-bottom: 6px; cursor: pointer;
  transition: all 0.25s cubic-bezier(0.32, 0.72, 0, 1); position: relative;
  box-shadow: var(--shadow-xs);
}
.alert-card:hover { box-shadow: var(--shadow-sm); transform: translateY(-1px); }
.alert-card.active { box-shadow: var(--shadow-sm); background: var(--accent-soft); }'''),

    ('''.alert-card .alert-reason { font-size: 13px; color: var(--muted); line-height: 1.45; margin-bottom: 6px; }''',
     '''.alert-card .alert-reason { font-size: 13px; color: var(--ink-secondary); line-height: 1.45; margin-bottom: 6px; }'''),

    ('''.alert-card .alert-meta {
  font-size: 11px; color: var(--muted); display: flex; gap: 12px; margin-top: 6px;
}''',
     '''.alert-card .alert-meta {
  font-size: 11px; color: var(--ink-tertiary); display: flex; gap: 16px;
}'''),

    # === DETAIL ===
    ('''.detail-empty .empty-text { font-size: 14px; color: var(--muted); }''',
     '''.detail-empty .empty-text { font-size: 14px; font-weight: 500; color: var(--ink-tertiary); }'''),

    ('''.detail-content h3 {
  font-size: 15px; font-weight: 600; color: var(--ink);
  margin: 20px 0 10px;
}''',
     '''.detail-content h3 {
  font-size: 15px; font-weight: 600; color: var(--ink);
  font-family: var(--font-display); letter-spacing: -0.01em;
  margin: 24px 0 12px;
}'''),

    # === PATIENT INFO ===
    ('''.patient-info-bar {
  display: flex; align-items: center; gap: 14px; padding: 14px 20px;
  background: var(--surface); border-bottom: 1px solid var(--border);
}''',
     '''.patient-info-bar {
  display: flex; align-items: center; gap: 14px; padding: 16px 24px;
  background: var(--surface); border-bottom: 1px solid rgba(0,0,0,0.04);
}'''),

    ('''.patient-info-bar .pi-name {
  font-size: 18px; font-weight: 600; color: var(--ink);
}''',
     '''.patient-info-bar .pi-name {
  font-size: 18px; font-weight: 600; color: var(--ink);
  font-family: var(--font-display); letter-spacing: -0.02em;
}'''),

    ('''.patient-info-bar .pi-meta { font-size: 12px; color: var(--muted); margin-top: 2px; }''',
     '''.patient-info-bar .pi-meta { font-size: 12px; color: var(--ink-tertiary); margin-top: 2px; }'''),

    ('''.pi-badge.confirmed { background: var(--brand-soft); color: var(--brand); }
.pi-badge.needs-confirmation { background: var(--highlight-soft); color: var(--highlight); }''',
     '''.pi-badge.confirmed { background: rgba(46,139,87,0.06); color: var(--success); }
.pi-badge.needs-confirmation { background: var(--caution-soft); color: var(--caution); }'''),

    # === BUTTONS ===
    ('''.btn-sm {
  padding: 6px 14px; border-radius: var(--radius-8); font-size: 12px; font-weight: 500;
  cursor: pointer; font-family: var(--font-stack); border: 1px solid var(--border);
  background: var(--surface); transition: all 0.15s;
}''',
     '''.btn-sm {
  padding: 7px 16px; border-radius: var(--radius-12); font-size: 12px; font-weight: 590;
  cursor: pointer; font-family: var(--font-stack); border: none;
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.btn-primary { background: var(--accent); color: #fff; border-color: var(--accent); }
.btn-primary:hover { background: var(--accent-press); }''',
     '''.btn-primary { background: var(--accent); color: #fff; }
.btn-primary:hover { background: var(--accent-hover); }'''),

    ('''.btn-outline { background: transparent; color: var(--accent); border-color: var(--accent); }
.btn-outline:hover { background: var(--brand-soft); }''',
     '''.btn-outline { background: transparent; color: var(--accent); border: 1px solid rgba(23,107,82,0.25); }
.btn-outline:hover { background: var(--accent-soft); border-color: var(--accent); }'''),

    # === INFO GRID ===
    ('''.info-grid .info-label { color: var(--muted); }''',
     '''.info-grid .info-label { color: var(--ink-tertiary); }'''),

    ('''.info-grid .tube-tag {
  font-size: 11px; padding: 2px 8px; border-radius: var(--radius-full);
  background: var(--brand-soft); color: var(--accent);
}''',
     '''.info-grid .tube-tag {
  font-size: 11px; padding: 3px 10px; border-radius: var(--radius-full);
  background: var(--accent-soft); color: var(--accent); font-weight: 500;
}'''),

    # === SIGNAL BLOCK ===
    ('''.signal-block {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 14px; margin-bottom: 8px;
}''',
     '''.signal-block {
  background: var(--surface); border: none; border-radius: var(--radius-16);
  padding: 16px; margin-bottom: 10px;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.signal-block .signal-data { font-size: 11px; color: var(--muted); margin-bottom: 6px; }''',
     '''.signal-block .signal-data { font-size: 11px; color: var(--ink-tertiary); margin-bottom: 6px; }'''),

    ('''.signal-block .signal-trace {
  font-size: 12px; color: var(--ink); line-height: 1.5;
}''',
     '''.signal-block .signal-trace {
  font-size: 12px; color: var(--ink-secondary);
  padding: 8px 12px; background: rgba(0,0,0,0.02); border-radius: var(--radius-8);
  line-height: 1.5;
}'''),

    # === TUBE TREND CARD ===
    ('''.tube-trend-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 16px; margin-bottom: 10px;
}''',
     '''.tube-trend-card {
  background: var(--surface); border: none; border-radius: var(--radius-24);
  padding: 18px 20px; margin-bottom: 12px;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.mini-chart .bar { width: 100%; border-radius: 4px 4px 2px 2px; transition: height 0.3s; }''',
     '''.mini-chart .bar { width: 100%; border-radius: 4px 4px 2px 2px; transition: height 0.5s cubic-bezier(0.32, 0.72, 0, 1); }'''),

    ('''.mini-chart .bar-label { font-size: 10px; color: var(--muted); }''',
     '''.mini-chart .bar-label { font-size: 10px; color: var(--ink-tertiary); font-family: var(--font-mono); }'''),

    ('''.color-timeline .ct-label { font-size: 10px; color: var(--muted); }''',
     '''.color-timeline .ct-label { font-size: 10px; color: var(--ink-tertiary); font-family: var(--font-mono); }'''),

    # === TASK CARD ===
    ('''.task-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 12px 14px; margin-bottom: 6px;
}''',
     '''.task-card {
  background: var(--surface); border: none; border-radius: var(--radius-16);
  padding: 14px 16px; margin-bottom: 8px;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.task-card .task-note { font-size: 13px; color: var(--muted); line-height: 1.5; }''',
     '''.task-card .task-note { font-size: 13px; color: var(--ink-secondary); line-height: 1.5; }'''),

    ('''.task-card .task-meta { font-size: 11px; color: var(--muted); margin-top: 6px; }''',
     '''.task-card .task-meta { font-size: 11px; color: var(--ink-tertiary); margin-top: 6px; }'''),

    # === ASSESSMENT ===
    ('''.assessment-box {
  padding: 14px 18px; border-radius: var(--radius-12); margin-bottom: 12px;
  font-size: 13px; line-height: 1.65;
}
.assessment-box.green {
  background: var(--brand-soft); color: var(--accent); border: 1px solid var(--brand);
}
.assessment-box.yellow {
  background: var(--caution-soft); color: var(--caution); border: 1px solid var(--caution);
}
.assessment-box.red {
  background: var(--danger-soft); color: var(--danger); border: 1px solid var(--danger);
}''',
     '''.assessment-box {
  padding: 16px 20px; border-radius: var(--radius-24); margin-bottom: 14px;
  font-size: 13px; line-height: 1.65; border: none;
}
.assessment-box.green {
  background: rgba(46,139,87,0.06); color: var(--success);
}
.assessment-box.yellow {
  background: var(--caution-soft); color: var(--caution);
}
.assessment-box.red {
  background: var(--danger-soft); color: var(--danger);
}'''),

    ('''.assessment-box .assess-title { font-weight: 600; font-size: 14px; margin-bottom: 6px; }''',
     '''.assessment-box .assess-title { font-weight: 600; font-size: 14px; margin-bottom: 6px; font-family: var(--font-display); }'''),

    # === METRIC PILL ===
    ('''.metric-pill {
  flex: 1; background: var(--canvas); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 12px; text-align: center;
}''',
     '''.metric-pill {
  flex: 1; background: rgba(0,0,0,0.02); border: none;
  border-radius: var(--radius-16); padding: 14px; text-align: center;
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.metric-pill:hover { background: var(--brand-soft); }''',
     '''.metric-pill:hover { background: rgba(0,0,0,0.04); }'''),

    ('''.metric-pill .mp-label { font-size: 11px; color: var(--muted); margin-bottom: 4px; }''',
     '''.metric-pill .mp-label { font-size: 11px; color: var(--ink-tertiary); margin-bottom: 6px; text-transform: uppercase; letter-spacing: 0.04em; font-weight: 500; }'''),

    ('''.metric-pill .mp-value { font-size: 18px; font-weight: 600; color: var(--ink); }''',
     '''.metric-pill .mp-value { font-size: 18px; font-weight: 600; color: var(--ink); font-variant-numeric: tabular-nums; font-family: var(--font-mono); }'''),

    # === LLM PANEL ===
    ('''.llm-panel {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); margin-bottom: 14px; overflow: hidden;
}''',
     '''.llm-panel {
  background: var(--surface); border: none; border-radius: var(--radius-24);
  margin-bottom: 16px; overflow: hidden; box-shadow: var(--shadow-xs);
}'''),

    ('''.llm-panel-header {
  background: var(--accent); color: #fff; padding: 12px 18px;
  display: flex; align-items: center; gap: 8px; font-size: 14px; font-weight: 600;
}''',
     '''.llm-panel-header {
  background: linear-gradient(160deg, #176B52, #0F4D3A);
  color: #fff; padding: 14px 20px; display: flex; align-items: center; gap: 10px;
  font-size: 14px; font-weight: 600; font-family: var(--font-display); letter-spacing: -0.01em;
}'''),

    ('''.llm-insight {
  padding: 12px 14px; border-radius: var(--radius-8); font-size: 13px; line-height: 1.55;
  display: flex; gap: 10px; align-items: flex-start;
}''',
     '''.llm-insight {
  padding: 14px 16px; border-radius: var(--radius-16); font-size: 13px; line-height: 1.55;
  display: flex; gap: 12px; align-items: flex-start;
}'''),

    ('''.llm-footer {
  display: flex; align-items: center; gap: 8px; padding: 10px 18px;
  border-top: 1px solid var(--border); font-size: 11px; color: var(--muted);
}''',
     '''.llm-footer {
  display: flex; align-items: center; gap: 10px; padding: 12px 20px;
  border-top: 1px solid rgba(0,0,0,0.04); font-size: 11px; color: var(--ink-tertiary);
}'''),

    # === REMINDER CARD ===
    ('''.reminder-card {
  padding: 14px 18px; border-radius: var(--radius-12); border: 1px solid var(--border);
  background: var(--surface); display: flex; gap: 12px; align-items: flex-start;
}''',
     '''.reminder-card {
  padding: 16px 20px; border-radius: var(--radius-24); border: none;
  background: var(--surface); display: flex; gap: 14px; align-items: flex-start;
  box-shadow: var(--shadow-xs); transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.reminder-card:hover { border-color: var(--accent); }''',
     '''.reminder-card:hover { box-shadow: var(--shadow-sm); }'''),

    ('''.reminder-card .rm-icon {
  width: 36px; height: 36px; border-radius: var(--radius-12);
  display: flex; align-items: center; justify-content: center; font-size: 16px; flex-shrink: 0;
}''',
     '''.reminder-card .rm-icon {
  width: 38px; height: 38px; border-radius: var(--radius-16);
  display: flex; align-items: center; justify-content: center; font-size: 16px; flex-shrink: 0;
}'''),

    ('''.reminder-card .rm-meta { font-size: 11px; color: var(--muted); margin-top: 4px; display: flex; gap: 12px; }''',
     '''.reminder-card .rm-meta { font-size: 11px; color: var(--ink-tertiary); margin-top: 6px; display: flex; gap: 16px; }'''),

    ('''.reminder-card .rm-desc { font-size: 13px; color: var(--muted); line-height: 1.5; }''',
     '''.reminder-card .rm-desc { font-size: 13px; color: var(--ink-secondary); line-height: 1.5; }'''),

    ('''.reminder-card .rm-btn {
  padding: 6px 14px; border-radius: var(--radius-8); font-size: 12px; font-weight: 500;
  cursor: pointer; font-family: var(--font-stack); border: 1px solid var(--border);
  transition: all 0.15s;
}''',
     '''.reminder-card .rm-btn {
  padding: 8px 18px; border-radius: var(--radius-12); font-size: 12px; font-weight: 590;
  cursor: pointer; font-family: var(--font-stack); border: none;
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    # === STAT CARD ===
    ('''.stat-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 16px; display: flex; flex-direction: column; gap: 4px;
}''',
     '''.stat-card {
  background: var(--surface); border: none; border-radius: var(--radius-24);
  padding: 20px; display: flex; flex-direction: column; gap: 6px;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.stat-card .sc-label { font-size: 11px; color: var(--muted); }''',
     '''.stat-card .sc-label { font-size: 11px; color: var(--ink-tertiary); text-transform: uppercase; letter-spacing: 0.04em; font-weight: 500; }'''),

    ('''.stat-card .sc-value { font-size: 32px; font-weight: 600; color: var(--ink); }''',
     '''.stat-card .sc-value { font-size: 32px; font-weight: 600; color: var(--ink); font-variant-numeric: tabular-nums; font-family: var(--font-display); letter-spacing: -0.02em; }'''),

    # === DASHBOARD ===
    ('''.dashboard-panel {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 18px; flex: 1;
}''',
     '''.dashboard-panel {
  background: var(--surface); border: none; border-radius: var(--radius-24);
  padding: 20px; flex: 1; box-shadow: var(--shadow-xs);
}'''),

    ('''.dashboard-panel h4 {
  font-size: 14px; font-weight: 600; color: var(--ink);
  margin-bottom: 14px; display: flex; align-items: center; gap: 6px;
}''',
     '''.dashboard-panel h4 {
  font-size: 14px; font-weight: 600; color: var(--ink);
  font-family: var(--font-display); letter-spacing: -0.01em;
  margin-bottom: 16px; display: flex; align-items: center; gap: 8px;
}'''),

    # === RISK BARS ===
    ('''.risk-bar-item .risk-label { width: 40px; color: var(--muted); flex-shrink: 0; font-size: 12px; }''',
     '''.risk-bar-item .risk-label { width: 40px; color: var(--ink-tertiary); flex-shrink: 0; font-size: 12px; }'''),

    ('''.risk-bar-item .risk-fill { height: 100%; border-radius: 3px; transition: width 0.3s; }''',
     '''.risk-bar-item .risk-fill { height: 100%; border-radius: 3px; transition: width 0.6s cubic-bezier(0.32, 0.72, 0, 1); }'''),

    ('''.risk-bar-item .risk-count { font-weight: 600; color: var(--ink); min-width: 20px; text-align: right; }''',
     '''.risk-bar-item .risk-count { font-weight: 600; color: var(--ink); min-width: 24px; text-align: right; font-family: var(--font-mono); font-size: 12px; }'''),

    # === TREND ITEMS ===
    ('''.trend-item {
  display: flex; align-items: center; gap: 8px; font-size: 13px;
  padding: 8px 10px; border-radius: var(--radius-8); background: var(--canvas);
}''',
     '''.trend-item {
  display: flex; align-items: center; gap: 10px; font-size: 13px;
  padding: 10px 12px; border-radius: var(--radius-12); background: rgba(0,0,0,0.02);
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.trend-item:hover { background: var(--brand-soft); }''',
     '''.trend-item:hover { background: rgba(0,0,0,0.04); }'''),

    ('''.trend-item .ti-change { font-weight: 600; font-family: var(--font-mono); }''',
     '''.trend-item .ti-change { font-weight: 600; font-family: var(--font-mono); font-size: 12px; }'''),

    ('''.trend-item .ti-date { font-size: 11px; color: var(--muted); }''',
     '''.trend-item .ti-date { font-size: 11px; color: var(--ink-tertiary); font-family: var(--font-mono); }'''),

    # === TABLES ===
    ('''.cohort-table th {
  background: var(--canvas); padding: 8px 12px; text-align: left;
  font-weight: 600; color: var(--muted); font-size: 11px;
  border-bottom: 1px solid var(--border);
}''',
     '''.cohort-table th {
  background: transparent; padding: 10px 14px; text-align: left;
  font-weight: 600; color: var(--ink-tertiary); font-size: 11px;
  border-bottom: 1px solid rgba(0,0,0,0.04); text-transform: uppercase; letter-spacing: 0.04em;
}'''),

    ('''.cohort-table td {
  padding: 8px 12px; border-bottom: 1px solid var(--border); color: var(--ink);
}''',
     '''.cohort-table td {
  padding: 10px 14px; border-bottom: 1px solid rgba(0,0,0,0.04); color: var(--ink);
}'''),

    ('''.cohort-table tr:hover td { background: var(--brand-soft); }''',
     '''.cohort-table tr:hover td { background: rgba(0,0,0,0.015); }'''),

    ('''.record-table th {
  background: var(--canvas); padding: 8px 10px; text-align: left;
  font-weight: 600; color: var(--muted); font-size: 10px;
  border-bottom: 1px solid var(--border); white-space: nowrap;
}''',
     '''.record-table th {
  background: rgba(0,0,0,0.015); padding: 10px 12px; text-align: left;
  font-weight: 600; color: var(--ink-tertiary); font-size: 10px;
  border-bottom: 1px solid rgba(0,0,0,0.04); white-space: nowrap;
  text-transform: uppercase; letter-spacing: 0.04em;
}'''),

    ('''.record-table td {
  padding: 8px 10px; border-bottom: 1px solid var(--border);
  color: var(--ink); white-space: nowrap;
}''',
     '''.record-table td {
  padding: 10px 12px; border-bottom: 1px solid rgba(0,0,0,0.04);
  color: var(--ink); white-space: nowrap;
}'''),

    ('''.record-table tr:hover td { background: var(--brand-soft); }''',
     '''.record-table tr:hover td { background: rgba(0,0,0,0.015); }'''),

    ('''.record-table .vol-cell { font-weight: 600; }''',
     '''.record-table .vol-cell { font-weight: 600; font-variant-numeric: tabular-nums; font-family: var(--font-mono); }'''),

    # === DIVIDER ===
    ('''.divider-h { height: 1px; background: var(--border); margin: 16px 0; }''',
     '''.divider-h { height: 1px; background: rgba(0,0,0,0.04); margin: 20px 0; }'''),
]

for old, new in pairs:
    if old in content:
        content = content.replace(old, new)
        count += 1
    else:
        # Try to find similar text
        start_str = old.split('\n')[0].strip()
        if start_str in content:
            print(f"FIRST LINE FOUND but block differs: {start_str}")
        else:
            print(f"NOT FOUND: {start_str}")

print(f"\nApplied {count}/{len(pairs)} replacements")

with open('admin-demo.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
