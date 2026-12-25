# 底部导航菜单开发说明

> 版本: v1.0 | 日期: 2026-07-29 | 基于 demo 实现提取

---

## 一、设计概览

底部导航采用 **4 标签 + 1 中央悬浮按钮（FAB）** 布局，中央「+」按钮为每日记录快捷入口，凸起于底部栏上方。

```
┌──────────┬──────────┬──────────┬──────────┐
│   首页   │   历史   │ [+]FAB  │   趋势   │   我的   │
│  (Tab1)  │  (Tab2)  │  (记录)  │  (Tab3)  │  (Tab4)  │
└──────────┴──────────┴──────────┴──────────┴──────────┘
```

| 标签 | 图标类型 | 对应页面 | 说明 |
|------|---------|---------|------|
| 首页 | SVG house | `pages/index/` | 每日看板、引导区域 |
| 历史 | SVG grid | `pages/record/history/` | 记录流水列表 |
| **+** | **FAB 按钮** | `pages/record/daily/` | 每日记录表单（全屏覆盖） |
| 趋势 | SVG line | 趋势页面 | 近 7 天引流趋势 |
| 我的 | SVG person | `pages/mine/index/` | 档案与设置 |

---

## 二、视觉规格

### 2.1 容器

| 属性 | 值 |
|------|-----|
| 定位 | `position: sticky; bottom: 0; z-index: 100` |
| 高度 | `88px`（含 `home-indicator`） |
| 内边距 | `4px 4px 0` |
| 背景 | 毛玻璃效果：`rgba(22,26,23,0.78)` + `backdrop-filter: blur(20px)` |
| 顶部边框 | `0.5px solid rgba(255,255,255,0.08)` |
| 圆角 | `border-radius: 24px 24px 0 0` |
| 布局 | `display: flex; align-items: flex-start` |

### 2.2 标签项

| 属性 | 值 |
|------|-----|
| 宽度 | `flex: 1`（4 个等宽） |
| 布局 | 纵向：图标在上、文字在下 |
| 高度 | `64px` |
| 对齐 | `justify-content: center; align-items: center` |
| 图标尺寸 | `24×24px` |
| 文字字号 | `10px` |
| 内边距 | `4px 0 0` |
| 默认颜色 | `var(--text-secondary)`（未激活） |
| 激活颜色 | `var(--accent)` (品牌绿色) |
| 过渡 | `color 0.2s`（颜色切换动画） |
| 点击区域 | 整个 `.tab-item`（含 padding） |

**激活态 `.active`**：
- 文字颜色：`var(--accent)`
- SVG 填充：`var(--accent)`

**图标格式**：全部使用内联 SVG（24×24 视口），不依赖外部图标库或图片文件。

### 2.3 中央 FAB

| 属性 | 值 |
|------|-----|
| 定位 | `position: absolute; left: 50%; transform: translateX(-50%)` |
| 垂直偏移 | `top: -20px`（凸起在底部栏上方） |
| 尺寸 | `48×48px` 圆形 |
| 背景 | 渐变：`linear-gradient(135deg, #2FAD71, #1C9C5E)` |
| 投影 | `0 4px 12px rgba(47,173,113,0.4)` |
| 图标 | 白色「+」号，字号 `24px`，字重 `300` |
| 交互 | `onclick="showRecordForm()"` |

FAB 位于第 3 个位置（即「历史」和「趋势」之间），通过 CSS `left: 50%` 居中定位，不占用 flex 布局空间。

### 2.4 Home Indicator（底部安全区）

```css
.home-indicator {
  width: 134px;
  height: 5px;
  background: #1A1F1C;
  border-radius: 100px;
  margin: 8px auto 0;
}
```

位于 bar 底部，模拟 iPhone 底部横条。**小程序中应使用 `safe-area-inset-bottom` 替代**：

```css
/* 小程序适配 */
.tab-bar {
  padding-bottom: constant(safe-area-inset-bottom); /* iOS < 11.2 */
  padding-bottom: env(safe-area-inset-bottom);      /* 标准 */
}
```

---

## 三、Tab 图标 SVG 规范

### 3.1 首页图标

```html
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
  <path d="M3 9L12 2l9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <polyline points="9,22 9,12 15,12 15,22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

### 3.2 历史图标

```html
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
  <rect x="3" y="3" width="7" height="7" rx="1" stroke-width="2"/>
  <rect x="14" y="3" width="7" height="7" rx="1" stroke-width="2"/>
  <rect x="3" y="14" width="7" height="7" rx="1" stroke-width="2"/>
  <rect x="14" y="14" width="7" height="7" rx="1" stroke-width="2"/>
</svg>
```

### 3.3 趋势图标

```html
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
  <polyline points="3,17 9,11 13,15 21,7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <polyline points="17,7 21,7 21,11" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

### 3.4 我的图标

```html
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
  <circle cx="12" cy="8" r="4" stroke-width="2"/>
  <path d="M4 20a8 8 0 0 1 16 0" stroke-width="2" stroke-linecap="round"/>
</svg>
```

### 3.5 FAB「+」图标

```html
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="white">
  <line x1="12" y1="5" x2="12" y2="19" stroke-width="2" stroke-linecap="round"/>
  <line x1="5" y1="12" x2="19" y2="12" stroke-width="2" stroke-linecap="round"/>
</svg>
```

**规则**：
- 所有 SVG 使用 `stroke="currentColor"` 让颜色跟随父级 `.active` 状态变化
- FAB 按钮的 SVG 固定白色（`stroke="white"`），不受状态影响
- 图标采用描边风格（stroke-based），线条粗细 `2px`，端点和连接处圆角

---

## 四、小程序 tabBar 配置（`app.json`）

微信小程序原生支持自定义 tabBar，配置如下：

```json
{
  "tabBar": {
    "custom": true,
    "color": "#8E9591",
    "selectedColor": "#2FAD71",
    "backgroundColor": "#161A17",
    "borderStyle": "white",
    "list": [
      { "pagePath": "pages/index/index", "text": "首页" },
      { "pagePath": "pages/record/history/history", "text": "历史" },
      { "pagePath": "pages/kb/list/list", "text": "科普" },
      { "pagePath": "pages/mine/index/index", "text": "我的" }
    ]
  }
}
```

**注意**：
- `"custom": true` 启用自定义 tabBar，渲染由自定义组件控制
- 自定义 tabBar 组件路径：`custom-tab-bar/index`（微信规范约定）
- 记录表单页（`pages/record/daily/`）**不**列入 `tabBar.list`，它通过 FAB 跳转进入，进入时隐藏 tabBar

---

## 五、页面与 Tab 切换逻辑

### 5.1 切换函数

```typescript
function switchTab(tab: 'home' | 'history' | 'trend' | 'profile'): void {
  // 1. 显示 tabBar
  setTabBarVisible(true);

  // 2. 清除所有页面和 tab 的激活态
  deactivateAllPages();
  deactivateAllTabs();

  // 3. 激活目标页面和 tab
  activatePage(tab);
  activateTab(tab);

  // 4. 特殊处理：隐藏记录表单
  hideRecordForm();
}
```

### 5.2 记录表单的特殊处理

记录表单（`showRecordForm()`）不是 tab 页面，而是**全屏覆盖层**：

```typescript
function showRecordForm(): void {
  // 隐藏底部 tabBar
  setTabBarVisible(false);

  // 所有 tab 取消激活态
  deactivateAllTabs();

  // 显示记录表单页面（position: absolute; inset: 0; z-index: 200）
  showPage('page-record');
}

function hideRecordForm(): void {
  hidePage('page-record');
  // 返回首页
  switchTab('home');
}
```

**形态对比**：

| 形态 | tabBar | 顶部导航 | 返回交互 |
|------|--------|---------|---------|
| 主 tab 页面 | ✅ 显示 | 页面内 header | tab 点击切换 |
| 记录表单 | ❌ 隐藏 | 自定义返回栏 +「‹」按钮 | 点击‹或保存后自动回首页 |
| 详情页（科普详情等） | ❌ 隐藏 | 微信原生导航栏 | 系统返回按钮 |

### 5.3 页面层级关系

```
z-index 层级:
  0    — 页面内容 (.page)
  100  — 底部 tabBar (#tab-bar)
  200  — 记录表单 (#page-record，全屏覆盖)
  1000 — Toast / Modal 弹窗
```

---

## 六、WXML 模板参考

### 6.1 自定义 tabBar 组件

```xml
<!-- custom-tab-bar/index.wxml -->
<view class="tab-bar">
  <!-- Tab 1: 首页 -->
  <view class="tab-item {{selected === 0 ? 'active' : ''}}" bind:tap="switchTab" data-index="0">
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
      <!-- 首页 SVG path -->
    </svg>
    <text class="tab-label">首页</text>
  </view>

  <!-- Tab 2: 历史 -->
  <view class="tab-item {{selected === 1 ? 'active' : ''}}" bind:tap="switchTab" data-index="1">
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
      <!-- 历史 SVG path -->
    </svg>
    <text class="tab-label">历史</text>
  </view>

  <!-- 中央 FAB -->
  <view class="tab-fab" bind:tap="onFabTap">
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="white">
      <line x1="12" y1="5" x2="12" y2="19" stroke-width="2" stroke-linecap="round"/>
      <line x1="5" y1="12" x2="19" y2="12" stroke-width="2" stroke-linecap="round"/>
    </svg>
  </view>

  <!-- Tab 3: 趋势 -->
  <view class="tab-item {{selected === 2 ? 'active' : ''}}" bind:tap="switchTab" data-index="2">
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
      <!-- 趋势 SVG path -->
    </svg>
    <text class="tab-label">趋势</text>
  </view>

  <!-- Tab 4: 我的 -->
  <view class="tab-item {{selected === 3 ? 'active' : ''}}" bind:tap="switchTab" data-index="3">
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor">
      <!-- 我的 SVG path -->
    </svg>
    <text class="tab-label">我的</text>
  </view>

  <!-- Home Indicator（iPhone 底部安全区） -->
  <view class="home-indicator"></view>
</view>
```

### 6.2 自定义 tabBar 逻辑

```typescript
// custom-tab-bar/index.ts
Component({
  data: {
    selected: 0,
  },
  methods: {
    switchTab(e: WechatMiniprogram.TouchEvent) {
      const index = e.currentTarget.dataset.index;
      const urlList = [
        '/pages/index/index',
        '/pages/record/history/history',
        '/pages/trend/index',
        '/pages/mine/index/index',
      ];

      wx.switchTab({
        url: urlList[index],
      });
    },
    onFabTap() {
      wx.navigateTo({
        url: '/pages/record/daily/daily',
      });
    },
  },
});
```

**关键规则**：
- `wx.switchTab()` 用于 tab 页面跳转（不可带参数）
- `wx.navigateTo()` 用于记录表单等子页面（可带参数，自动隐藏 tabBar）
- FAB 使用 `navigateTo` 而非 `switchTab`，因为记录表单不是 tab 页面

---

## 七、主题色 Token

```css
/* 底部栏 */
--tab-bg: rgba(22, 26, 23, 0.78);        /* 毛玻璃背景 */
--tab-border: rgba(255, 255, 255, 0.08);  /* 顶部分隔线 */
--tab-height: 88px;                        /* 含安全区的总高度 */

/* Tab 文字 */
--tab-label-inactive: var(--text-secondary, #8E9591);  /* 未激活文字 */
--tab-label-active: var(--accent, #2FAD71);             /* 激活文字（品牌绿） */
--tab-label-size: 10px;                                 /* 文字字号 */

/* FAB */
--fab-bg-start: #2FAD71;                                /* 渐变起始色 */
--fab-bg-end: #1C9C5E;                                  /* 渐变结束色 */
--fab-shadow: 0 4px 12px rgba(47, 173, 113, 0.4);      /* 投影 */
--fab-size: 48px;                                       /* 尺寸 */
--fab-offset-top: -20px;                                /* 向上凸起偏移 */
```

---

## 八、三期 Tab 规划对比

| 阶段 | Tab 配置 | 说明 |
|------|---------|------|
| **Demo 原型** | 首页 / 历史 / [+] / 趋势 / 我的 | 纯演示交互 |
| **M1A 患者闭环** | 首页 / 历史 / [+] / 我的 | 3 Tab，不含趋势和科普 |
| **M2 完整功能** | 首页 / 历史 / [+] / 科普 / 我的 | 4 Tab，趋势页合并到历史或首页图表中 |

**M1A 阶段的变动**：
- 趋势页移除（引流趋势可以通过首页卡片或历史页内嵌图表展示）
- FAB 位置在「历史」和「我的」之间，仍为居中定位
- 将来 M2 加回科普 Tab 时，只需在 `app.json` 补充第 3 个 tab 并调整 FAB 位置

---

## 九、常见问题

### Q1: FAB 为什么不用 tabBar.list 配置？

微信原生 `tabBar.list` 最多支持 5 个 tab，但 FAB 不是页面切换入口，是**动作按钮**。使用自定义 tabBar 后，FAB 通过绝对定位叠加在 bar 之上，不参与 tab 切换路由。

### Q2: 记录表单返回后为什么固定回到首页？

设计上 FAB 是「快速记录 — 完成 — 回来看数据」，回到首页让用户第一时间确认刚才的记录已生效。如果用户之前在历史页，可以自行切换到历史页查看。

### Q3: 自定义 tabBar 的性能注意事项

- SVG 图标内联渲染，避免额外网络请求
- tab 切换只改 `selected` 索引和 CSS class，不重新创建/销毁页面
- 毛玻璃 `backdrop-filter` 在低端机上可能影响性能，可降级为纯色背景

### Q4: 如何让 icon 颜色跟随 active 状态？

所有 SVG 使用 `stroke="currentColor"`，父级 `.tab-item.active` 设置 `color: var(--accent)`，SVG 自动继承颜色，无需 JS 控制。
