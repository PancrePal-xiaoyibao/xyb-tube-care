#!/usr/bin/env python3
"""Apple-inspired design optimization for miniprogram-demo.html"""
with open('miniprogram-demo.html', 'r', encoding='utf-8') as f:
    content = f.read()

count = 0

pairs = [
    # === TOKENS ===
    ('''/* ===== Design Tokens ===== */
:root {
  --accent: #176B52;
  --accent-press: #125642;
  --accent-disabled: #B5CCC1;
  --brand: #5EBB92;
  --brand-soft: rgba(94,187,146,0.12);
  --canvas: #F7FAF8;
  --surface: #FFFFFF;
  --ink: #1A1F1C;
  --muted: #5B6B63;
  --border: #DDE8E2;
  --caution: #9A641C;
  --caution-soft: #FDF3E5;
  --danger: #A4473D;
  --highlight: #E07B5E;
  --highlight-soft: #FDF0EC;
  --radius-8: 8px;
  --radius-12: 12px;
  --radius-16: 16px;
  --radius-24: 24px;
  --radius-full: 999px;
  --shadow-sheet: 0 12px 32px rgba(23,107,82,0.12);
  --shadow-bar: 0 -4px 16px rgba(23,107,82,0.06);
  --font-stack: -apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Helvetica Neue", "Microsoft YaHei", sans-serif;
}''',
     '''/* ===== Apple-Inspired Design Tokens ===== */
:root {
  --accent: #176B52;
  --accent-hover: #0F4D3A;
  --accent-press: #125642;
  --accent-disabled: #B5CCC1;
  --accent-soft: rgba(23,107,82,0.06);
  --brand: #5EBB92;
  --brand-soft: rgba(94,187,146,0.08);
  --canvas: #F5F5F7;
  --surface: #FFFFFF;
  --surface-raised: #FAFAFA;
  --ink: #1D1D1F;
  --ink-secondary: #6E6E73;
  --ink-tertiary: #AEAEB2;
  --ink-quaternary: #D2D2D7;
  --muted: #6E6E73;
  --border: rgba(0,0,0,0.06);
  --border-strong: rgba(0,0,0,0.1);
  --caution: #B0721A;
  --caution-soft: #FDF5E6;
  --danger: #C2463D;
  --danger-soft: #FEF0EF;
  --success: #2E8B57;
  --highlight: #E07B5E;
  --highlight-soft: #FDF0EC;
  --radius-8: 8px;
  --radius-12: 12px;
  --radius-16: 16px;
  --radius-24: 24px;
  --radius-full: 999px;
  --shadow-xs: 0 1px 3px rgba(0,0,0,0.04);
  --shadow-sm: 0 2px 12px rgba(0,0,0,0.06);
  --shadow-md: 0 4px 24px rgba(0,0,0,0.08);
  --shadow-sheet: 0 12px 48px rgba(0,0,0,0.12);
  --shadow-bar: 0 -4px 20px rgba(0,0,0,0.06);
  --font-stack: -apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Helvetica Neue", "Microsoft YaHei", sans-serif;
  --font-display: -apple-system, BlinkMacSystemFont, "SF Pro Display", "PingFang SC", "Helvetica Neue", sans-serif;
  --font-mono: "SF Mono", "SFMono-Regular", ui-monospace, Menlo, Monaco, Consolas, monospace;
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --spring: cubic-bezier(0.32, 0.72, 0, 1);
}'''),

    # === BODY ===
    ('''body {
  font-family: var(--font-stack);
  display: flex; justify-content: center; align-items: center;
  min-height: 100vh; background: #E8EDEA; padding: 16px;
  box-sizing: border-box;
}''',
     '''body {
  font-family: var(--font-stack);
  display: flex; justify-content: center; align-items: center;
  min-height: 100vh; background: #E8ECEA; padding: 32px;
  box-sizing: border-box;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}'''),

    # === PHONE FRAME ===
    ('''.phone {
  width: 390px; height: 844px; max-height: calc(100vh - 32px);
  background: var(--canvas);
  border-radius: 44px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.18), 0 0 0 3px #1A1F1C;
  overflow: hidden; position: relative;
  display: flex; flex-direction: column;
}''',
     '''.phone {
  width: 390px; height: 844px; max-height: calc(100vh - 64px);
  background: var(--canvas);
  border-radius: 44px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.15), 0 0 0 2px rgba(0,0,0,0.15);
  overflow: hidden; position: relative;
  display: flex; flex-direction: column;
}'''),

    # === STATUS BAR ===
    ('''.status-bar {
  height: 54px; background: var(--surface);
  display: flex; align-items: flex-end; justify-content: space-between;
  padding: 0 28px 8px; font-size: 12px; font-weight: 600;
  color: var(--ink); flex-shrink: 0;
}''',
     '''.status-bar {
  height: 54px; background: rgba(255,255,255,0.85);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  display: flex; align-items: flex-end; justify-content: space-between;
  padding: 0 28px 8px; font-size: 12px; font-weight: 600;
  color: var(--ink); flex-shrink: 0;
}'''),

    # === PAGE HEADER ===
    ('''.page-header {
  background: var(--surface); padding: 16px 16px 12px;
  display: flex; align-items: center; gap: 10px; flex-shrink: 0;
  border-bottom: 1px solid var(--border);
}''',
     '''.page-header {
  background: rgba(255,255,255,0.85);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  padding: 16px 16px 12px;
  display: flex; align-items: center; gap: 10px; flex-shrink: 0;
  border-bottom: 1px solid rgba(0,0,0,0.04);
}'''),

    ('''.page-header .greeting .hi { font-size: 13px; color: var(--muted); }''',
     '''.page-header .greeting .hi { font-size: 13px; color: var(--ink-tertiary); }'''),

    ('''.page-header .greeting .name { font-size: 16px; font-weight: 600; color: var(--ink); }''',
     '''.page-header .greeting .name { font-size: 17px; font-weight: 600; color: var(--ink); font-family: var(--font-display); letter-spacing: -0.02em; }'''),

    ('''.page-header .date { font-size: 13px; color: var(--muted); }''',
     '''.page-header .date { font-size: 13px; color: var(--ink-tertiary); }'''),

    # === ENCOURAGEMENT ===
    ('''.encouragement {
  background: var(--brand-soft); border-radius: var(--radius-12);
  padding: 12px 14px; display: flex; align-items: center; gap: 10px;
}''',
     '''.encouragement {
  background: rgba(23,107,82,0.04); border-radius: var(--radius-16);
  padding: 14px 16px; display: flex; align-items: center; gap: 10px;
}'''),

    # === TUBE CARDS ===
    ('''.tube-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-16); padding: 14px 16px;
  display: flex; align-items: center; gap: 12px;
}''',
     '''.tube-card {
  background: var(--surface); border: none; border-radius: var(--radius-20);
  padding: 16px 18px; display: flex; align-items: center; gap: 12px;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.tube-card .tube-label { font-size: 13px; color: var(--muted); margin-bottom: 2px; }''',
     '''.tube-card .tube-label { font-size: 12px; color: var(--ink-tertiary); margin-bottom: 2px; text-transform: uppercase; letter-spacing: 0.04em; font-weight: 500; }'''),

    ('''.tube-card .tube-volume { font-size: 32px; font-weight: 600; color: var(--ink); line-height: 1; font-variant-numeric: tabular-nums; }''',
     '''.tube-card .tube-volume { font-size: 34px; font-weight: 600; color: var(--ink); line-height: 1; font-variant-numeric: tabular-nums; font-family: var(--font-display); letter-spacing: -0.02em; }'''),

    ('''.tube-card .tube-unit { font-size: 13px; color: var(--muted); }''',
     '''.tube-card .tube-unit { font-size: 13px; color: var(--ink-tertiary); }'''),

    ('''.tube-card .tube-meta { display: flex; gap: 10px; margin-top: 4px; align-items: center; }''',
     '''.tube-card .tube-meta { display: flex; gap: 12px; margin-top: 6px; align-items: center; }'''),

    ('''.tube-card .trend-down { color: var(--accent); font-size: 13px; font-weight: 500; }''',
     '''.tube-card .trend-down { color: var(--success); font-size: 13px; font-weight: 500; }'''),

    ('''.tube-card .trend-up { color: var(--caution); font-size: 13px; font-weight: 500; }''',
     '''.tube-card .trend-up { color: var(--caution); font-size: 13px; font-weight: 500; }'''),

    # === STATUS ITEMS ===
    ('''.status-item {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 14px;
  display: flex; flex-direction: column; gap: 6px;
}''',
     '''.status-item {
  background: var(--surface); border: none; border-radius: var(--radius-16);
  padding: 16px; display: flex; flex-direction: column; gap: 6px;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.status-item .status-label { font-size: 13px; color: var(--muted); }''',
     '''.status-item .status-label { font-size: 12px; color: var(--ink-tertiary); }'''),

    ('''.status-item .status-value { font-size: 16px; font-weight: 600; color: var(--ink); }''',
     '''.status-item .status-value { font-size: 17px; font-weight: 600; color: var(--ink); font-family: var(--font-display); }'''),

    ('''.status-item .status-value.caution { color: var(--caution); }''',
     '''.status-item .status-value.caution { color: var(--caution); }'''),

    ('''.status-item .status-value.good { color: var(--accent); }''',
     '''.status-item .status-value.good { color: var(--success); }'''),

    # === CAUTION CARD ===
    ('''.caution-card {
  background: var(--caution-soft); border: 1px solid rgba(154,100,28,0.2);
  border-radius: var(--radius-12); padding: 14px 16px;
  display: flex; align-items: flex-start; gap: 10px;
}''',
     '''.caution-card {
  background: var(--caution-soft); border: none;
  border-radius: var(--radius-16); padding: 14px 16px;
  display: flex; align-items: flex-start; gap: 10px;
}'''),

    # === PRIMARY CTA ===
    ('''.primary-cta {
  display: block; width: 100%; padding: 14px 0;
  background: var(--accent); color: #fff;
  border: none; border-radius: var(--radius-12);
  font-size: 16px; font-weight: 600; text-align: center;
  cursor: pointer; font-family: var(--font-stack);
  transition: background 0.15s;
}
.primary-cta:hover { background: var(--accent-press); }
.primary-cta:active { background: var(--accent-press); }''',
     '''.primary-cta {
  display: block; width: 100%; padding: 15px 0;
  background: var(--accent); color: #fff;
  border: none; border-radius: var(--radius-16);
  font-size: 17px; font-weight: 590; text-align: center;
  cursor: pointer; font-family: var(--font-display);
  letter-spacing: -0.01em;
  transition: all 0.2s cubic-bezier(0.32, 0.72, 0, 1);
  box-shadow: 0 2px 12px rgba(23,107,82,0.2);
}
.primary-cta:hover { background: var(--accent-hover); transform: translateY(-1px); box-shadow: 0 4px 16px rgba(23,107,82,0.3); }
.primary-cta:active { background: var(--accent-hover); transform: translateY(0); }'''),

    # === HISTORY ===
    ('''.history-date-header {
  font-size: 15px; font-weight: 600; color: var(--ink);
  padding: 8px 0 6px; display: flex; align-items: center; gap: 8px;
}''',
     '''.history-date-header {
  font-size: 15px; font-weight: 600; color: var(--ink);
  font-family: var(--font-display); letter-spacing: -0.01em;
  padding: 12px 0 8px; display: flex; align-items: center; gap: 8px;
}'''),

    ('''.history-date-header .tube-count {
  font-size: 12px; font-weight: 500; color: var(--muted);
  background: var(--brand-soft); padding: 2px 8px; border-radius: var(--radius-full);
}''',
     '''.history-date-header .tube-count {
  font-size: 11px; font-weight: 500; color: var(--ink-tertiary);
  background: rgba(0,0,0,0.04); padding: 2px 8px; border-radius: var(--radius-full);
}'''),

    ('''.history-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-12); padding: 14px 16px; margin-bottom: 8px;
}''',
     '''.history-card {
  background: var(--surface); border: none; border-radius: var(--radius-16);
  padding: 16px 18px; margin-bottom: 8px;
  box-shadow: var(--shadow-xs);
}'''),

    ('''.history-card .row-bottom {
  display: flex; justify-content: space-between; align-items: center;
  margin-top: 10px; padding-top: 10px; border-top: 1px solid var(--border);
}''',
     '''.history-card .row-bottom {
  display: flex; justify-content: space-between; align-items: center;
  margin-top: 12px; padding-top: 12px; border-top: 1px solid rgba(0,0,0,0.04);
}'''),

    ('''.history-card .temp { font-size: 13px; color: var(--muted); }''',
     '''.history-card .temp { font-size: 12px; color: var(--ink-tertiary); }'''),

    ('''.history-card .site-badge {
  font-size: 12px; padding: 3px 8px; border-radius: var(--radius-full);
  background: var(--brand-soft); color: var(--accent); font-weight: 500;
}''',
     '''.history-card .site-badge {
  font-size: 11px; padding: 3px 10px; border-radius: var(--radius-full);
  background: var(--accent-soft); color: var(--accent); font-weight: 500;
}'''),

    # === PROFILE ===
    ('''.profile-info-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-16); padding: 16px;
}''',
     '''.profile-info-card {
  background: var(--surface); border: none; border-radius: var(--radius-20);
  padding: 18px; box-shadow: var(--shadow-xs);
}'''),

    ('''.profile-info-card .info-row + .info-row { border-top: 1px solid var(--border); }''',
     '''.profile-info-card .info-row + .info-row { border-top: 1px solid rgba(0,0,0,0.04); }'''),

    ('''.profile-info-card .info-label { color: var(--muted); }''',
     '''.profile-info-card .info-label { color: var(--ink-tertiary); }'''),

    ('''.profile-info-card .tube-tag {
  font-size: 12px; padding: 4px 10px; border-radius: var(--radius-full);
  background: var(--brand-soft); color: var(--accent); font-weight: 500;
}''',
     '''.profile-info-card .tube-tag {
  font-size: 11px; padding: 4px 10px; border-radius: var(--radius-full);
  background: var(--accent-soft); color: var(--accent); font-weight: 500;
}'''),

    ('''.profile-menu-item {
  display: flex; align-items: center; gap: 12px;
  padding: 14px 16px; background: var(--surface);
  border: 1px solid var(--border); border-radius: var(--radius-12);
  font-size: 15px; color: var(--ink); cursor: pointer;
}''',
     '''.profile-menu-item {
  display: flex; align-items: center; gap: 12px;
  padding: 15px 18px; background: var(--surface);
  border: none; border-radius: var(--radius-16);
  font-size: 15px; color: var(--ink); cursor: pointer;
  box-shadow: var(--shadow-xs); transition: all 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    ('''.profile-menu-item .arrow { margin-left: auto; color: var(--muted); font-size: 14px; }''',
     '''.profile-menu-item .arrow { margin-left: auto; color: var(--ink-tertiary); font-size: 14px; }'''),

    # === EMPTY STATE ===
    ('''.empty-state .empty-text { font-size: 15px; color: var(--muted); line-height: 1.5; }''',
     '''.empty-state .empty-text { font-size: 15px; color: var(--ink-tertiary); line-height: 1.5; }'''),

    ('''.empty-state .empty-cta {
  padding: 10px 32px; background: var(--accent); color: #fff;
  border: none; border-radius: var(--radius-12);
  font-size: 15px; font-weight: 600; cursor: pointer;
  font-family: var(--font-stack);
}''',
     '''.empty-state .empty-cta {
  padding: 12px 32px; background: var(--accent); color: #fff;
  border: none; border-radius: var(--radius-16);
  font-size: 15px; font-weight: 590; cursor: pointer;
  font-family: var(--font-display); letter-spacing: -0.01em;
  transition: all 0.2s cubic-bezier(0.32, 0.72, 0, 1);
}'''),

    # === TAB BAR ===
    ('''.tab-bar {
  height: 72px; background: var(--surface);
  border-top: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-around;
  flex-shrink: 0; position: relative; z-index: 50; padding-bottom: 12px;
}''',
     '''.tab-bar {
  height: 72px; background: rgba(255,255,255,0.85);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-top: 1px solid rgba(0,0,0,0.04);
  display: flex; align-items: center; justify-content: space-around;
  flex-shrink: 0; position: relative; z-index: 50; padding-bottom: 12px;
}'''),

    ('''.tab-item {
  display: flex; flex-direction: column; align-items: center; gap: 2px;
  font-size: 11px; font-weight: 500; color: var(--muted);
  cursor: pointer; padding: 6px 0; min-width: 56px; border: none; background: none; font-family: var(--font-stack);
}''',
     '''.tab-item {
  display: flex; flex-direction: column; align-items: center; gap: 2px;
  font-size: 10px; font-weight: 500; color: var(--ink-tertiary);
  cursor: pointer; padding: 6px 0; min-width: 56px; border: none; background: none; font-family: var(--font-stack);
  transition: color 0.15s cubic-bezier(0.25, 0.1, 0.25, 1);
}'''),

    # === RECORD FAB ===
    ('''.record-fab {
  width: 52px; height: 52px; border-radius: var(--radius-full);
  background: var(--accent); color: #fff; border: none;
  font-size: 26px; display: flex; align-items: center; justify-content: center;
  cursor: pointer; position: absolute; top: -26px; left: 50%; transform: translateX(-50%);
  box-shadow: 0 4px 16px rgba(23,107,82,0.3); transition: transform 0.15s;
  font-family: var(--font-stack); line-height: 1;
}
.record-fab:hover { transform: translateX(-50%) scale(1.05); }
.record-fab:active { transform: translateX(-50%) scale(0.95); }''',
     '''.record-fab {
  width: 54px; height: 54px; border-radius: var(--radius-full);
  background: linear-gradient(160deg, #176B52, #2D8B6F); color: #fff; border: none;
  font-size: 28px; display: flex; align-items: center; justify-content: center;
  cursor: pointer; position: absolute; top: -27px; left: 50%; transform: translateX(-50%);
  box-shadow: 0 4px 20px rgba(23,107,82,0.25); transition: all 0.25s cubic-bezier(0.32, 0.72, 0, 1);
  font-family: var(--font-display); line-height: 1;
}
.record-fab:hover { transform: translateX(-50%) scale(1.06); box-shadow: 0 6px 24px rgba(23,107,82,0.35); }
.record-fab:active { transform: translateX(-50%) scale(0.94); }'''),

    # === AI FAB ===
    ('''.ai-fab {
  width: 56px; height: 56px; border-radius: var(--radius-full);
  background: #fff; border: 2px solid var(--brand); cursor: pointer;
  position: relative; display: flex; align-items: center; justify-content: center;
  box-shadow: 0 4px 20px rgba(23,107,82,0.35);
  transition: transform 0.2s;
}
.ai-fab:hover { transform: scale(1.06); }
.ai-fab:active { transform: scale(0.94); }''',
     '''.ai-fab {
  width: 56px; height: 56px; border-radius: var(--radius-full);
  background: #fff; border: none; cursor: pointer;
  position: relative; display: flex; align-items: center; justify-content: center;
  box-shadow: 0 4px 24px rgba(23,107,82,0.2);
  transition: all 0.25s cubic-bezier(0.32, 0.72, 0, 1);
}
.ai-fab:hover { transform: scale(1.06); box-shadow: 0 6px 28px rgba(23,107,82,0.3); }
.ai-fab:active { transform: scale(0.94); }'''),

    # === BREATHING RINGS (soften) ===
    ('''.ai-fab::before, .ai-fab::after, .ai-fab .ring3 {
  content: ''; position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
  border-radius: 50%; border: 2px solid var(--brand); pointer-events: none;
}''',
     '''.ai-fab::before, .ai-fab::after, .ai-fab .ring3 {
  content: ''; position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
  border-radius: 50%; border: 1.5px solid rgba(94,187,146,0.4); pointer-events: none;
}'''),
]

for old, new in pairs:
    if old in content:
        content = content.replace(old, new)
        count += 1
    else:
        print(f"NOT FOUND: {old.split(chr(10))[0][:60]}")

print(f"\nApplied {count}/{len(pairs)} replacements")

with open('miniprogram-demo.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Done!")
