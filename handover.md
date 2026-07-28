# Handover — 完整交接包

| 项 | 值 |
| --- | --- |
| 项目 | 小胰宝·带管护理君 / PancreaPal Tube Care |
| 交接日期 | 2026-07-29 |
| 交接范围 | P0 设计阶段完成 → 待进入 P1 项目骨架搭建 |
| 接收方 | 后续 Agent / 开发者 / Ethan |

---

## 1. 项目目标

为胰腺癌术后带管出院患者提供每日引流管数据记录工具，帮助患者规范自护，辅助护士和医生远程评估拔管条件，同时提供 AI 护理助手和科普知识文章。

- 每日记录引流管数据（引流量、颜色、清澈度、体温、管口状况、腹痛、饮食、排便）
- 支持 1~3 根引流管各自独立记录（对齐医院真实表格）
- 自动拔管评估（绿/黄/红三级，仅为参考辅助）
- **明确非诊断、非处方、非实时监护**

技术取向：微信小程序（患者端 + 医护端）；CloudBase 云函数 + PG 数据库；OpenAPI 契约驱动；枚举英存中显。

---

## 2. 文档地图

```
docs/
  superpowers/
    specs/
      2026-07-28-pancreapal-tube-care-design-v1.0.md     # ★ 现行 PRD
      2026-07-28-pancreapal-tube-care-db-schema.md        # DB Schema
      2026-07-28-pancreapal-tube-care-api-design.md       # API 设计
      2026-07-28-pancreapal-tube-care-project-structure.md # 项目结构
design/
  stitch-ui-prompts-v1.md    # Stitch 设计系统 v1.0
  tokens/
openapi/
  openapi.yaml               # API 契约
common/
  enums.ts                   # 枚举映射表
  theme.ts                   # 设计 Token
AGENTS.md                    # 工程规范
.env.local                   # 环境变量（已入版本控制）
handsoff.md                  # 短交接
handover.md                  # 本文件
dev.log.md                   # 版本日志（只追加）
progress.md                  # 任务跟踪
```

---

## 3. 规格演进摘要

| 版本 | 要点 |
| --- | --- |
| v1.0 | 初版设计：参考营养小程序格式，完成 PRD + DB + API + OpenAPI |
| **v1.1** | 对齐医院表格：多管支持（`daily_record_tubes` 子表）、诊断/主诊教授、`is_clear` 布尔值、体温简化 |

---

## 4. 架构要点（实现必遵）

1. **多管独立记录**: `daily_records`（主表）↔ `daily_record_tubes`（子表），每管独立量/颜色/清澈度。
2. **枚举英存中显**: 所有枚举字段存储英文 `snake_case`，前端 `common/enums.ts` 统一映射中文。
3. **读模型服务端计算**: 首页快照 `dashboard_snapshots`；保存后入队重算（60s 防抖）；异常信号立即重算。
4. **拔管评估仅为参考**: 明确标注"建议咨询医生"，禁止自动生成拔管指令。
5. **安全三层**: RLS + API 层校验 + 医护端关联控制。
6. **分期交付**: P1（骨架）→ M1A（患者闭环）→ M1B（医护随访）→ M2（AI+科普）。

---

## 5. 里程碑边界

| 阶段 | 做 | 不做 |
| --- | --- | --- |
| **P0** | PRD、DB Schema、API 设计、OpenAPI、枚举、主题、环境配置 | 代码实现 |
| **P1** | monorepo 骨架、迁移脚本、云函数壳、小程序页面壳 | 业务逻辑 |
| **M1A** | 首页看板、每日记录、记录历史、认证、同意书 | AI、科普、医护端 |
| **M1B** | 医护随访、拔管评估模型 | AI 助手 |
| **M2** | AI 助手（FastGPT+RAG）、科普文章、照护绑定 | — |

---

## 6. 数据库核心表（14 张）

| 表 | 说明 | 阶段 |
| --- | --- | --- |
| `patients` | 患者档案（含诊断/主诊教授） | M1A |
| `tube_info` | 引流管信息 | M1A |
| `daily_records` | 每日记录主表（通用指标） | M1A |
| `daily_record_tubes` | 每管每日引流数据（子表） | M1A |
| `amylase_records` | 淀粉酶检测记录 | M1A |
| `tube_site_photos` | 管口照片 | M1A |
| `dashboard_snapshots` | 首页快照（读模型） | M1A |
| `nurse_patient_relations` | 医护-患者关联 | M1B |
| `contact_logs` | 医护联系记录 | M1B |
| `kb_articles` | 科普文章 | M2 |
| `kb_categories` | 文章分类 | M2 |
| `user_favorites` | 用户收藏 | M2 |
| `care_bindings` | 照护绑定 | M2 |
| `user_consents` | 用户同意记录 | M1A |

---

## 7. 已知风险（交接提醒）

- 枚举阈值（引流量拔管标准、颜色判断）需医学审核，**不阻塞**工程开工。
- 一期范围仍需纪律：抵制提前做 M2 功能。
- `WECHAT_APP_ID` 待填（小程序接线前才需要）。
- CloudBase PG 连接待 P1 阶段验证。

---

## 8. 如何继续（接收方清单）

1. `git log -1 --stat` 确认最新提交；查看 `handsoff.md` 了解当前状态。
2. 通读 `AGENTS.md` 工程规范。
3. 回读 PRD v1.1（`docs/superpowers/specs/2026-07-28-pancreapal-tube-care-design-v1.0.md`）。
4. **启动 P1**：monorepo 骨架 → 迁移脚本 → 云函数壳 → 小程序页面壳。
5. 同步更新 `dev.log` 与 `progress.md`。

---

## 9. 联系与决策权

- 产品决策与范围裁剪：Ethan
- 医学规则默认值微调：医学审核人（待指定）
- 工程实现：按 v1.1；冲突时升级 Ethan，不静默改主线
