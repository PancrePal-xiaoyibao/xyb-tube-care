# Progress — 小胰宝·带管护理君

| 更新 | 2026-07-29 |
| --- | --- |
| 现行规格 | **v1.1** |
| 总体阶段 | **P0 完成 — 设计阶段就绪 → 待进入 P1 项目骨架搭建** |

---

## 总览

| 工作流 | 状态 | 备注 |
| --- | --- | --- |
| 行业调研（带管监测指标） | ✅ | 百度健康 + FamilyDoctor + 学术文献 |
| 医院真实表格对齐 | ✅ | 肝胆胰脾外科引流日志①②③ |
| 产品规格 v1.0 | ✅ | PRD 完整版 |
| 产品规格 v1.1 | ✅ | 对齐医院表格（多管、诊断、主诊教授、是否清澈） |
| **Git 初建** | ✅ | `.gitignore` + 项目管理文件就绪 |
| **P0 设计交付** | ✅ | PRD + DB + API + 结构 + OpenAPI + 枚举 + 主题 |
| P1 项目骨架 | ⬜ | monorepo 目录、云函数壳、小程序壳、迁移脚本 |
| M1A 患者闭环 | ⬜ | 首页看板 + 每日记录 + 记录历史 + 认证 + 同意书 |
| M1B 医护随访 | ⬜ | 医护端页面 + 拔管评估模型 |
| M2 AI + 科普 | ⬜ | AI 助手 + 科普文章 + 照护绑定 |

---

## P0 设计交付物清单

| # | 交付物 | 状态 |
| --- | --- | --- |
| 1 | PRD v1.1 | ✅ |
| 2 | DB Schema（14 表） | ✅ |
| 3 | API 接口设计 | ✅ |
| 4 | 项目结构设计 | ✅ |
| 5 | AGENTS.md 工程规范 | ✅ |
| 6 | `.env.local` 环境配置 | ✅ |
| 7 | `openapi/openapi.yaml` 契约 | ✅ |
| 8 | `common/enums.ts` 枚举映射 | ✅ |
| 9 | `common/theme.ts` 设计 Token | ✅ |
| 10 | `design/stitch-ui-prompts-v1.md` UI 面板 | ✅ |
| 11 | `README.md` 项目说明 | ✅ |

---

## 分期计划

| 阶段 | 内容 | 状态 |
| --- | --- | --- |
| **P0** | 设计文档 + 规范文件 | ✅ |
| **P1** | monorepo 骨架 + 云函数壳 + 小程序壳 + 迁移脚本 | ⬜ |
| **M1A** | 患者闭环（D1 首页 + D2 每日记录 + D3 记录历史 + D8 认证 + D10 同意书） | ⬜ |
| **M1B** | 医护随访（D6-D7）+ 拔管评估模型 | ⬜ |
| **M2** | AI 助手 + 科普文章 + 照护绑定 | ⬜ |

---

## 最近完成

- **v1.1 修订**: 对齐医院"肝胆胰脾外科带管出院患者管道引流日志"真实表格。
  - `daily_records` 拆分为主表（通用指标）+ `daily_record_tubes` 子表（每管量/颜色/是否清澈）。
  - `patients` 新增 `diagnosis`、`attending_doctor` 字段。
  - `fluid_nature` → `is_clear` 布尔值；体温简化为每日一次。
- **行业调研**: 确认胰腺癌术后带管回家核心监测指标清单与报警信号。
- **P0 全量交付**: PRD + DB Schema + API + 项目结构 + 枚举 + 主题 + OpenAPI。

## 下一步

1. 搭建 monorepo 目录骨架：`apps/`、`packages/`、`cloudfunctions/`、`db/`。
2. 创建 DB 迁移脚本（`cloudfunctions/db-migrate/migrations/` 15 个文件）。
3. 创建云函数占位（`patient-api`、`nurse-api`、`kb-api`、`ai-api`、`common-api`、`snapshot-worker`）。
4. 创建小程序页面壳（Tab 页 + 各功能页 wxml/wxss/ts/json 占位）。
