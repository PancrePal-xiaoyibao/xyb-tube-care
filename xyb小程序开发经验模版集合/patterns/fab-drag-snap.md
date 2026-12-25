# FAB Drag & Snap — 悬浮按钮拖拽与边缘吸附

> **基准版本**：v1.0  
> **适用范围**：微信小程序 / HTML Demo 原型  
> **设计参考**：iOS AssistiveTouch 交互模式 + 呼吸光晕

## 1. 概述

悬浮操作按钮（FAB）支持自由拖拽 + 松手吸附最近边缘。用于 AI 助手入口等高频操作，不遮挡核心内容。

**核心交互**：
- **拖拽**：按住 FAB → 自由移动 → 松手 → 吸附到最近边缘
- **点击**：短按（移动 < 6px）→ 触发点击事件
- **呼吸动画**：静止时 2.2s 循环光晕；拖拽时隐藏光晕 + 放大阴影

## 2. CSS 规格

### 容器 (fab-wrapper)

```css
.fab-wrapper {
  position: absolute;
  right: 20px;
  bottom: 100px;
  z-index: 100;
  transition: none;
  touch-action: none;
  user-select: none;
  -webkit-user-select: none;
}
.fab-wrapper.dragging { z-index: 300; transition: none !important; }
.fab-wrapper.snapping {
  transition: left 0.35s cubic-bezier(0.32, 0.72, 0, 1),
              top 0.35s cubic-bezier(0.32, 0.72, 0, 1),
              right 0.35s cubic-bezier(0.32, 0.72, 0, 1),
              bottom 0.35s cubic-bezier(0.32, 0.72, 0, 1);
}
```

| 属性 | 值 | 说明 |
|------|-----|------|
| 初始定位 | `right: 20px; bottom: 100px` | 右下角，避开 tab-bar |
| `touch-action` | `none` | 禁止浏览器默认手势 |
| `dragging` z-index | `300` | 拖拽时置顶 |
| `snapping` 动画 | `0.35s cubic-bezier(0.32, 0.72, 0, 1)` | 吸附缓动 |

### 按钮本体 (fab-btn)

```css
.fab-btn {
  width: 56px; height: 56px; border-radius: 50%;
  background: #fff; border: none; padding: 0;
  cursor: grab; position: relative; overflow: visible;
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 4px 24px rgba(23, 107, 82, 0.2);
  touch-action: none;
  -webkit-tap-highlight-color: transparent;
  transition: transform 0.25s cubic-bezier(0.32, 0.72, 0, 1),
              box-shadow 0.25s cubic-bezier(0.32, 0.72, 0, 1);
}
.fab-btn:active:not(.fab-wrapper.dragging .fab-btn) {
  transform: scale(0.94);
}
```

**关键**：`touch-action: none` 必须同时在 wrapper 和 button 上设置。

### 拖拽状态

```css
.fab-wrapper.dragging .fab-btn {
  cursor: grabbing;
  transform: scale(1.08);
  box-shadow: 0 8px 32px rgba(23, 107, 82, 0.5);
}
.fab-wrapper.dragging .fab-btn::before,
.fab-wrapper.dragging .fab-btn::after {
  animation: none;
  opacity: 0;
}
```

### 呼吸光晕

```css
.fab-btn::before {
  content: '';
  position: absolute; inset: -6px; border-radius: 50%;
  border: 3px solid rgba(94, 187, 146, 0.5);
  animation: breathRing 2.2s ease-in-out infinite;
  pointer-events: none;
}
.fab-btn::after {
  content: '';
  position: absolute; inset: -14px; border-radius: 50%;
  border: 2px solid rgba(94, 187, 146, 0.25);
  animation: breathRing 2.2s ease-in-out infinite 0.4s;
  pointer-events: none;
}
@keyframes breathRing {
  0%, 100% { transform: scale(1); opacity: 0.3; }
  50% { transform: scale(1.15); opacity: 0.9; }
}
```

| 层 | 内边距 | 颜色 | 延迟 | 说明 |
|----|--------|------|------|------|
| ::before | `-6px` | `rgba(94,187,146,0.5)` `3px` | 0s | 内圈光晕 |
| ::after | `-14px` | `rgba(94,187,146,0.25)` `2px` | 0.4s | 外圈光晕 |

### 图标 (fab-img)

```css
.fab-img {
  width: 48px; height: 48px; border-radius: 50%;
  object-fit: cover; display: block;
}
```

- **`draggable="false"` 必须加在 `<img>` 标签上**，否则浏览器截获拖拽事件。

## 3. HTML 结构

```html
<div class="fab-wrapper" id="fabWrapper">
  <span class="fab-label">AI 助手</span>
  <button class="fab-btn" id="fabBtn">
    <img class="fab-img" src="..." alt="AI助手" draggable="false" />
  </button>
</div>
```

**强制要求**：
- `<img draggable="false">` — 防止浏览器原生图片拖拽
- 使用 `<button>` 确保无障碍可访问性
- `.fab-label` 为可选 tooltip（hover 显示）

## 4. JavaScript 逻辑

### 完整实现

```javascript
(function() {
  var wrapper = document.getElementById('fabWrapper');
  var btn = document.getElementById('fabBtn');
  if (!wrapper || !btn) return;
  var container = wrapper.parentElement;
  if (!container) return;

  var pointerId = null;
  var startX = 0, startY = 0;
  var startLeft = 0, startTop = 0;
  var hasMoved = false;
  var THRESHOLD = 6;      // 移动阈值：<6px 算点击
  var MARGIN = 20;         // 边缘间距
  var BOTTOM_GAP = 100;    // 底部避让区（tab-bar 高度）

  // 将 right/bottom 定位转为 left/top 绝对定位
  function ensureAbsolute() {
    var style = getComputedStyle(wrapper);
    if (style.right !== 'auto' || style.bottom !== 'auto') {
      var pos = relPos(wrapper.getBoundingClientRect());
      wrapper.style.left = pos.left + 'px';
      wrapper.style.top  = pos.top + 'px';
      wrapper.style.right = 'auto';
      wrapper.style.bottom = 'auto';
    }
  }

  // 获取容器相对坐标
  function relPos(rect) {
    var cr = container.getBoundingClientRect();
    return { left: rect.left - cr.left, top: rect.top - cr.top };
  }

  // 吸附到最近边缘
  function snapToEdge() {
    var pos = relPos(wrapper.getBoundingClientRect());
    var w = wrapper.offsetWidth, h = wrapper.offsetHeight;
    var cw = container.clientWidth, ch = container.clientHeight;

    pos.top = Math.max(MARGIN, Math.min(ch - h - BOTTOM_GAP, pos.top));
    pos.left = (pos.left + w / 2 < cw / 2) ? MARGIN : cw - w - MARGIN;

    wrapper.classList.add('snapping');
    wrapper.style.left = pos.left + 'px';
    wrapper.style.top  = pos.top + 'px';
    wrapper.style.right = 'auto';
    wrapper.style.bottom = 'auto';
    setTimeout(function() { wrapper.classList.remove('snapping'); }, 360);
  }

  function onDown(e) {
    if (pointerId !== null) return;   // 防止多点触控
    pointerId = e.pointerId;
    hasMoved = false;
    wrapper.classList.remove('snapping');
    btn.setPointerCapture(e.pointerId);
    ensureAbsolute();
    startLeft = parseFloat(wrapper.style.left) || 0;
    startTop  = parseFloat(wrapper.style.top)  || 0;
    startX = e.clientX;
    startY = e.clientY;
    wrapper.classList.add('dragging');
    e.preventDefault();
  }

  function onMove(e) {
    if (e.pointerId !== pointerId) return;
    var dx = e.clientX - startX;
    var dy = e.clientY - startY;
    if (!hasMoved && (Math.abs(dx) > THRESHOLD || Math.abs(dy) > THRESHOLD)) {
      hasMoved = true;
    }
    if (!hasMoved) return;

    var nw = wrapper.offsetWidth, nh = wrapper.offsetHeight;
    var cw = container.clientWidth, ch = container.clientHeight;
    wrapper.style.left = Math.max(0, Math.min(cw - nw, startLeft + dx)) + 'px';
    wrapper.style.top  = Math.max(0, Math.min(ch - nh, startTop  + dy)) + 'px';
    e.preventDefault();
  }

  function onUp(e) {
    if (e.pointerId !== pointerId) return;
    pointerId = null;
    wrapper.classList.remove('dragging');
    if (hasMoved) {
      snapToEdge();
    } else {
      openAiBot();  // tap → 触发点击业务
    }
    hasMoved = false;
  }

  // 防止拖拽后幽灵点击
  btn.addEventListener('click', function(e) {
    if (hasMoved) { e.stopPropagation(); e.preventDefault(); }
  });

  btn.addEventListener('pointerdown',   onDown);
  btn.addEventListener('pointermove',   onMove);
  btn.addEventListener('pointerup',     onUp);
  btn.addEventListener('pointercancel', onUp);
})();
```

### 关键逻辑说明

| 机制 | 实现 |
|------|------|
| **点击/拖拽区分** | `THRESHOLD = 6px` — 移动 < 6px 算点击 |
| **多点防护** | `pointerId` 单点锁，新触点忽略 |
| **坐标系统** | `ensureAbsolute()` 转 CSS right/bottom → left/top |
| **吸附判断** | `centerX < cw/2` → 左吸附，否则右吸附 |
| **边界 clamp** | `Math.max(0, ...)` `Math.min(cw-nw, ...)` |
| **幽灵点击** | 额外的 `click` listener 在 `hasMoved` 时阻止 |

## 5. 常见坑

| 问题 | 根因 | 修复 |
|------|------|------|
| **拖不动** | `<img>` 缺少 `draggable="false"` | 加 `draggable="false"` |
| **拖不动** | 用 viewport 绝对坐标计算 | 改用 CSS 容器相对值 `parseFloat(style.left)` |
| **吸附位置错乱** | `snapToEdge` 未清理 `right`/`bottom` | 设置 `right: 'auto'; bottom: 'auto'` |
| **移动端无效** | `.fab-btn` 缺少 `touch-action: none` | 按钮上显式设置 |
| **拖拽后自动触发点击** | `pointerup` 后 `click` 冒泡 | 额外 click listener 阻止幽灵点击 |
| **图片太小/偏位** | 缺少 `display:flex; align-items:center` | 按钮加 flex 居中 |

## 6. 微信小程序适配

- 使用 `bindtouchstart` / `bindtouchmove` / `bindtouchend` 替代 Pointer Events
- 小程序 `<image>` 不需要 `draggable="false"`
- `container` 为 `page` 或 `movable-view` 父容器
- 边缘吸附使用 `wx.createAnimation` 或 CSS transition
