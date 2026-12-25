# AGENTS.md — 小胰宝·带管护理君 项目规范

> 版本: v1.1 | 日期: 2026-08-02

---

## Product Mission

小胰宝·带管护理君是一个面向胰腺癌术后带管出院患者的小程序，帮助他们每日规范记录引流管相关数据，辅助护士和医生远程评估拔管条件，同时提供 AI 护理助手和科普知识文章。

## Domain: 胰腺癌术后带管护理 — 团队规范

- **产品边界**：教育 / 自我管理 / 随访协助工具。不是诊断、处方、分诊、急救或 24 小时人工监护工具。
- **拔管决策**：所有拔管评估为参考辅助（"建议咨询医生"），最终拔管决策必须由主治医生面诊后作出。
- **禁止**：替代医师拔管决策、自动生成拔管指令、提供未经专业审核的医疗建议。
- **枚举存储**：所有枚举字段（`fluid_color`、`fluid_nature` 等）一律存储英文 `snake_case` 字符，前端展示时通过 `common/enums.ts` 映射表转换为中文。
- **患者名称**：医护端展示时脱敏为"姓+\*"。

## 语言风格原则

- **大白话优先**：引流液 → "引流管流出的液体"，浆液性 → "清亮"，管口感染 → "管子出口发红、肿胀、疼痛、有脓"。
- **不惊吓**："有几个情况值得留意，建议尽早咨询医生" 而非 "危险！立即就医！" 或 "可能感染了！"。
- **不承诺**：不说"很快就能拔管了"，而说"数据看起来很不错，可以咨询医生是否可以拔管了"。
- **不责备**："差一些没关系，坚持记录本身就是很好的习惯" 而非 "你连续 3 天没记录了！"。
- **鼓励语与数据分区展示**：固定位置（首页顶部卡片），不在数据卡片中混合鼓励语。

## 技术栈与工具

| 层次 | 技术 | 说明 |
|------|------|------|
| **前端** | 微信小程序原生 (WXML/WXSS/TS) | 患者端 / 医护端 |
| **组件库** | TDesign MiniProgram | 按设计 Token 映射品牌色 |
| **设计系统** | Stitch UI v3 | 色彩、字体、间距 Token 体系 |
| **后端** | CloudBase 云函数 / Cloud Run | API 层 |
| **数据库** | CloudBase PG (PostgreSQL) | 关系型核心表 |
| **文件存储** | CloudBase 云存储 | 管口照片等 |
| **AI 对话** | FastGPT + RAG | M2 阶段 |
| **契约** | OpenAPI 3.0 | `openapi/openapi.yaml` |
| **环境** | `.env.local` | CloudBase + FastGPT 配置 |
| **迁移** | SQL 按序文件 | `cloudfunctions/db-migrate/migrations/` |

## 项目结构（约定）

```
小胰宝带管护理君/
├── AGENTS.md
├── .env.local
├── docs/superpowers/specs/        # 设计文档
├── design/                        # 设计系统
│   ├── stitch-ui-prompts-v1.md
│   ├── tokens/                    # CSS变量/Less变量
│   └── wireframes/               # 线框图
├── openapi/
│   └── openapi.yaml              # API契约
├── common/                        # 共享库
│   ├── enums.ts                  # 枚举映射
│   ├── constants.ts
│   ├── theme.ts                  # 主题Token
│   └── utils.ts
├── app.{ts,json,wxss}            # 小程序入口
├── pages/                        # 页面（按模块组织）
│   ├── index/                    # 首页看板 (Tab1)
│   ├── record/daily/             # 每日记录
│   ├── record/history/           # 记录历史 (Tab2)
│   ├── ai/chat/                  # AI助手
│   ├── kb/list/                  # 科普列表 (Tab3)
│   ├── kb/detail/                # 科普详情
│   ├── mine/index/               # 我的 (Tab4)
│   ├── mine/profile/             # 患者档案
│   ├── mine/care-binding/        # 照护绑定
│   ├── mine/consent/             # 同意书
│   └── nurse/                    # 医护端页面
├── components/                   # 公共组件
├── packages/api-client/          # API客户端
└── cloudfunctions/               # 云函数
    ├── db-migrate/               # 数据库迁移
    ├── patient-api/              # 患者端API
    ├── nurse-api/                # 医护端API
    ├── kb-api/                   # 科普API
    ├── ai-api/                   # AI对话API
    ├── common-api/               # 通用API
    └── snapshot-worker/          # 快照重算
```

## 开发脚手架：可复用经验模版集合

> 目录：`xyb小程序开发经验模版集合/` — 从兄弟项目积累的微信小程序 + CloudBase 开发经验，本项目可直接复用。

### 使用规则

1. **优先检索**：当任务涉及下方触发词时，先读取对应模版了解已建立的规范和模式，再开始实现。
2. **只读参考**：模版目录内文件不直接修改。实现代码写在项目相应位置。
3. **模版优先**：如果模版目录已有对应模式，遵循之；不另起炉灶。
4. **组件直接复用**：`components/` 下的组件文件可直接复制到本项目 `components/`，按 README 配置属性即可。
5. **云函数参考风格**：`database/cloudbase-handlers/` 展示了标准 handler 写法。
6. **反哺模版**：本项目开发过程中形成的可复用模块/经验，应同步保存到 `xyb小程序开发经验模版集合/` 对应子目录下，并更新其 `AGENTS.md` 索引。

### 按阶段快速路由

#### M1A 阶段（当前：首页看板 + 每日记录 + 记录历史 + 认证 + 同意书）

| 任务 | 参考模版 | 说明 |
|------|---------|------|
| Tab 栏实现 | `patterns/tab-bar.md` ⭐⭐⭐ | 4 Tab + 毛玻璃 + SVG 图标 + 选中态动效 |
| 子页面导航栏 | `patterns/subpage-default-navbar.md` ⭐⭐⭐ | 非 Tab 页用系统默认导航栏 |
| 路由/路径参数 | `patterns/route-regex-over-restriction.md` ⭐⭐⭐ | 用 `([^/]+)` 而非 `(\d+)` |
| 通用 API 调用/上传 | `patterns/可复用开发模式.md` ⭐⭐⭐ | callApi / 图片上传 / timeout 诊断 |
| 管口照片上传 | `patterns/可复用开发模式.md` ⭐⭐⭐ | 图片上传 + 云存储模式 |
| Design Tokens | `_shared/design-tokens.md` ⭐⭐⭐ | 色彩/字体/间距/圆角/阴影/动效 |
| UI 自检 | `patterns/miniprogram-ui-selfcheck.md` ⭐⭐⭐ | C/B/S/P/F 系列自检清单 |
| 功能闭环检查 | `patterns/feature-closure-check.md` ⭐⭐⭐ | 二级/三级页面功能完整性自检 |

#### M1B 阶段（医护随访 + 拔管评估模型）

| 任务 | 参考模版 | 说明 |
|------|---------|------|
| 第三方 API 代理 | `patterns/third-party-api-proxy.md` ⭐⭐⭐ | 密钥锁云函数 + 缓存 + 限流 |
| 人体部位选点 | `components/body-point-selector/` ⭐⭐⭐ | 可改造为引流管位置标记 |

#### M2 阶段（AI 助手 + 科普文章 + 照护绑定）

| 任务 | 参考模版 | 说明 |
|------|---------|------|
| AI 对话集成 | `patterns/fastgpt-cloudbase-集成指南.md` ⭐⭐⭐ | FastGPT + CloudBase 全链路 |
| AI 视觉识别 | `patterns/ai-vision-ocr-pattern.md` ⭐⭐⭐ | FastGPT Vision vs OCR 双路线 |
| AI 提示词约束 | `patterns/visual-prompt-format-constraints.md` ⭐⭐⭐ | ≤4 行 + ≤60 字/行 + emoji 引导 |
| CloudBase 原生 AI | `patterns/cloudbase-native-ai-multi-channel.md` ⭐⭐ | 多通道按优先级分发 |
| 公众号文章 | `patterns/official-account-article-fallback.md` ⭐⭐⭐ | 原生 → web-view → 链接 三级降级 |

#### 通用（跨阶段）

| 任务 | 参考模版 | 说明 |
|------|---------|------|
| 悬浮按钮 FAB | `patterns/fab-drag-snap.md` ⭐⭐⭐ | 自由拖拽 + 吸附边缘 + 呼吸光晕 |
| Logo/品牌规范 | `patterns/logo.md` ⭐⭐⭐ | 吉祥物使用规范 |
| 云函数 handler 写法 | `database/cloudbase-handlers/` ⭐⭐⭐ | 路由/校验/错误处理/兜底 |

### 模版质量等级

| 等级 | 含义 |
|------|------|
| ⭐⭐⭐ 生产验证 | 已上线运行，可直接复用 |
| ⭐⭐ 设计定稿 | 已完成设计但未全量上线，参考为主 |
| ⭐ 草案 | 方向确定，细节可能调整 |

## 开发流程

### 当前阶段：M1A（患者闭环）

1. **先出设计稿再写代码**：线框图 → 确认 → 编码
2. **严格按分期**：M1A 只做 D1(首页看板) + D2(每日记录) + D3(记录历史) + D8(认证) + D10(同意书)，不做 AI、科普、医护端
3. **所有 API 先定义 OpenAPI 契约再实现**
4. **DB 迁移在 `db-migrate` 云函数中管理**，不在其他云函数中直接建表
5. **枚举值只在 `common/enums.ts` 维护一份**
6. **家庭/照护者绑定使用短码机制**，患者生成绑定码分享给家属

### 分期计划

| 阶段 | 内容 | 说明 |
|------|------|------|
| **P0** | 目录空壳、契约骨架、迁移占位 | 项目搭框架 |
| **M1A** | 患者闭环（D1-D3 + D8 + D10） | 首次可发布版本 |
| **M1B** | 医护随访（D6-D7） + 拔管评估模型 | 医护可查看患者数据 |
| **M2** | AI助手 + 科普文章 + 照护绑定 | 完整功能 |

## 编码规范

### TypeScript 规范

- 严格模式 `"strict": true`
- 接口命名：`I` 前缀（如 `IDailyRecord`）
- 枚举：`enum` 定义 + `const enums` 对象映射
- 禁止 `any`，必要时使用 `unknown` + 类型守卫

### WXML 规范

- 事件绑定使用 `bind:xxx` 格式（非 `bindxxx`）
- 条件渲染：优先 `wx:if` 用于不频繁切换的块，`hidden` 用于频繁切换
- 列表渲染必须带 `wx:key`
- 数据绑定使用 `{{}}` 插值，避免在 WXML 中写复杂表达式

### WXSS 规范

- 使用 `rpx` 作为响应式单位
- 颜色值使用设计 Token CSS 变量（如 `var(--brand-base)`）
- 禁止硬编码颜色值（除一次性的占位颜色外）
- 使用 `box-sizing: border-box` 统一盒模型
- `safe-area` 适配底部：`padding-bottom: constant(safe-area-inset-bottom); padding-bottom: env(safe-area-inset-bottom);`

### 云函数规范

- 函数名使用 kebab-case
- 每个云函数独立部署，禁止巨型单函数
- 错误统一返回：`{ code: xxx, message: "xxx", data: null }`
- 数据库查询使用参数化查询，禁止拼接 SQL
- 敏感操作记日志（如删除记录、解除绑定）

## 安全规范

- 密钥仅云函数/服务端；小程序禁止持有管理密钥
- 患者仅可访问自己的数据（通过 RLS + API 层双重校验）
- 医护端通过 `nurse_patient_relations` 关联控制访问权限
- 管口照片使用云存储私有读写 + 临时访问链接
- HTTPS 全程加密
- 所有 API 入口必须校验认证

## 环境变量管理

- 使用 `.env.local` 管理环境变量
- 变量分类：
  - `CLOUDBASE_*` — CloudBase 相关
  - `WECHAT_*` — 微信小程序相关
  - `FASTGPT_*` — AI 对话相关（M2）
- LOCAL / DEV / PROD 三环境分离
- 敏感变量只在云函数中读取，不传递给小程序
- 小程序可读取的变量以 `WX_` 前缀标记

## 常见问题与原则

### Q1: 首页快照怎么更新？
- 小程序启动/前台时拉快照 → `GET /api/v1/patient/dashboard`
- 保存记录成功后 → 入队重算（60s 防抖）
- 异常信号（引流量骤变、感染征象）→ 立即重算
- 客户端禁止私自实现拔管评估公式

### Q2: 怎么处理记录补记？
- 允许补记今天和昨天的记录
- 超过 48 小时的记录只读，不可编辑
- 超出 7 天的历史禁止创建

### Q3: AI 助手边界与默认开关怎么保证？
- **默认关闭**：AI 助手入口默认关闭（`ai_assistant_enabled = false`），在「我的」页面提供开关由用户主动开启/关闭
- 关闭态下隐藏悬浮球与主动入口，拦截直接唤起对话；开启后按以下边界规则运行
- 系统提示词强制声明"我不是医生，不能提供诊断或拔管建议"
- 所有回答携带边界声明
- 无可靠来源时回复"暂时无法可靠回答"
- 红色/黄色警示信号统一回复"建议联系医生确认"

### Q4: 家属代记怎么处理？
- 家属通过患者分享的绑定码绑定
- 代记记录自动标记 `data_confidence = "needs_confirmation"`
- 患者可随时撤销绑定

### Q5: 拔管评估是自动生成的吗？
- 服务端根据记录数据自动计算
- 结果仅为参考辅助，明确标注"建议咨询医生"
- 禁止自动生成拔管指令
- 最终拔管决策必须由主治医生面诊后作出
