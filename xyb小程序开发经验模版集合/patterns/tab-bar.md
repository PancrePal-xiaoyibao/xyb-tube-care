# Tab Bar — 底部导航栏

> **基准版本**：v1.0  
> **适用范围**：微信小程序 `custom-tab-bar` / HTML Demo 原型  
> **设计参考**：iOS 原生 Tab Bar + 毛玻璃效果 + 中央凸起 FAB

## 1. 布局结构

```
┌──────────────────────────────────┐
│  [首页]  [记录]  (FAB)  [知识]  [我的] │  ← tab-item × 4 + spacer × 1
│         ════════════════          │  ← home-indicator
└──────────────────────────────────┘
```

- **4 个固定 Tab**：首页(Home)、记录(Grid)、知识(Trend)、我的(Profile)
- **1 个透明 Spacer**：占位第 3 列 flex 空间，不响应点击（`pointer-events: none`）
- **1 个中央 FAB**：`position: absolute; left: 50%; top: -20px`，悬浮在 tab-bar 之上

### HTML 结构

```html
<div class="tab-bar-wrap">
  <div class="tab-bar">
    <!-- Tab 1: 首页 -->
    <div class="tab-item active" data-page="home" onclick="switchTab('home')">
      <div class="tab-icon"><svg><!-- home icon --></svg></div>
      <span class="tab-label">首页</span>
    </div>

    <!-- Tab 2: 记录 -->
    <div class="tab-item" data-page="records" onclick="switchTab('records')">
      <div class="tab-icon"><svg><!-- grid icon --></svg></div>
      <span class="tab-label">记录</span>
    </div>

    <!-- Spacer (transparent, no events) -->
    <div class="tab-item" style="pointer-events:none;">
      <div class="tab-icon"></div>
      <span class="tab-label" style="opacity:0">+</span>
    </div>

    <!-- Tab 3: 知识 -->
    <div class="tab-item" data-page="knowledge" onclick="switchTab('knowledge')">
      <div class="tab-icon"><svg><!-- trend icon --></svg></div>
      <span class="tab-label">知识</span>
    </div>

    <!-- Tab 4: 我的 -->
    <div class="tab-item" data-page="profile" onclick="switchTab('profile')">
      <div class="tab-icon"><svg><!-- person icon --></svg></div>
      <span class="tab-label">我的</span>
    </div>

    <!-- Central FAB -->
    <div class="tab-central" onclick="openQuickLog()">
      <svg><!-- + icon --></svg>
    </div>
  </div>
  <div class="home-indicator"></div>
</div>
```

## 2. CSS 规格

### 容器 (tab-bar-wrap)

```css
.tab-bar-wrap {
  flex-shrink: 0;
  position: relative;
  background: rgba(255, 255, 255, 0.88);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-top: 0.5px solid rgba(0, 0, 0, 0.06);
  border-radius: 24px 24px 0 0;
  padding-bottom: env(safe-area-inset-bottom);
  z-index: 100;
}
```

| 属性 | 值 | 说明 |
|------|-----|------|
| `background` | `rgba(255,255,255,0.88)` | 毛玻璃底色 |
| `backdrop-filter` | `blur(20px)` | 模糊穿透内容 |
| `border-top` | `0.5px solid rgba(0,0,0,0.06)` | 上分隔线 |
| `border-radius` | `24px 24px 0 0` | 顶部圆角（全屏机型） |
| `z-index` | `100` | 高于滚动内容、低于遮罩弹窗 |

### 导航行 (tab-bar)

```css
.tab-bar {
  display: flex;
  align-items: flex-start;
  position: relative;
  padding: 4px 4px 0;
}
```

### 标签项 (tab-item)

```css
.tab-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  padding: 8px 0 0;
  transition: color 0.2s;
  color: #8E9591;
  gap: 2px;
  height: 64px;
}
.tab-item.active { color: var(--accent); }
```

| 状态 | color | 说明 |
|------|-------|------|
| inactive | `#8E9591` | 未选中灰 |
| active | `#176B52` (accent) | 选中绿 |

### 图标 (tab-icon)

```css
.tab-icon {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
}
```

- 图标统一 **24×24px** SVG（`viewBox="0 0 24 24"`）
- 使用 `stroke="currentColor"` 继承父级颜色
- `fill="none"`、`stroke-width="2"`、`stroke-linecap="round"`

### 标签文字 (tab-label)

```css
.tab-label {
  font-size: 10px;
  line-height: 1;
}
```

### 中央 FAB (tab-central)

```css
.tab-central {
  position: absolute;
  left: 50%;
  top: -20px;
  transform: translateX(-50%);
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: linear-gradient(135deg, #2FAD71, #1C9C5E);
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  flex-shrink: 0;
  box-shadow: 0 4px 12px rgba(47, 173, 113, 0.4);
  transition: transform 0.18s ease, box-shadow 0.18s ease;
  z-index: 10;
  border: none;
  padding: 0;
  -webkit-tap-highlight-color: transparent;
}
.tab-central:active {
  transform: translateX(-50%) scale(0.92);
  box-shadow: 0 2px 8px rgba(47, 173, 113, 0.25);
}
```

| 属性 | 值 | 说明 |
|------|-----|------|
| 尺寸 | `48×48px` | 小于标准 FAB（56px），与 tab 比例协调 |
| 定位 | `absolute; left:50%; top:-20px` | 跨在 tab-bar 上缘 |
| 渐变 | `#2FAD71 → #1C9C5E` | 品牌绿渐变 |
| active | `scale(0.92)` + 阴影收缩 | 按下反馈 |

### Home Indicator

```css
.home-indicator {
  width: 134px;
  height: 5px;
  background: rgba(0, 0, 0, 0.12);
  border-radius: 100px;
  margin: 8px auto 0;
}
```

- 仅全屏/无 Home Indicator 机型可见
- 有物理 Home Indicator 的机型会被 `safe-area-inset-bottom` 遮挡

## 3. SVG 图标规格

| Tab | 图标 | 含义 |
|-----|------|------|
| 首页 | `house` — 房子 + 屋顶 | 主页 |
| 记录 | `grid-2x2` — 四宫格 | 数据记录入口 |
| 知识 | `trend-up` — 折线上升 | 知识/趋势 |
| 我的 | `person` — 圆形头像 + 身体 | 个人中心 |
| FAB | `plus` — 十字 | 快速记录 |

### 首页 (House)

```svg
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
  <path d="M3 9L12 2l9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <polyline points="9,22 9,12 15,12 15,22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

### 记录 (Grid)

```svg
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
  <rect x="3" y="3" width="7" height="7" rx="1" stroke-width="2"/>
  <rect x="14" y="3" width="7" height="7" rx="1" stroke-width="2"/>
  <rect x="3" y="14" width="7" height="7" rx="1" stroke-width="2"/>
  <rect x="14" y="14" width="7" height="7" rx="1" stroke-width="2"/>
</svg>
```

### 知识 (Trend)

```svg
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
  <polyline points="3,17 9,11 13,15 21,7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <polyline points="17,7 21,7 21,11" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

### 我的 (Person)

```svg
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
  <circle cx="12" cy="8" r="4" stroke-width="2"/>
  <path d="M4 20a8 8 0 0 1 16 0" stroke-width="2" stroke-linecap="round"/>
</svg>
```

### FAB (Plus)

```svg
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="white">
  <line x1="12" y1="5" x2="12" y2="19" stroke-width="2" stroke-linecap="round"/>
  <line x1="5" y1="12" x2="19" y2="12" stroke-width="2" stroke-linecap="round"/>
</svg>
```

## 4. 交互规范

| 行为 | 规则 |
|------|------|
| Tab 切换 | `switchTab(page)` → 更新 `.active` class + 替换视图内容 |
| 中央 FAB 点击 | `openQuickLog()` → 打开快速记录弹窗 |
| 切换反馈 | `transition: color 0.2s`（颜色）+ `scale(0.92)`（FAB） |
| 点击区域 | tab-item 最小 `flex:1`，全高度可点击 |
| Spacer | `pointer-events: none`，不消费点击 |

## 5. 红线（禁止）

- ❌ 使用 emoji 作为图标（样式不可控、跨平台不一致）
- ❌ 图标用 PNG/JPG 位图代替 SVG
- ❌ 中央 FAB 放在 tab-bar 内部 flex 流中（必须 absolute 定位）
- ❌ 省略 `home-indicator`（无全面屏机型的导航条会掉到底边）
- ❌ 修改 `.tab-central:active` 时忘记保持 `translateX(-50%)`
