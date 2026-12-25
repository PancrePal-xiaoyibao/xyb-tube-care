# Design Tokens — 设计令牌与视觉系统

> **基准版本**：v1.0  
> **来源**：`design/stitch-ui-prompts-v3.md` + 本项目实践提炼  
> **适用范围**：微信小程序、HTML Demo 原型、Admin 后台

## 1. 色彩系统

### 主题色

| Token | 色值 | 用途 |
|-------|------|------|
| `accent` | `#176B52` | 主强调色 — active 状态、链接、选中 |
| `brand` | `#5EBB92` | 品牌辅助色 — 按钮渐变起点、温和强调 |

### 中性色

| Token | 色值 | 用途 |
|-------|------|------|
| `canvas` | `#F7FAF8` | 页面底色 |
| `surface` | `#FFFFFF` | 卡片/容器背景 |
| `ink` | `#1A1F1C` | 正文文字 |
| `muted` | `#5B6B63` | 次要文字、说明、占位 |
| `border` | `#DDE8E2` | 分隔线、边框 |

### 功能色

| Token | 色值 | 用途 |
|-------|------|------|
| `caution` | `#9A641C` | 警告/注意 |
| `danger` | `#A4473D` | 危险/删除/严重告警 |

### CSS 变量声明

```css
:root {
  --accent: #176B52;
  --brand: #5EBB92;
  --canvas: #F7FAF8;
  --surface: #FFFFFF;
  --ink: #1A1F1C;
  --muted: #5B6B63;
  --border: #DDE8E2;
  --caution: #9A641C;
  --danger: #A4473D;
}
```

### 玻璃特效 (Glassmorphism)

Tab Bar 与浮层使用毛玻璃背景：

```css
background: rgba(255, 255, 255, 0.88);
backdrop-filter: blur(20px);
-webkit-backdrop-filter: blur(20px);
```

### 渐变色

| 用例 | 渐变 |
|------|------|
| 中央 FAB 按钮 | `linear-gradient(135deg, #2FAD71, #1C9C5E)` |
| 品牌强调 | `linear-gradient(135deg, var(--brand), var(--accent))` |

### 色彩使用红线

- ❌ 禁止使用 `#000` / `#333` / `#666` 等无意义灰度字面量
- ❌ 禁止在患者端使用高饱和度红色（`#FF0000` 等）表示紧急
- ✅ 文本颜色只用 `ink` / `muted`
- ✅ 边框只用 `border`

## 2. 字体系统

### 字体栈

```css
/* 微信小程序 & Web 通用 */
font-family: -apple-system, BlinkMacSystemFont, "PingFang SC",
             "Helvetica Neue", "Microsoft YaHei", sans-serif;
```

### 字号层级

| 层级 | 字号 (rpx) | 字号 (px) | 用途 |
|------|-----------|----------|------|
| H1 | `40rpx` | `20px` | 页面大标题、欢迎语 |
| H2 | `32rpx` | `16px` | 卡片标题 |
| H3 | `28rpx` | `14px` | 弹窗标题 |
| Body | `26rpx` | `13px` | 正文内容 |
| Body-S | `24rpx` | `12px` | 列表项 |
| Caption | `22rpx` | `11px` | 副标题、标签、说明 |
| Caption-S | `20rpx` | `10px` | 时间戳、角标、脚注 |
| Mini | `18rpx` | `9px` | 极小标注（慎用） |

### 字重

| 字重 | 数值 | 用途 |
|------|------|------|
| Regular | `400` | 正文、说明 |
| Medium | `500` | 标题、强调 |
| Semibold | `600` | 页面标题、关键数据 |
| Bold | `700` | 极少量强调用 |

- ❌ 禁止使用 `300` / `800` / `900`

### 行高

| 场景 | 行高 |
|------|------|
| 正文 | `1.6` |
| 标题 | `1.3` |
| 单行 | `1` |

## 3. 间距系统

间距必须为 **8rpx 倍数**：

| Token | 值 | 用途 |
|-------|-----|------|
| `xs` | `8rpx` | 极紧凑 |
| `sm` | `12rpx` | 紧凑 |
| `md` | `16rpx` | 默认 |
| `lg` | `20rpx` | 段落间距 |
| `xl` | `24rpx` | 卡片内边距 |
| `2xl` | `28rpx` | — |
| `3xl` | `32rpx` | 页面内边距 |
| `4xl` | `40rpx` | 区域间距 |
| `5xl` | `48rpx` | 大块间距 |

## 4. 圆角

| 层级 | 值 | 用途 |
|------|-----|------|
| `sm` | `8rpx` | 按钮、输入框 |
| `md` | `12rpx` | 卡片 |
| `lg` | `16rpx` | 弹窗 |
| `xl` | `24rpx` | Tab Bar 顶部、大容器 |
| full | `50%` | 圆形按钮、头像 |

## 5. 阴影

| 层级 | CSS | 用途 |
|------|-----|------|
| Low | `0 2px 8px rgba(0,0,0,0.06)` | 卡片悬浮 |
| Medium | `0 4px 16px rgba(23,107,82,0.15)` | FAB 按钮 |
| High | `0 4px 24px rgba(23,107,82,0.2)` | 拖拽中的 FAB |
| Top | `0 8px 32px rgba(23,107,82,0.5)` | 拖拽放大中 FAB |

## 6. 动效曲线

| 场景 | 曲线 | 时长 |
|------|------|------|
| Tab 切换 | `ease` | `0.2s` |
| FAB 拖拽 | `cubic-bezier(0.32, 0.72, 0, 1)` | `0.35s` (吸附) |
| FAB 放大 | `cubic-bezier(0.32, 0.72, 0, 1)` | `0.25s` |
| 呼吸动画 | `ease-in-out` | `2.2s` (循环) |
| 弹窗进出 | `cubic-bezier(0.32, 0.72, 0, 1)` | `0.3s` |

## 7. 微信小程序适配

小程序使用 `rpx` 单位（750rpx = 屏幕宽度）：

- CSS 变量用 `rpx` 声明
- 仅 `wx.getSystemInfoSync()` 返回值、胶囊按钮位置、Canvas 坐标使用 `px`
- `100vh` 在小程序中不可靠，使用 `wx.getSystemInfoSync().windowHeight` 动态计算
