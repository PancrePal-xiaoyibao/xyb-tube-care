# Logo 与 IP 吉祥物使用规范

> **基准版本**：v1.0  
> **Logo 资产目录**：`/logo/`  
> **设计参考**：`logo/Pancrepal_UI_设计规范与核心功能_V2.0.pdf`

## 1. Logo 资产清单

| 文件名 | 尺寸 | 用途 |
|--------|------|------|
| `Pop Mart Character Front View.png` | 原始大图 | IP 吉祥物正面 — 首页欢迎区、AI 助手头像 |
| `Pop Mart Character Front View (2).png` | 原始大图 | IP 吉祥物正面备选 |
| `Pop Mart Character Running (1).png` | 原始大图 | IP 吉祥物奔跑 — 加载态、空状态插图 |
| `61.jpg` | — | 品牌/场景补充素材 |
| `Pancrepal_UI_设计规范与核心功能_V2.0.pdf` | — | 完整品牌设计规范（色彩、字体、组件） |

## 2. Logo 使用场景

### 小程序的 IP 吉祥物

| 场景 | 使用素材 | 尺寸 | 说明 |
|------|----------|------|------|
| 首页欢迎区 | Front View | `120×120rpx` | 与欢迎文案并列 |
| AI 助手 FAB 图标 | Front View (2) | `48×48px` (img) | 悬浮按钮内的圆形头像 |
| 加载页/空状态 | Running | `200×200rpx` | 页面中央插画 |
| 启动页 | Front View | 居中对齐 | Splash Screen |

### Admin 后台

Admin 端不使用 IP 吉祥物，仅使用文字 Logo。

## 3. 安全区域与最小尺寸

```
┌─────────────────┐
│   clear space    │
│  ┌───────────┐  │
│  │           │  │  ← 最小 clear space = 图标宽度的 25%
│  │   LOGO    │  │
│  │           │  │
│  └───────────┘  │
│   clear space    │
└─────────────────┘
```

| 约束 | 值 |
|------|-----|
| 最小尺寸 | `24×24px` (icon only) |
| 安全间距 | Logo 尺寸的 25% |
| FAB 内头像 | `48×48px`，始终 `border-radius: 50%` |

## 4. 使用红线

### ✅ 允许

- 按原始比例缩放（不拉伸、不裁剪主体）
- 使用项目内原版 PNG 素材
- 圆形裁切用于头像/FAB 场景
- 在浅色背景上使用

### ❌ 禁止

- 修改 IP 吉祥物颜色
- 水平镜像翻转
- 添加滤镜、阴影、描边
- 将吉祥物与医疗设备、针管等元素组合
- 在深色背景上直接放置（需加白色底）
- 使用未授权第三方 AI 工具变形或生成吉祥物变体

## 5. 文件命名规范

```
{character}_{pose}_{variant}.{ext}

示例：
Pop Mart Character_Front View.png
Pop Mart Character_Front View (2).png
Pop Mart Character_Running (1).png
```

新素材添加时沿用此命名格式。

## 6. 品牌色关联

IP 吉祥物主色调应与品牌色协调：

| 元素 | 颜色参考 |
|------|----------|
| 吉祥物主体 | 暖色系（自带） |
| 搭配背景 | `canvas` `#F7FAF8` |
| 搭配强调 | `accent` `#176B52` / `brand` `#5EBB92` |

## 7. 跨项目一致性

本规范适用于所有小胰宝（PancrePal）子项目：

- 小胰宝·营养管家（本项目）
- 小胰宝·带管护理君
- 小胰宝·随访助手（规划中）

各子项目在 FAB 图标、首页欢迎区统一使用同一套 IP 素材，保持品牌识别度。
