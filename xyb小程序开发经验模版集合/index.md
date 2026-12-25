# 小胰宝小程序开发经验模版集合 — 索引

> 小胰宝通用微信小程序可复用组件、设计模式与开发经验。
> 与项目业务解耦，可跨项目复用。

## 组件列表

| 组件 | 路径 | 说明 | 状态 |
|------|------|------|------|
| `body-point-selector` | `components/body-point-selector/` | 人体可视化选点通用组件 | ✅ |
| `pain-abdomen-9grid` | `components/pain-abdomen-9grid/` | 腹痛九宫格专用组件（基于 body-point-selector） | ✅ |

## 设计模式

| 模式 | 路径 | 说明 |
|------|------|------|
| FAB 拖拽吸附 | `patterns/fab-drag-snap.md` | 悬浮按钮拖拽与边缘吸附 |
| Logo 规范 | `patterns/logo.md` | Logo 使用规范 |
| Tab Bar | `patterns/tab-bar.md` | 自定义 Tab Bar 设计 |
| 路由正则过严 | `patterns/route-regex-over-restriction.md` | 路径参数不应做业务校验，避免过度限制导致 404 |
| 子页面导航栏 | `patterns/subpage-default-navbar.md` | 非 Tab 子页面用系统默认导航栏，自带返回按钮 |
| 功能闭环检查 | `patterns/feature-closure-check.md` | 二级三级页面功能完整性自检与修复清单 |
| 拍照食物识别 | `patterns/photo-food-recognize.md` | AI 拍照识别 + 分步向导 + 结构化数据提取 + 用户确认 |
| 食物多源录入 | `patterns/food-entry-multi-source.md` | **🆕** RollTools优先 → FastGPT RAG+VLLM 菜品识别 → 百度OCR配料表(FastGPT兜底) |
| 第三方API代理 | `patterns/third-party-api-proxy.md` | **🆕** 云函数安全代理外部 API 通用模式（密钥保护/缓存/限流） |
| 公众号文章三段式打开 | `patterns/official-account-article-fallback.md` | **🆕** 小程序打开公众号文章的三段式降级策略（原生→web-view→复制链接） |
| AI图片识别+OCR | `patterns/ai-vision-ocr-pattern.md` | **🆕** FastGPT RAG+VLLM 菜品识别 + 百度OCR配料表（含fallback链设计） |
| CloudBase 原生 AI 多通道 | `patterns/cloudbase-native-ai-multi-channel.md` | **🆕** CloudBase 原生 AI（HY3）不走标准 init，独立 SDK + FastGPT 多通道降级 |
| DB字段适配 | `patterns/food-entry-multi-source.md` §9.2 | **🆕** OCR/API新字段 → `meal_items` 表映射 + 迁移脚本 `11-*.sql` |

## 开发集成指南

| 文档 | 路径 | 说明 |
|------|------|------|
| FastGPT + CloudBase 集成指南 | `patterns/fastgpt-cloudbase-集成指南.md` | 文本对话 + 图片分析 + 云存储全链路 |
| 可复用开发模式 | `patterns/可复用开发模式.md` | API 代理、图片上传、timeout 诊断等通用模式 |

## 共享资源

| 资源 | 路径 | 说明 |
|------|------|------|
| Design Tokens | `_shared/design-tokens.md` | 色板、间距、字体、圆角、阴影 |

## 使用方式

在微信小程序 `app.json` 或页面 `.json` 中注册：

```json
{
  "usingComponents": {
    "body-point-selector": "/xyb小程序开发经验模版集合/components/body-point-selector/body-point-selector"
  }
}
```

> 注意：本目录需在项目根级别；若放置在子目录，路径相应调整。
