# 小胰宝小程序开发经验模版集合

> 小胰宝系列通用微信小程序可复用组件、设计规范与开发经验模式。
> 规范优先于实现，单一事实源，跨项目可提取。

## 目录

### 组件

| 组件 | 路径 | 说明 |
|------|------|------|
| `body-point-selector` | `components/body-point-selector/` | 人体可视化选点通用组件 |
| `pain-abdomen-9grid` | `components/pain-abdomen-9grid/` | 腹痛九宫格专用组件 |

### 设计模式

| 模式 | 路径 | 说明 |
|------|------|------|
| Tab Bar | `patterns/tab-bar.md` | 底部导航栏布局、图标、交互规范 |
| FAB 拖拽吸附 | `patterns/fab-drag-snap.md` | 悬浮按钮拖拽、边缘吸附、呼吸动画 |
| Logo 规范 | `patterns/logo.md` | Logo 规格、变体、安全区、使用红线 |
| 路由正则过严 | `patterns/route-regex-over-restriction.md` | 路径参数用 `([^/]+)` 而非 `(\d+)` / `([a-z_]+)`，业务校验放 handler |
| 子页面导航栏 | `patterns/subpage-default-navbar.md` | 非 Tab 子页面用系统默认导航栏，系统自带返回按钮更可靠 |
| 食物多源录入 | `patterns/food-entry-multi-source.md` | **🆕** 搜索/拍照/手动/配料表OCR 四合一食物录入完整设计 |
| 第三方API代理 | `patterns/third-party-api-proxy.md` | **🆕** 云函数安全代理外部 API 通用模式 |
| AI图片识别+OCR | `patterns/ai-vision-ocr-pattern.md` | **🆕** AI 视觉识别与 OCR 文本提取完整实现 |
| 视觉提示词格式约束 | `patterns/visual-prompt-format-constraints.md` | **🆕** AI 食物识别提示词规范：≤4行/≤60字/emoji引导 |
| 公众号文章降级方案 | `patterns/official-account-article-fallback.md` | **🆕** 个人主体小程序打开公众号文章三级降级方案 |
| 小程序UI自检清单 | `patterns/miniprogram-ui-selfcheck.md` | **🆕** C/B/S/P/F 系列强制自检规范 |

### 开发集成指南

| 文档 | 路径 | 说明 |
|------|------|------|
| FastGPT + CloudBase 集成指南 | `patterns/fastgpt-cloudbase-集成指南.md` | FastGPT 文本对话 + 图片分析 + CloudBase 云存储全链路 |
| CloudBase 原生AI多通道 | `patterns/cloudbase-native-ai-multi-channel.md` | HY3 + FastGPT 多通道路由架构 |
| 可复用开发模式 | `patterns/可复用开发模式.md` | 通用 API 代理、图片上传、timeout 诊断、降级等模式提炼 |

### 共享资源

| 资源 | 路径 | 说明 |
|------|------|------|
| Design Tokens | `_shared/design-tokens.md` | 色板、字体、间距、圆角、阴影、动画曲线 |
| 组件索引 | `index.md` | 完整组件列表与使用方式 |

## 适用范围

- 微信小程序（WXML/WXSS/TS）
- 项目中所有 HTML Demo 原型页也需遵循本规范
- 未来新增 UI 元素必须先提炼规范再落代码

## 制作原则

1. **规范优先于实现**：元素行为先形成文档 → 再编码
2. **单一事实源**：同类元素只保留一份最新规范，旧版归档
3. **示例代码即验收标准**：每个规范附最终 CSS/HTML/JS 示例
4. **跨项目可提取**：本目录作为小胰宝开发基准，可被子项目复用
