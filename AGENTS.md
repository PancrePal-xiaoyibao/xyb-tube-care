# AGENTS.md — 小胰宝·带管护理君 项目规范

> 版本: v1.0 | 日期: 2026-07-28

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

### Q3: AI 助手边界怎么保证？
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
