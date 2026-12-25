# 悬浮按钮（FAB）拖拽 + 边缘吸附 设计规范

> 适用于移动端 / 桌面端悬浮按钮的拖拽移动与松手边缘吸附交互

---

## 一、视觉规范

**按钮本身：**
- 圆形，56×56px，`border-radius: 50%`
- 白色背景，柔和阴影 `box-shadow: 0 4px 24px rgba(0,0,0,0.12)`
- 初始位置：右下角，距底部约 100px、距右边 16px
- 使用绝对定位 `position: absolute`，初始化用 `right/bottom` 定位
- 默认 `cursor: grab`，拖拽中 `cursor: grabbing`
- 按钮上设置 `touch-action: none`，禁止浏览器默认手势

**按钮依赖的容器：**
- 容器必须为 `position: relative`（例如 phone frame、页面 viewport）
- 拖动边界受限于该容器

**拖拽中状态：**
- 按钮放大至 `scale(1.08)`，阴影加深
- 拖拽期间暂停所有呼吸动画（`animation: none; opacity: 0`）
- 如果按钮原有光环/脉冲等 CSS 动画，拖拽期间全部隐藏

**吸附动画：**
- 使用 `transition: left 0.35s cubic-bezier(0.32, 0.72, 0, 1), top 0.35s cubic-bezier(0.32, 0.72, 0, 1)`
- 吸附完成后移除 transition class，避免影响下次拖拽

---

## 二、交互行为

**1. 按下（pointerdown）：**
- 记录起始坐标 `startX`、`startY`
- 将 wrapper 的定位从 `right/bottom` 转换为 `left/top` 绝对像素值
- 调用 `setPointerCapture(pointerId)` 确保后续 move/up 事件持续发送到此元素
- 立即给按钮加 `.dragging` class
- 重置 `hasMoved = false`

**2. 移动（pointermove）：**
- 设定 6px 移动阈值，小于此距离的移动视为「抖动」，不触发拖拽
- 超过阈值后，`hasMoved = true`，按钮位置 = `startPos + (currentPos - startPos)`
- 实时 clamp 到容器边界内（不放任按钮跑出容器）

**3. 松开（pointerup）：**

- 若 `hasMoved === false`（轻触）→ 触发按钮原有点击行为（如打开对话框）
- 若 `hasMoved === true`（拖拽）→ 执行边缘吸附

**4. 边缘吸附逻辑：**
- 计算按钮中心点水平位置
- 中心点在容器左半区 → 吸附到左边 `left: 16px`
- 中心点在容器右半区 → 吸附到右边 `left: containerWidth - btnWidth - 16px`
- 垂直方向 clamp 到安全区域（顶部 16px，底部预留 tab bar 空间约 80px）
- 吸附时加入 `.snapping` class 触发 transition 动画，动画结束后移除

---

## 三、核心约束

| 约束 | 值 |
|------|----|
| 移动阈值 | 6px（小于此不认为拖拽） |
| 边缘间距 | 16px（左右吸附距离） |
| 底部预留 | 80px（避开底部 tab bar） |
| 拖拽放大 | scale(1.08) |
| 吸附动画 | 350ms cubic-bezier(0.32, 0.72, 0, 1) |
| pointer capture | 必须 setPointerCapture，否则手指滑出按钮后事件丢失 |

---

## 四、API 兼容

- 使用 **Pointer Events**（`pointerdown / pointermove / pointerup / pointercancel`），同时覆盖触屏和鼠标
- 不使用 Touch Events（不同浏览器行为不一致）
- 不使用 Mouse Events（无法覆盖触屏）
- 需额外监听 `click` 事件并 `stopPropagation + preventDefault`，防止拖拽后误触发 onclick

---

## 五、Edge Cases

- **多点触控**：用 `pointerId` 唯一标识，已有一个 pointer 在追踪时忽略第二个
- **拖拽结束后误触发点击**：拖拽中给按钮加 `.dragging` class，click 事件中检查 `hasMoved`，如果为 true 则阻止
- **容器尺寸变化**：吸附位置基于当前容器尺寸实时计算，非硬编码
- **pointercancel**：与 pointerup 等同处理，释放 pointerId 并执行吸附

---

## 六、CSS 关键代码

```css
/* 容器 */
.fab-wrapper {
  position: absolute;
  bottom: 104px;
  right: 16px;
  z-index: 100;
  transition: none;
  touch-action: none;
  user-select: none;
  -webkit-user-select: none;
}

/* 拖拽中 */
.fab-wrapper.dragging { z-index: 300; transition: none !important; }

/* 吸附动画 */
.fab-wrapper.snapping {
  transition: left 0.35s cubic-bezier(0.32, 0.72, 0, 1),
              top 0.35s cubic-bezier(0.32, 0.72, 0, 1);
}

/* 按钮 */
.fab-btn {
  width: 56px; height: 56px;
  border-radius: 50%;
  background: #fff; border: none;
  cursor: grab;
  touch-action: none;
  -webkit-tap-highlight-color: transparent;
  transition: transform 0.25s cubic-bezier(0.32, 0.72, 0, 1),
              box-shadow 0.25s cubic-bezier(0.32, 0.72, 0, 1);
  box-shadow: 0 4px 24px rgba(0,0,0,0.12);
}

/* 拖拽中状态 */
.fab-wrapper.dragging .fab-btn {
  cursor: grabbing;
  transform: scale(1.08);
  box-shadow: 0 8px 32px rgba(0,0,0,0.18);
}

/* 拖拽中隐藏光环动画 */
.fab-wrapper.dragging .fab-btn::before,
.fab-wrapper.dragging .fab-btn::after {
  animation: none;
  opacity: 0;
}
```

---

## 七、JS 核心代码（Pointer Events）

```javascript
(function() {
  const wrapper = document.getElementById('fabWrapper');
  const btn = document.getElementById('fabBtn');
  if (!wrapper || !btn) return;
  const container = wrapper.parentElement; // relative 定位的容器
  if (!container) return;

  let pointerId = null;
  let startX = 0, startY = 0;
  let startLeft = 0, startTop = 0;
  let hasMoved = false;
  const THRESHOLD = 6;   // 移动阈值 px
  const MARGIN = 16;     // 边缘间距
  const BOTTOM_GAP = 80; // 底部预留

  // 计算相对于容器的坐标
  function relPos(rect) {
    const cr = container.getBoundingClientRect();
    return { left: rect.left - cr.left, top: rect.top - cr.top };
  }

  // 将 right/bottom 定位转为绝对 left/top
  function ensureAbsolute() {
    const style = getComputedStyle(wrapper);
    if (style.right !== 'auto' || style.bottom !== 'auto') {
      const pos = relPos(wrapper.getBoundingClientRect());
      wrapper.style.left = pos.left + 'px';
      wrapper.style.top  = pos.top + 'px';
      wrapper.style.right = 'auto';
      wrapper.style.bottom = 'auto';
    }
  }

  // 边缘吸附
  function snapToEdge() {
    const pos = relPos(wrapper.getBoundingClientRect());
    const w = wrapper.offsetWidth, h = wrapper.offsetHeight;
    const cw = container.clientWidth, ch = container.clientHeight;

    pos.top = Math.max(MARGIN, Math.min(ch - h - MARGIN - BOTTOM_GAP, pos.top));
    pos.left = (pos.left + w / 2 < cw / 2) ? MARGIN : cw - w - MARGIN;

    wrapper.classList.add('snapping');
    wrapper.style.left = pos.left + 'px';
    wrapper.style.top  = pos.top + 'px';
    wrapper.style.right = 'auto';
    wrapper.style.bottom = 'auto';
    setTimeout(function() { wrapper.classList.remove('snapping'); }, 360);
  }

  function onDown(e) {
    if (pointerId !== null) return; // 防止多点触控
    pointerId = e.pointerId;
    hasMoved = false;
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
    const dx = e.clientX - startX;
    const dy = e.clientY - startY;
    if (!hasMoved && (Math.abs(dx) > THRESHOLD || Math.abs(dy) > THRESHOLD)) {
      hasMoved = true;
    }
    if (!hasMoved) return;

    const nw = wrapper.offsetWidth, nh = wrapper.offsetHeight;
    const cw = container.clientWidth, ch = container.clientHeight;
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
      onTap(); // 轻触回调：替换为你的业务逻辑
    }
    hasMoved = false;
  }

  // 绑定事件
  btn.addEventListener('pointerdown',   onDown);
  btn.addEventListener('pointermove',   onMove);
  btn.addEventListener('pointerup',     onUp);
  btn.addEventListener('pointercancel', onUp);

  // 防止拖拽后误触发 click
  btn.addEventListener('click', function(e) {
    if (hasMoved) { e.stopPropagation(); e.preventDefault(); }
  });
})();
```

---

## 八、微信小程序适配说明

小程序不支持 Pointer Events，改用触摸事件：

- `bindtouchstart` → 记录起始位置和容器坐标
- `catchtouchmove` → 更新位置（catch 阻止页面滚动）
- `bindtouchend` → 判断是否拖拽，执行吸附或点击
- 通过 `this.data` 管理 `left/top` 状态，`setData` 更新视图
- 初始位置可用 `wx.getSystemInfoSync()` 获取容器尺寸
- 也可用 `movable-view` / `movable-area` 组件实现基础拖拽，但吸附逻辑需在 `bindchange` 回调中自行补充
