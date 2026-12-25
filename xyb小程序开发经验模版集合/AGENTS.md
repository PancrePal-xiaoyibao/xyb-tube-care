# AGENTS.md — 小胰宝·可复用开发经验模版

> **AI Agent 引导清单**。当任务涉及微信小程序开发、CloudBase 集成、食物营养数据、AI 视觉识别时，检索本目录可复用资产。

## 快速路由

根据任务关键词定位到对应模版文件（**只读参考，不修改本目录文件**）：

### 组件 (`components/`)

| 触发词 | 文件 | 说明 |
|--------|------|------|
| 人体图、选点、身体部位、引流管位置 | `components/body-point-selector/README.md` | 底图 + 绝对定位指示点 + 百分比坐标。源码在 `*.js/wxml/wxss` |
| 腹痛、九宫格、腹部、疼痛评分、NRS | `components/pain-abdomen-9grid/README.md` | 基于 body-point-selector 封装，集成评分/频率/性质。源码在 `*.js/wxml/wxss` |

### 设计模式 (`patterns/`)

| 触发词 | 文件 | 说明 |
|--------|------|------|
| tabBar、底部导航、FAB、凸起按钮 | `patterns/tab-bar.md` | 4 Tab + 毛玻璃 + SVG 图标 + 选中态动效 |
| 悬浮按钮、拖拽、吸附、FAB 动画 | `patterns/fab-drag-snap.md` | 自由拖拽 + 松手吸附边缘 + 呼吸光晕 |
| Logo、吉祥物、品牌、IP 形象 | `patterns/logo.md` | 5 个资产文件 + 使用场景 + 禁止行为 |
| 路由、正则、路径参数、404 | `patterns/route-regex-over-restriction.md` | 用 `([^/]+)` 而非 `(\d+)`，业务校验放 handler |
| 导航栏、返回按钮、子页面标题 | `patterns/subpage-default-navbar.md` | 非 Tab 页用系统默认导航栏，不自定义 |
| 食物录入、搜索、拍照、配料表、OCR | `patterns/food-entry-multi-source.md` | 4 种录入路径 + 优先级链 + fallback |
| API 代理、密钥保护、云函数、第三方 | `patterns/third-party-api-proxy.md` | 密钥锁云函数 + 缓存 + 限流 + 格式转换 |
| AI 识别、视觉、OCR、菜品、图片分析 | `patterns/ai-vision-ocr-pattern.md` | FastGPT Vision vs 百度 OCR 双路线 + fallback |
| 提示词、prompt、格式约束、视觉 | `patterns/visual-prompt-format-constraints.md` | ≤4 行 + ≤60 字/行 + emoji 引导 |
| 公众号、文章、三段式、openOfficialAccountArticle、web-view | `patterns/official-account-article-fallback.md` | 原生 → web-view 跳板 → 复制链接 三级降级 |
| UI 自检、rpx、scroll-view、弹窗、safe-area、层级 | `patterns/miniprogram-ui-selfcheck.md` | C/B/S/P/F 系列自检清单 |
| FastGPT、CloudBase、集成、对话、图片分析 | `patterns/fastgpt-cloudbase-集成指南.md` | 全链路：文本 + Vision + 云存储 |
| CloudBase AI、多通道、HY3、rag-dispatcher | `patterns/cloudbase-native-ai-multi-channel.md` | 按优先级分发到不同模型 |
| 闭环、检查清单、功能完整性 | `patterns/feature-closure-check.md` | 二级/三级页面功能完整性自检 |
| 拍照、食物识别、分步向导 | `patterns/photo-food-recognize.md` | 拍照→识别→确认→保存 四步 |
| 通用模式、API 调用、上传、降级 | `patterns/可复用开发模式.md` | callApi / 图片上传 / timeout 诊断 |

### 数据库资产 (`database/`)

| 触发词 | 文件 | 说明 |
|--------|------|------|
| 食物成分、营养、热量、蛋白质、fat、中国食物成分表 | `database/food-composition/` | 239 条，schema.sql + seed.sql + data.csv |
| GI、血糖生成指数、升糖 | `database/food-gi/` | 247 条，schema.sql + seed.sql + data.csv + data.json |
| 云函数、handler、食物搜索、food-search | `database/cloudbase-handlers/` | food-search / food-detail / food-composition |

### 共享设计令牌 (`_shared/`)

| 触发词 | 文件 | 说明 |
|--------|------|------|
| 色彩、色板、主题色、字体、间距、圆角、阴影、动效、design tokens | `_shared/design-tokens.md` | 完整 CSS 变量 + 使用规范 |

---

## 按任务类型路由

```
┌─ 新建小程序页面
│   ├─ 需要 tabBar？ → patterns/tab-bar.md
│   ├─ 需要导航栏？ → patterns/subpage-default-navbar.md
│   └─ 完工后自检 → patterns/miniprogram-ui-selfcheck.md
│
├─ 食物营养功能
│   ├─ 建表 → database/food-composition/schema.sql + database/food-gi/schema.sql
│   ├─ 导入数据 → database/food-composition/seed.sql + database/food-gi/seed.sql
│   ├─ 写云函数 → database/cloudbase-handlers/README.md（参考各 handler）
│   └─ 前端录入页 → patterns/food-entry-multi-source.md
│
├─ AI 功能（对话 / 图片识别）
│   ├─ 对话 → patterns/fastgpt-cloudbase-集成指南.md
│   ├─ 图片识别 → patterns/ai-vision-ocr-pattern.md
│   ├─ 拍照食物 → patterns/photo-food-recognize.md
│   ├─ CloudBase 原生 AI → patterns/cloudbase-native-ai-multi-channel.md
│   └─ 提示词格式化 → patterns/visual-prompt-format-constraints.md
│
├─ 公众号文章
│   └─ 打开策略 → patterns/official-account-article-fallback.md
│
├─ API / 后端集成
│   ├─ 第三方 API 代理 → patterns/third-party-api-proxy.md
│   └─ 通用模式 → patterns/可复用开发模式.md
│
├─ 路由 / 导航
│   ├─ 路径参数正则问题 → patterns/route-regex-over-restriction.md
│   └─ 子页面导航 → patterns/subpage-default-navbar.md
│
├─ UI 组件
│   ├─ 悬浮按钮 → patterns/fab-drag-snap.md
│   ├─ 人体选点 → components/body-point-selector/README.md
│   └─ 腹痛九宫格 → components/pain-abdomen-9grid/README.md
│
├─ 品牌 / 视觉
│   ├─ Logo 规范 → patterns/logo.md
│   └─ Design Tokens → _shared/design-tokens.md
│
└─ 质量检查
    ├─ UI 自检 → patterns/miniprogram-ui-selfcheck.md
    └─ 功能闭环 → patterns/feature-closure-check.md
```

---

## 使用规则（Agent 必读）

1. **本目录为只读参考**，不修改本目录内任何文件。实现代码写在项目相应位置。
2. **优先检索本目录**：当任务涉及上述触发词时，先读取对应模版了解已建立的规范和模式，再开始实现。
3. **模版优先于自由发挥**：如果本目录已有对应模式，遵循之；不另起炉灶。
4. **组件直接复用**：`components/` 下的组件文件可直接复制到 `apps/miniprogram/components/`，按 README 配置属性即可使用。
5. **数据库按需建表**：`database/` 下的 schema.sql 可直接在 CloudBase PG 执行，seed.sql 为全量数据。
6. **云函数参考风格**：`database/cloudbase-handlers/` 展示了 handler 标准写法（路由、参数校验、错误处理、API 兜底）。

## 模版质量等级

本目录模版标注质量等级，帮助判断可依赖程度：

| 等级 | 标记 | 含义 |
|------|------|------|
| ⭐⭐⭐ | 生产验证 | 已上线运行，代码与文档同源 |
| ⭐⭐ | 设计定稿 | 已完成设计但未全量上线 |
| ⭐ | 草案 | 设计方向确定，细节可能调整 |

## 目录清单（完整）

```
xyb小程序开发经验模版集合/
├── AGENTS.md  ← 本文件（Agent 引导）
├── README.md  ← 人类可读概览
├── index.md   ← 索引导航
│
├── _shared/
│   └── design-tokens.md           ⭐⭐⭐ 色彩/字体/间距/圆角/阴影/动效
│
├── components/
│   ├── body-point-selector/       ⭐⭐⭐ 人体可视化选点
│   └── pain-abdomen-9grid/        ⭐⭐⭐ 腹痛九宫格
│
├── database/
│   ├── food-composition/          ⭐⭐⭐ 食物成分表（239 条）
│   ├── food-gi/                   ⭐⭐⭐ 食物 GI 表（247 条）
│   └── cloudbase-handlers/        ⭐⭐⭐ 云函数 handler 示例
│
└── patterns/
    ├── tab-bar.md                       ⭐⭐⭐ Tab 栏规范
    ├── fab-drag-snap.md                 ⭐⭐⭐ 悬浮按钮
    ├── logo.md                          ⭐⭐⭐ Logo 规范
    ├── route-regex-over-restriction.md  ⭐⭐⭐ 路由正则
    ├── subpage-default-navbar.md         ⭐⭐⭐ 导航栏
    ├── food-entry-multi-source.md       ⭐⭐   食物多源录入
    ├── third-party-api-proxy.md         ⭐⭐⭐ API 代理
    ├── ai-vision-ocr-pattern.md         ⭐⭐⭐ AI 视觉
    ├── visual-prompt-format-constraints.md ⭐⭐⭐ 提示词约束
    ├── official-account-article-fallback.md ⭐⭐⭐ 公众号文章
    ├── miniprogram-ui-selfcheck.md      ⭐⭐⭐ UI 自检
    ├── fastgpt-cloudbase-集成指南.md     ⭐⭐⭐ FastGPT 集成
    ├── cloudbase-native-ai-multi-channel.md ⭐⭐ CloudBase AI
    ├── feature-closure-check.md         ⭐⭐⭐ 功能闭环
    ├── photo-food-recognize.md          ⭐⭐   拍照识别
    └── 可复用开发模式.md                ⭐⭐⭐ 通用模式
```
