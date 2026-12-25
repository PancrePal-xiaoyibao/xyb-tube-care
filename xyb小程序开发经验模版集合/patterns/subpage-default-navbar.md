# 子页面导航栏 — 用系统默认，别自定义

> **基准版本**：v1.0  
> **适用范围**：所有微信小程序非 Tab 子页面  
> **严重程度**：P2 — 返回按钮不可靠，用户体验差

## 1. 概述

微信小程序的非 Tab 页（通过 `navigateTo` 进入的子页面），系统会自动在导航栏左侧提供返回箭头。这是框架级的标配行为，比自定义导航栏更可靠。

## 2. 反面案例

```json
// ❌ 错误：子页面用自定义导航栏
{
  "navigationStyle": "custom"
}
```

```html
<!-- ❌ 手动画返回按钮，容易出现 CSS 问题、点击区域不对 -->
<view class="nav-back" bindtap="onBack">
  <view class="back-arrow"></view>
</view>
```

**问题**：
- CSS 箭头渲染不稳定，部分机型不可见
- 点击热区可能小于 88rpx
- 多余的 JS 逻辑和维护成本
- 样式和系统导航栏不一致

## 3. 正解

```json
// ✅ 正确：子页面用系统默认导航栏
{
  "navigationBarTitleText": "记录详情"
}
```

系统自动提供：
- 左侧返回箭头（`<` 图标）
- 页面标题居中
- 点击返回自动 `navigateBack`
- 与系统 UI 风格一致

## 4. 规则

| 页面类型 | navigationStyle | 说明 |
|----------|:---:|------|
| Tab 页 | `custom` | 需要自定义 tabBar，系统导航栏无返回按钮 |
| 非 Tab 子页面 | 默认（不设置） | 系统提供返回按钮，最可靠 |
| 全屏特殊页 | `custom` | 如视频播放、地图全屏等 |

## 5. 自检清单

```
[ ] 非 Tab 页不设置 navigationStyle: "custom"
[ ] 非 Tab 页设置了 navigationBarTitleText
[ ] 没有手写 onBack / navigateBack 方法
[ ] 没有 nav-bar 相关的自定义 WXML / WXSS
```
