# 微信小程序 UI 强制自检清单

> **可复用模式** · WXML/WXSS 编辑提交前强制自检规范
> **关键词**: 小程序UI、自检清单、弹窗层级、scroll-view、rpx规范、safe-area

---

## 适用场景

- 每次编辑 `*.wxml` / `*.wxss` / `*.ts` 后提交前
- 新页面开发完成后的质量检查
- Code Review 小程序 UI 代码的标准

## 为什么需要自检清单

微信小程序与标准 Web 有**根本差异**，常见坑：

| Web 行为 | 小程序行为 | 后果 |
|----------|-----------|------|
| `z-index: 9999` 盖一切 | 原生组件 (tabBar/video/map/camera) 层级不可覆盖 | 弹窗被 tabBar 遮挡 |
| `position: fixed` 在滚动容器内 | scroll-view 内 fixed 失效 | 按钮漂移 |
| `100vh` 全屏 | 包含底部安全区，高度不准 | 内容被遮挡 |
| 任何字体族 | `font-family` 被框架覆盖 | 指定无效 |

---

## 自检清单

### 结构与行为（C 系列）

```
[C-1] 弹窗 hideTabBar/showTabBar 配对
      └─ 自定义 tabBar 不能用 wx.hideTabBar()，用 app.$emit('hideTabBar')
[C-2] position:fixed 在 scroll-view 外部
      └─ 弹窗 mask 层加 catchtouchmove="noop" 阻止滚动穿透
[C-3] Canvas type="2d" 在 scroll-view 外部
[C-4] input/textarea 有 cursor-spacing="20"
[C-5] 弹窗 sheet 层用 catchtap=""（非 bindtap）
      └─ mask 用 bindtap 关闭，sheet 用 catchtap 阻止穿透
[C-6] 无直接 wx.hideTabBar/showTabBar 调用
      └─ 统一走事件总线 app.$emit
[C-7] rpx 规范：布局用 rpx，动态值用 px
      └─ systemInfo 返回值、胶囊按钮位置、Canvas 坐标用 px
[C-8] navigateTo 深度 ≤ 4 层
```

### 按钮与交互（B 系列）

```
[B-1] 按钮 ≥ 88rpx × 88rpx（最小可点击区域）
[B-2] 按钮未被 overflow:hidden 容器遮挡
[B-3] bindtap handler 在 TS 中确实存在
[B-4] 所有可点击元素有 hover-class
[B-5] disabled 按钮 handler 内有防连点前置判断
```

### 尺寸与布局（S 系列）

```
[S-1] 动态内容容器用 min-height
[S-2] 弹窗内容超长可滚动
[S-3] 所有 <image> 设置 mode 属性
[S-4] 长文本 ellipsis: overflow:hidden; text-overflow:ellipsis; white-space:nowrap
[S-5] scroll-view 有确定 height 或 max-height
[S-6] bottom:0 fixed 元素加 padding-bottom: env(safe-area-inset-bottom)
[S-7] tab 页面底部留 tabBar 间距
[S-8] 无 100vh（用 windowHeight 动态计算）
```

### 比例与间距（P 系列）

```
[P-1] 间距是 8rpx 倍数：8/12/16/20/24/28/32/40/48
[P-2] 同类卡片 padding 相同
[P-3] 主按钮 padding:24rpx, border-radius:24rpx
[P-4] flex:1 子元素 min-width:0
```

### 字体规范（F 系列）

```
[F-1] font-size 在标准表中：
      40rpx(大标题)/32rpx(卡片标题)/28rpx(弹窗标题)/
      26rpx(正文)/24rpx(列表)/22rpx(辅助)/20rpx(说明)/18rpx(最小)
[F-2] font-weight 只用 400/500/600/700
[F-3] 正文 line-height:1.6，标题 line-height:1.3
[F-4] 不指定 font-family
```

---

## 执行流程

```js
// 自检脚本可在 CI 中集成
const checklist = {
  // 正则扫描 WXML 常见违规
  // 例：检测 scroll-view 内是否有 position:fixed
  // 检测是否有 bindtap 无对应 .js handler
  // 检测 100vh 使用
};
```

**开发流程**：
1. 编辑 `apps/miniprogram/src/` 下文件
2. 提交前逐项验证 C/B/S/P/F 系列
3. 输出自检报告
4. 发现问题立即修复
5. 全部 ✅ 后才说"完成"

---

## 常见高频问题

| 问题 | 根因 | 修复 |
|------|------|------|
| 弹窗被 tabBar 挡住 | `wx.hideTabBar()` 对自定义 tabBar 无效 | `app.$emit('hideTabBar')` |
| 弹窗内滚动穿透 | mask 无 catchtouchmove | 加 `catchtouchmove="noop"` |
| scroll-view 不滚动 | iOS 上 flex:1 不生效 | 设明确高度 |
| 底部按钮漂移 | 无 safe-area-inset-bottom | 加 `padding-bottom: env(safe-area-inset-bottom)` |

---

> 小胰宝·营养管家 AGENTS.md §微信小程序 UI 强制自检规则 完整提炼。
