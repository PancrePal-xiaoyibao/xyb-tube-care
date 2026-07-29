#!/usr/bin/env python3
"""Apply Apple-inspired design optimization to admin-demo.html"""
import re

with open('admin-demo.html', 'r', encoding='utf-8') as f:
    content = f.read()

replacements = [
    # === BODY ===
    ('''body {
  font-family: var(--font-stack);
  background: #E8EDEA;
  display: flex; justify-content: center; align-items: center;
  min-height: 100vh; padding: 24px;
  color: var(--ink);
}''',
    '''body {
  font-family: var(--font-stack);
  background: #E8ECEA;
  display: flex; justify-content: center; align-items: center;
  min-height: 100vh; padding: 32px;
  color: var(--ink);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}'''),

    # === SIDEBAR ===
    ('''.sidebar {
  width: 220px; background: var(--surface);
  border-right: 1px solid var(--border);
  display: flex; flex-direction: column; flex-shrink: 0;
}''',
    '''.sidebar {
  width: 230px; background: rgba(255,255,255,0.65);
  backdrop-filter: blur(24px);
  -webkit-backdrop-filter: blur(24px);
  border-right: 1px solid rgba(0,0,0,0.04);
  display: flex; flex-direction: column; flex-shrink: 0;
}'''),

    ('''.sidebar-logo {
  padding: 20px 18px 16px; display: flex; align-items: center; gap: 10px;
}''',
    '''.sidebar-logo {
  padding: 24px 20px 20px; display: flex; align-items: center; gap: 12px;
}'''),

    ('''.sidebar-logo .logo-icon {
  width: 36px; height: 36px; border-radius: var(--radius-12);
  background: var(--accent);
  display: flex; align-items: center; justify-content: center;
  color: #fff; font-size: 16px; font-weight: 700;
}''',
    '''.sidebar-logo .logo-icon {
  width: 38px; height: 38px; border-radius: var(--radius-16);
  background: linear-gradient(160deg, #176B52, #2D8B6F);
  display: flex; align-items: center; justify-content: center;
  color: #fff; font-size: 17px; font-weight: 700;
  font-family: var(--font-display);
  letter-spacing: -0.02em;
  box-shadow: 0 2px 12px rgba(23,107,82,0.2);
}'''),

    ('''.sidebar-logo .logo-text h3 {
  font-size: 14px; font-weight: 600; color: var(--ink);
}''',
    '''.sidebar-logo .logo-text h3 {
  font-size: 14px; font-weight: 600; color: var(--ink);
  font-family: var(--font-display); letter-spacing: -0.01em; line-height: 1.3;
}'''),

    ('''.sidebar-logo .logo-text .sub {
  font-size: 11px; color: var(--muted);
}''',
    '''.sidebar-logo .logo-text .sub {
  font-size: 11px; color: var(--ink-tertiary); font-weight: 500;
}'''),

    ('''.nav-section {
  padding: 18px 14px 4px; font-size: 11px; color: var(--muted);
  font-weight: 600;
}''',
    '''.nav-section {
  padding: 20px 10px 4px; font-size: 10px; color: var(--ink-tertiary);
  font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em;
}'''),

    ('''.nav-item {
  display: flex; align-items: center; gap: 10px; padding: 9px 14px;
  border-radius: var(--radius-8); font-size: 13px; font-weight: 500;
  color: var(--ink); cursor: pointer; border: none; background: none;
  font-family: var(--font-stack); transition: all 0.15s ease;
  text-align: left; width: 100%;
}''',
    '''.nav-item {
  display: flex; align-items: center; gap: 10px; padding: 8px 12px;
  border-radius: var(--radius-12); font-size: 13px; font-weight: 500;
  color: var(--ink-secondary); cursor: pointer; border: none; background: none;
  font-family: var(--font-stack); transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
  text-align: left; width: 100%;
}'''),

    ('''.nav-item:hover { background: var(--brand-soft); }''',
     '''.nav-item:hover { background: rgba(0,0,0,0.03); color: var(--ink); }'''),

    ('''.nav-item.active {
  background: var(--brand-soft); color: var(--accent); font-weight: 600;
}''',
    '''.nav-item.active {
  background: var(--accent-soft); color: var(--accent); font-weight: 590;
}'''),

    ('''.nav-item .nav-badge {
  margin-left: auto; font-size: 10px; padding: 2px 8px;
  border-radius: var(--radius-full); font-weight: 600;
}''',
    '''.nav-item .nav-badge {
  margin-left: auto; font-size: 10px; padding: 2px 7px;
  border-radius: var(--radius-full); font-weight: 600; font-family: var(--font-mono);
}'''),

    ('''.sidebar-footer {
  padding: 12px 16px; border-top: 1px solid var(--border);
  display: flex; align-items: center; gap: 10px;
}''',
    '''.sidebar-footer {
  padding: 14px 16px; border-top: 1px solid rgba(0,0,0,0.04);
  display: flex; align-items: center; gap: 10px;
}'''),

    ('''.sidebar-footer .user-avatar {
  width: 32px; height: 32px; border-radius: var(--radius-full);
  background: var(--brand);
  display: flex; align-items: center; justify-content: center;
  color: #fff; font-size: 13px; font-weight: 600;
}''',
    '''.sidebar-footer .user-avatar {
  width: 30px; height: 30px; border-radius: var(--radius-full);
  background: linear-gradient(160deg, #5EBB92, #2D8B6F);
  display: flex; align-items: center; justify-content: center;
  color: #fff; font-size: 12px; font-weight: 600;
  font-family: var(--font-display);
}'''),

    ('''.sidebar-footer .user-role { font-size: 11px; color: var(--muted); }''',
     '''.sidebar-footer .user-role { font-size: 11px; color: var(--ink-tertiary); white-space: nowrap; }'''),

    # === MAIN HEADER ===
    ('''.main-header {
  height: 52px; background: var(--surface);
  border-bottom: 1px solid var(--border);
  display: flex; align-items: center; padding: 0 20px; gap: 12px; flex-shrink: 0;
}''',
    '''.main-header {
  height: 52px; background: rgba(255,255,255,0.65);
  backdrop-filter: blur(24px);
  -webkit-backdrop-filter: blur(24px);
  border-bottom: 1px solid rgba(0,0,0,0.04);
  display: flex; align-items: center; padding: 0 24px; gap: 16px; flex-shrink: 0;
}'''),

    ('''.main-header .page-title {
  font-size: 17px; font-weight: 600; color: var(--ink);
  margin-right: auto;
}''',
    '''.main-header .page-title {
  font-size: 17px; font-weight: 600; color: var(--ink);
  font-family: var(--font-display); letter-spacing: -0.02em; margin-right: auto;
}'''),

    ('''.main-header .search-input {
  padding: 6px 12px; border: 1px solid var(--border);
  border-radius: var(--radius-8); font-size: 13px; width: 180px;
  font-family: var(--font-stack); outline: none;
  color: var(--ink); background: var(--canvas);
  transition: border-color 0.15s ease;
}''',
    '''.main-header .search-input {
  padding: 7px 14px; border: none; border-radius: var(--radius-12);
  font-size: 13px; width: 200px; font-family: var(--font-stack); outline: none;
  color: var(--ink); background: rgba(0,0,0,0.03);
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.main-header .search-input::placeholder { color: var(--muted); }
.main-header .search-input:focus { border-color: var(--accent); }''',
     '''.main-header .search-input::placeholder { color: var(--ink-tertiary); }
.main-header .search-input:focus { background: rgba(0,0,0,0.05); }'''),

    ('''.main-header .header-action {
  padding: 6px 12px; border-radius: var(--radius-8); font-size: 12px;
  border: 1px solid var(--border); background: var(--surface); cursor: pointer;
  color: var(--ink); font-family: var(--font-stack);
  font-weight: 500; transition: all 0.15s ease;
}''',
    '''.main-header .header-action {
  padding: 7px 14px; border-radius: var(--radius-12); font-size: 12px;
  border: none; background: rgba(0,0,0,0.03); cursor: pointer;
  color: var(--ink-secondary); font-family: var(--font-stack);
  font-weight: 500; transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.main-header .header-action:hover { background: var(--brand-soft); border-color: var(--accent); }''',
     '''.main-header .header-action:hover { background: rgba(0,0,0,0.06); color: var(--ink); }'''),

    # === FILTER TABS ===
    ('''.filter-tabs {
  display: flex; padding: 0 16px; background: var(--surface); gap: 0;
  border-bottom: 1px solid var(--border);
}''',
    '''.filter-tabs {
  display: flex; padding: 0 16px; background: var(--surface); gap: 2px;
  border-bottom: 1px solid rgba(0,0,0,0.04);
}'''),

    ('''.filter-tab {
  padding: 12px 14px; font-size: 13px; font-weight: 500; color: var(--muted);
  cursor: pointer; border: none; background: none;
  font-family: var(--font-stack); display: flex; align-items: center; gap: 6px;
  transition: all 0.15s ease; position: relative;
}''',
    '''.filter-tab {
  padding: 12px 14px; font-size: 13px; font-weight: 500; color: var(--ink-tertiary);
  cursor: pointer; border: none; background: none;
  font-family: var(--font-stack); display: flex; align-items: center; gap: 6px;
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1); position: relative;
}'''),

    ('''.filter-tab::after {
  content: ''; position: absolute; bottom: 0; left: 50%; transform: translateX(-50%);
  width: 0; height: 2px; background: var(--accent); border-radius: 1px;
  transition: width 0.2s ease;
}''',
    '''.filter-tab::after {
  content: ''; position: absolute; bottom: 0; left: 50%; transform: translateX(-50%);
  width: 0; height: 2px; background: var(--accent); border-radius: 1px;
  transition: width 0.25s cubic-bezier(0.32, 0.72, 0, 1);
}'''),

    ('''.filter-tab:hover { color: var(--ink); }''',
     '''.filter-tab:hover { color: var(--ink-secondary); }'''),

    ('''.filter-tab.active { color: var(--accent); font-weight: 600; }''',
     '''.filter-tab.active { color: var(--accent); font-weight: 590; }'''),

    ('''.filter-tab .count {
  font-size: 10px; padding: 1px 6px; border-radius: var(--radius-full);
  background: var(--brand-soft); color: var(--accent); font-weight: 600;
}''',
    '''.filter-tab .count {
  font-size: 10px; padding: 1px 6px; border-radius: var(--radius-full);
  background: var(--accent-soft); color: var(--accent); font-weight: 600;
  font-family: var(--font-mono);
}'''),

    # === SCROLLBARS ===
    ('''.inbox-list::-webkit-scrollbar { width: 4px; }
.inbox-list::-webkit-scrollbar-track { background: transparent; }
.inbox-list::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }''',
     '''.inbox-list::-webkit-scrollbar { width: 4px; }
.inbox-list::-webkit-scrollbar-track { background: transparent; }
.inbox-list::-webkit-scrollbar-thumb { background: rgba(0,0,0,0.08); border-radius: 2px; }'''),

    ('''.detail-panel::-webkit-scrollbar { width: 4px; }
.detail-panel::-webkit-scrollbar-track { background: transparent; }
.detail-panel::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }''',
     '''.detail-panel::-webkit-scrollbar { width: 4px; }
.detail-panel::-webkit-scrollbar-track { background: transparent; }
.detail-panel::-webkit-scrollbar-thumb { background: rgba(0,0,0,0.08); border-radius: 2px; }'''),

    # === ALERT CARDS ===
    ('''.alert-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 14px 16px; margin-bottom: 8px;
  cursor: pointer; transition: all 0.2s ease; position: relative;
}''',
    '''.alert-card {
  background: var(--surface); border: none; border-radius: var(--radius-16);
  padding: 14px 16px; margin-bottom: 6px; cursor: pointer;
  transition: all 0.25s cubic-bezier(0.32, 0.72, 0, 1); position: relative;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.alert-card:hover { border-color: var(--accent); box-shadow: var(--shadow-card); }
.alert-card.active { border-color: var(--accent); background: var(--brand-soft); }''',
     '''.alert-card:hover { box-shadow: var(--shadow-sm); transform: translateY(-1px); }
.alert-card.active { box-shadow: var(--shadow-sm); background: var(--accent-soft); }'''),

    ('''.alert-card .alert-reason { font-size: 13px; color: var(--muted); line-height: 1.45; margin-bottom: 6px; }''',
     '''.alert-card .alert-reason { font-size: 13px; color: var(--ink-secondary); line-height: 1.45; margin-bottom: 6px; }'''),

    ('''.alert-card .alert-meta {
  font-size: 11px; color: var(--muted);
  display: flex; gap: 16px;
}''',
    '''.alert-card .alert-meta {
  font-size: 11px; color: var(--ink-tertiary);
  display: flex; gap: 16px;
}'''),

    # === DETAIL ===
    ('''.detail-empty .empty-text { font-size: 14px; color: var(--muted); }''',
     '''.detail-empty .empty-text { font-size: 14px; font-weight: 500; color: var(--ink-tertiary); }'''),

    ('''.detail-content h3 {
  font-size: 15px; font-weight: 600; color: var(--ink);
  margin: 24px 0 12px;
}''',
    '''.detail-content h3 {
  font-size: 15px; font-weight: 600; color: var(--ink);
  font-family: var(--font-display); letter-spacing: -0.01em;
  margin: 24px 0 12px;
}'''),

    # === PATIENT INFO BAR ===
    ('''.patient-info-bar {
  display: flex; align-items: center; gap: 14px; padding: 16px 24px;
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
  padding: 7px 16px; border-radius: var(--radius-8); font-size: 12px; font-weight: 500;
  cursor: pointer; font-family: var(--font-stack); border: 1px solid var(--border);
  transition: all 0.15s ease;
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
  font-size: 11px; padding: 3px 10px; border-radius: var(--radius-full);
  background: var(--brand-soft); color: var(--accent);
}''',
    '''.info-grid .tube-tag {
  font-size: 11px; padding: 3px 10px; border-radius: var(--radius-full);
  background: var(--accent-soft); color: var(--accent); font-weight: 500;
}'''),

    # === SIGNAL BLOCK ===
    ('''.signal-block {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 16px; margin-bottom: 10px;
}''',
    '''.signal-block {
  background: var(--surface); border: none; border-radius: var(--radius-16);
  padding: 16px; margin-bottom: 10px;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.signal-block .signal-data { font-size: 11px; color: var(--muted); margin-bottom: 6px; }''',
     '''.signal-block .signal-data { font-size: 11px; color: var(--ink-tertiary); margin-bottom: 6px; }'''),

    ('''.signal-block .signal-trace {
  font-size: 12px; color: var(--ink);
  padding: 8px 12px; background: var(--canvas); border-radius: var(--radius-8);
  line-height: 1.5;
}''',
    '''.signal-block .signal-trace {
  font-size: 12px; color: var(--ink-secondary);
  padding: 8px 12px; background: rgba(0,0,0,0.02); border-radius: var(--radius-8);
  line-height: 1.5;
}'''),

    # === TUBE TREND CARD ===
    ('''.tube-trend-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 18px 20px; margin-bottom: 12px;
}''',
    '''.tube-trend-card {
  background: var(--surface); border: none; border-radius: var(--radius-24);
  padding: 18px 20px; margin-bottom: 12px;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.mini-chart .bar { width: 100%; border-radius: 4px 4px 2px 2px; transition: height 0.3s ease; }''',
     '''.mini-chart .bar { width: 100%; border-radius: 4px 4px 2px 2px; transition: height 0.5s cubic-bezier(0.32, 0.72, 0, 1); }'''),

    ('''.mini-chart .bar-label { font-size: 10px; color: var(--muted); }''',
     '''.mini-chart .bar-label { font-size: 10px; color: var(--ink-tertiary); font-family: var(--font-mono); }'''),

    ('''.color-timeline .ct-label { font-size: 10px; color: var(--muted); }''',
     '''.color-timeline .ct-label { font-size: 10px; color: var(--ink-tertiary); font-family: var(--font-mono); }'''),

    # === TASK CARD ===
    ('''.task-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 14px 16px; margin-bottom: 8px;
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

    # === ASSESSMENT BOX ===
    ('''.assessment-box {
  padding: 16px 20px; border-radius: var(--radius-12); margin-bottom: 14px;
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
  border-radius: var(--radius-12); padding: 14px; text-align: center;
}''',
    '''.metric-pill {
  flex: 1; background: rgba(0,0,0,0.02); border: none;
  border-radius: var(--radius-16); padding: 14px; text-align: center;
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.metric-pill:hover { background: var(--brand-soft); }''',
     '''.metric-pill:hover { background: rgba(0,0,0,0.04); }'''),

    ('''.metric-pill .mp-label { font-size: 11px; color: var(--muted); margin-bottom: 6px; }''',
     '''.metric-pill .mp-label { font-size: 11px; color: var(--ink-tertiary); margin-bottom: 6px; text-transform: uppercase; letter-spacing: 0.04em; font-weight: 500; }'''),

    ('''.metric-pill .mp-value { font-size: 18px; font-weight: 600; color: var(--ink); }''',
     '''.metric-pill .mp-value { font-size: 18px; font-weight: 600; color: var(--ink); font-variant-numeric: tabular-nums; font-family: var(--font-mono); }'''),

    # === LLM PANEL ===
    ('''.llm-panel {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); margin-bottom: 16px; overflow: hidden;
}''',
    '''.llm-panel {
  background: var(--surface); border: none; border-radius: var(--radius-24);
  margin-bottom: 16px; overflow: hidden; box-shadow: var(--shadow-xs);
}'''),

    ('''.llm-panel-header {
  background: var(--accent); color: #fff; padding: 14px 20px;
  display: flex; align-items: center; gap: 10px;
  font-size: 14px; font-weight: 600;
}''',
    '''.llm-panel-header {
  background: linear-gradient(160deg, #176B52, #0F4D3A);
  color: #fff; padding: 14px 20px; display: flex; align-items: center; gap: 10px;
  font-size: 14px; font-weight: 600; font-family: var(--font-display); letter-spacing: -0.01em;
}'''),

    ('''.llm-insight {
  padding: 14px 16px; border-radius: var(--radius-8); font-size: 13px; line-height: 1.55;
  display: flex; gap: 12px; align-items: flex-start;
}''',
    '''.llm-insight {
  padding: 14px 16px; border-radius: var(--radius-16); font-size: 13px; line-height: 1.55;
  display: flex; gap: 12px; align-items: flex-start;
}'''),

    ('''.llm-footer {
  display: flex; align-items: center; gap: 10px; padding: 12px 20px;
  border-top: 1px solid var(--border); font-size: 11px; color: var(--muted);
}''',
    '''.llm-footer {
  display: flex; align-items: center; gap: 10px; padding: 12px 20px;
  border-top: 1px solid rgba(0,0,0,0.04); font-size: 11px; color: var(--ink-tertiary);
}'''),

    # === REMINDER CARD ===
    ('''.reminder-card {
  padding: 16px 20px; border-radius: var(--radius-12); border: 1px solid var(--border);
  background: var(--surface); display: flex; gap: 14px; align-items: flex-start;
}''',
    '''.reminder-card {
  padding: 16px 20px; border-radius: var(--radius-24); border: none;
  background: var(--surface); display: flex; gap: 14px; align-items: flex-start;
  box-shadow: var(--shadow-xs); transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.reminder-card:hover { border-color: var(--accent); }''',
     '''.reminder-card:hover { box-shadow: var(--shadow-sm); }'''),

    ('''.reminder-card .rm-icon {
  width: 40px; height: 40px; border-radius: var(--radius-12);
  display: flex; align-items: center; justify-content: center; font-size: 18px; flex-shrink: 0;
}''',
    '''.reminder-card .rm-icon {
  width: 38px; height: 38px; border-radius: var(--radius-16);
  display: flex; align-items: center; justify-content: center; font-size: 16px; flex-shrink: 0;
}'''),

    ('''.reminder-card .rm-meta { font-size: 11px; color: var(--muted); margin-top: 6px; display: flex; gap: 16px; }''',
     '''.reminder-card .rm-meta { font-size: 11px; color: var(--ink-tertiary); margin-top: 6px; display: flex; gap: 16px; }'''),

    ('''.reminder-card .rm-desc { font-size: 13px; color: var(--muted); line-height: 1.5; }''',
     '''.reminder-card .rm-desc { font-size: 13px; color: var(--ink-secondary); line-height: 1.5; }'''),

    ('''.reminder-card .rm-btn {
  padding: 8px 18px; border-radius: var(--radius-8); font-size: 12px; font-weight: 500;
  cursor: pointer; font-family: var(--font-stack); border: 1px solid var(--border);
  transition: all 0.15s ease;
}''',
    '''.reminder-card .rm-btn {
  padding: 8px 18px; border-radius: var(--radius-12); font-size: 12px; font-weight: 590;
  cursor: pointer; font-family: var(--font-stack); border: none;
  transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    # === STAT CARD ===
    ('''.stat-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 20px;
  display: flex; flex-direction: column; gap: 6px;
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

    # === DASHBOARD PANEL ===
    ('''.dashboard-panel {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 20px; flex: 1;
}''',
    '''.dashboard-panel {
  background: var(--surface); border: none; border-radius: var(--radius-24);
  padding: 20px; flex: 1; box-shadow: var(--shadow-xs);
}'''),

    ('''.dashboard-panel h4 {
  font-size: 14px; font-weight: 600; color: var(--ink);
  margin-bottom: 16px; display: flex; align-items: center; gap: 8px;
}''',
    '''.dashboard-panel h4 {
  font-size: 14px; font-weight: 600; color: var(--ink);
  font-family: var(--font-display); letter-spacing: -0.01em;
  margin-bottom: 16px; display: flex; align-items: center; gap: 8px;
}'''),

    # === RISK BARS ===
    ('''.risk-bar-item .risk-label { width: 40px; color: var(--muted); flex-shrink: 0; }''',
     '''.risk-bar-item .risk-label { width: 40px; color: var(--ink-tertiary); flex-shrink: 0; font-size: 12px; }'''),

    ('''.risk-bar-item .risk-fill { height: 100%; border-radius: 3px; transition: width 0.3s ease; }''',
     '''.risk-bar-item .risk-fill { height: 100%; border-radius: 3px; transition: width 0.6s cubic-bezier(0.32, 0.72, 0, 1); }'''),

    ('''.risk-bar-item .risk-count { font-weight: 600; color: var(--ink); min-width: 24px; text-align: right; }''',
     '''.risk-bar-item .risk-count { font-weight: 600; color: var(--ink); min-width: 24px; text-align: right; font-family: var(--font-mono); font-size: 12px; }'''),

    # === TREND ITEM ===
    ('''.trend-item {
  display: flex; align-items: center; gap: 10px; font-size: 13px;
  padding: 10px 12px; border-radius: var(--radius-8); background: var(--canvas);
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
  background: var(--canvas); padding: 10px 14px; text-align: left;
  font-weight: 600; color: var(--muted); font-size: 11px;
  border-bottom: 1px solid var(--border);
}''',
    '''.cohort-table th {
  background: transparent; padding: 10px 14px; text-align: left;
  font-weight: 600; color: var(--ink-tertiary); font-size: 11px;
  border-bottom: 1px solid rgba(0,0,0,0.04); text-transform: uppercase; letter-spacing: 0.04em;
}'''),

    ('''.cohort-table td {
  padding: 10px 14px; border-bottom: 1px solid var(--border);
  color: var(--ink);
}''',
    '''.cohort-table td {
  padding: 10px 14px; border-bottom: 1px solid rgba(0,0,0,0.04);
  color: var(--ink);
}'''),

    ('''.cohort-table tr:hover td { background: var(--brand-soft); }''',
     '''.cohort-table tr:hover td { background: rgba(0,0,0,0.015); }'''),

    ('''.record-table th {
  background: var(--canvas); padding: 10px 12px; text-align: left;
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
  padding: 10px 12px; border-bottom: 1px solid var(--border);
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
    ('''.divider-h { height: 1px; background: var(--border); margin: 20px 0; }''',
     '''.divider-h { height: 1px; background: rgba(0,0,0,0.04); margin: 20px 0; }'''),
]

count = 0
for old, new in replacements:
    if old in content:
        content = content.replace(old, new)
        count += 1
    else:
        print(f"WARNING: Not found: {old[:60]}...")

print(f"Applied {count}/{len(replacements)} replacements")

with open('admin-demo.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
