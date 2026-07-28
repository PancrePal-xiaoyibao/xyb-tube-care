# Handsoff — 小胰宝·带管护理君

| 项 | 值 |
| --- | --- |
| 日期 | 2026-07-29 |
| 仓库 | `/Users/qinxiaoqiang/Downloads/小胰宝带管护理君` |
| 当前规格 | **v1.1** `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-design-v1.0.md` |
| 状态 | **P0 设计阶段完成 — 待进入 P1 项目骨架搭建** |
| 本文件用途 | 短交接：人离开后下一会话 3 分钟内可续 |

---

## 现在停在哪里

1. **产品设计 v1.1** 为现行权威（对齐医院"肝胆胰脾外科带管出院患者管道引流日志"）。
2. **DB Schema** 14 张核心表已设计，含 `daily_record_tubes` 子表支持多管独立记录。
3. **API 设计** 6 组口径已规划（patient-api / nurse-api / kb-api / ai-api / common-api / snapshot-worker）。
4. **OpenAPI 契约** `openapi/openapi.yaml` 完整的 Schema + Paths 定义。
5. **枚举映射表** `common/enums.ts` 前后端共用唯一真相来源。
6. **设计 Token** `common/theme.ts` + `design/stitch-ui-prompts-v1.md` 设计系统就绪。
7. **环境配置** `.env.local` CloudBase + FastGPT + 微信凭证已配置。
8. **AGENTS.md** 工程规范完备（语言风格、技术栈、安全规范、分期计划）。
9. **未做**：monorepo 骨架、DB 迁移脚本、云函数实现、小程序页面。

---

## 权威文档（只认这些）

| 优先级 | 文件 | 说明 |
| --- | --- | --- |
| **P0 现行** | `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-design-v1.0.md` | 实现以本文件为准 |
| Schema | `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-db-schema.md` | 数据库表设计事实源 |
| API | `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-api-design.md` | API 口径设计 |
| 结构 | `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-project-structure.md` | 项目结构与页面设计 |
| 契约 | `openapi/openapi.yaml` | API 契约事实源 |
| 枚举 | `common/enums.ts` | 枚举映射唯一真相来源 |
| 设计 | `design/stitch-ui-prompts-v1.md` | Stitch UI 设计系统 |

---

## 已锁定的关键产品决策（勿回退）

- **多管支持**: 一个患者可带 1~3 根引流管，`daily_records` 主表 + `daily_record_tubes` 子表设计已锁定。
- **是否清澈**: 使用布尔值 `is_clear`，对齐医院表格（不使用四级 `fluid_nature`）。
- **体温**: 每日一次，不区分早晚。
- **枚举存储英文 snake_case**，前端 `common/enums.ts` 统一映射中文展示。
- **拔管评估三级模型**: 绿(条件接近) / 黄(需观察) / 红(不建议)，所有评估明确标注"建议咨询医生"。
- **分期交付**: P1(骨架) → M1A(患者闭环) → M1B(医护随访) → M2(AI+科普)。
- **技术栈**: CloudBase PG + 云函数 + 微信小程序原生 + TDesign + OpenAPI 契约驱动。
- **仓库许可: 专有、不开源**。
- **语言风格**: 大白话优先、不惊吓、不承诺、不责备、鼓励语与数据分区展示。

---

## 下一会话建议动作（按序）

1. 回读 `AGENTS.md` + `handsoff.md`（本篇），3 分钟内了解当前状态。
2. **启动 P1 项目骨架搭建**:
   - 创建 monorepo 目录结构（`apps/`、`packages/`、`cloudfunctions/`、`db/`）。
   - 创建 15 个 DB 迁移脚本（`cloudfunctions/db-migrate/migrations/`）。
   - 创建 6 个云函数目录占位。
   - 创建小程序页面壳（Tab 页 + 各功能页 wxml/wxss/ts/json 占位）。
3. 同步更新 `dev.log.md` 与 `progress.md`。

---

## 环境与敏感信息

- `.env.local` 已配置 CloudBase 全量参数，**已纳入版本控制**。
- `WECHAT_APP_ID` 待填（小程序接线前才需要）。
- CloudBase 连接待验证（P1 阶段）。

---

## 交接检查

- [x] 现行规格路径写明
- [x] 禁止回退的决策列表
- [x] AGENTS.md 工程规范完备
- [x] 设计系统 v1.0 落地
- [x] 枚举映射唯一真相来源
- [x] OpenAPI 契约完备
- [x] 环境配置就绪
- [x] 下一步 3 步内可执行
