# Dev Log — 小胰宝·带管护理君

按时间倒序追加。格式：`## YYYY-MM-DD` + 条目。

---

## 2026-07-29

### v1.1 修订：对齐医院真实表格

- **医院表格参照**: 肝胆胰脾外科带管出院患者管道引流日志，支持 ①②③ 多管独立记录。
- **`daily_records` 拆分为主表+子表**: `daily_records`（通用指标：体温/管口/腹痛/饮食/排便）+ `daily_record_tubes`（每管：量/颜色/是否清澈）。
- **`patients` 新增字段**: `diagnosis`（诊断）、`attending_doctor`（主诊教授）。
- **简化指标**:
  - `fluid_nature`（四级性状）→ `is_clear`（是否清澈布尔值）。
  - `temp_morning` + `temp_evening` → `temperature`（每日一次）。
- **枚举移除**: `FluidNature` 枚举（`common/enums.ts`）；新增 `IsClear` 映射表。
- **OpenAPI 更新**: 新增 `DailyTubeData`、`TubeInfoInput` schema；Request/Response 同步更新。
- 受影响文件：PRD、DB Schema、枚举、OpenAPI 契约。

### 行业调研：胰腺癌术后带管监测指标清单

- 多来源搜索（百度健康、FamilyDoctor、学术文献）确认带管回家核心监测指标。
- 引流液颜色关键判断标准：鲜红→出血、深棕/绿→胆瘘、乳白→乳糜漏、浑浊脓性→感染。
- 拔管条件确认：连续 2-3 天 < 20-30ml + 清亮 + 淀粉酶正常 + 体温正常 + 影像学无积液。
- 报警信号：大量鲜红、浑浊脓性+发热、管脱出、持续高热、剧烈腹痛。

---

## 2026-07-28

### P0 设计阶段完成

- **PRD v1.0**: `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-design-v1.0.md` — 产品需求规格（产品边界、功能模块、拔管评估模型、分期规划）。
- **DB Schema**: `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-db-schema.md` — 13 张核心表 + RLS 安全策略 + 15 个迁移脚本。
- **API 设计**: `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-api-design.md` — 6 组 API 口径（患者端/医护端/科普/AI/通用）。
- **项目结构设计**: `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-project-structure.md` — 完整目录结构、页面拆解、数据流。
- **Agents.md**: 项目规范（语言风格、技术栈、编码规范、安全规范）已建立。
- **OpenAPI 契约**: `openapi/openapi.yaml` 完整 API 定义。
- **枚举与设计 Token**: `common/enums.ts` + `common/theme.ts` + `design/stitch-ui-prompts-v1.md`。
- **环境配置**: `.env.local` CloudBase + FastGPT + 微信凭证配置。
- 参考项目：营养小程序（AGENTS.md、设计系统、.env.local 格式）。

### Git 初始化

- 仓库初始化、`.gitignore`、`handsoff.md`、`handover.md`、`dev.log.md`、`progress.md` 建立。

---

## 2026-07-29（下午）

### 小程序交互原型 v1 开发

- **`docs/miniprogram-demo.html`**: 全功能可交互HTML原型，模拟小程序核心页面。
  - **首页 (Tab1)**: 引流管数据卡片（量/颜色/管口） + 注意事项清单 + 内嵌人体图引导区。
  - **人体图引导**: 红点标注引流管位置（百分比定位），点击→跳记录表单→完成→变绿。支持管理面板增删改（最多4根）。
  - **记录表单**: 引流量/颜色选择器/清澈度/体温/管口状况/饮食/排便/备注/照片上传。
  - **趋势页 (Tab2)**: 每管引流量柱状图 + 颜色变化时间线 + **AI Agent 智能分析报告**。
  - **我的页 (Tab4)**: 患者档案 + 引流管管理弹窗（可视化编辑，不再依赖 prompt()）。
  - 设计系统：Stitch UI v3 Token（`--brand`, `--accent`, `--danger`, `--caution`, `--canvas` 等）。
  - 数据：内置 7 天模拟历史数据（historyData）+ 2 根引流管（腹腔/胆肠）。

### AI Agent 分析引擎

- 内嵌系统提示词：胰腺癌术后带管护理分析助手。
- 分析维度：整体评价 / 分管分析 / 风险信号 / 科普提示。
- 规则引擎：
  - 引流量 <30ml → 拔管条件趋近
  - 骤增 >50ml → 关注堵塞/感染
  - 颜色规则（dangerColors: 鲜红/暗红/脓性/陶土/乳糜；cautionColors: 淡红/褐色/墨绿）
  - 体温 >37.3 → 感染信号
  - 管口异常 → 局部感染风险
- 输出：结构化报告卡片（评级徽章/关键指标/分管分析/信号列表/科普Tips）。
- 底部标注"AI分析仅供参考 · 最终诊断请咨询主治医生"。

### 修复记录

- **人体图不显示**: 中文文件名路径问题 → 复制为 `docs/tube-guide-illustration.png`。
- **引导页独立全屏**: `fixed` 覆盖层 → 改为首页内嵌 `.guide-section` 卡片。
- **热点数字偏离**: 圆圈 Unicode `①②` → 普通数字 `1 2 3 4`，扩大热点到40px。
- **管理引流管打不开**: `prompt()` 在 IDE 预览不可用 → 改为底部弹窗式管理面板（Modal Sheet）。

---

## 2026-07-29（晚上）

### 引流管模型与色卡大调整（v1.2-prototype）

- **色卡改造** (`docs/miniprogram-demo.html`):
  - 取消色块边框，改为选中放大 + 阴影效果。
  - 精简为 6 色：`乳糜 → 金黄色 → 黄绿色 → 墨绿色 → 暗红色 → 鲜红色`。
  - 移除：陶土色、淡红色、褐色、浑浊脓性。
  - 更新记录表单 color-picker-1 / color-picker-2。

- **引流管类型功能移除**:
  - 删除腹腔/胆肠/胰肠等医学类型概念。
  - 改为**位置描述**：右上腹 / 右下腹 / 左上腹 / 左下腹。
  - 新增 `TUBE_POSITIONS` 常量，统一维护位置文案与人体图坐标映射。
  - `tubes` 和 `tubeGuideConfig` 改为 `{ id, position, completed }` 结构。

- **人体图热点改造**:
  - 热点坐标不再硬编码，由 `getTubePositionMeta(positionKey)` 自动映射。
  - 左上腹 (`x:42%, y:45%`)、右下腹 (`x:58%, y:62%`) 等位置可视化。
  - 编号圆圈按上/下侧标记差异化定位：上侧圆心位于红点正上方（`translate(-50%, -75%)`），圆圈下 1/4 遮挡红点；下侧圆心位于红点正下方（`translate(-50%, -25%)`），圆圈上 1/4 遮挡红点。圆心与红点保持列对齐，4 管布局对称不交叉。图标尺寸收敛为 36px。

### 色卡修正（v1.2-prototype 迭代）

- **`docs/miniprogram-demo.html` 记录页色卡**:
  - 补回 **褐色**（`brown`，#5）。
  - 调整 **鲜红色/暗红色** 顺序为 6/7（`bright_red` → `dark_red`）。
  - 最终 7 色顺序：金黄色 → 黄绿色 → 墨绿色 → 褐色 → 鲜红色 → 暗红色 → 乳糜（乳糜放第二行）。

- **我的-引流管管理改造**:
  - 移除名称输入框和 XY 坐标。
  - 改为下拉选择：右上腹/右下腹/左上腹/左下腹引流管。
  - 自动检测重复位置，新增时从剩余位置中选择。

- **记录表单改造**:
  - 移除"引流管类型"和"引流管名称"字段。
  - 表单标题直接显示位置文案（如"左上腹引流管"）。

- **趋势页 & AI 报告同步**:
  - 趋势页标题改为位置文案。
  - AI 分析报告风险信号使用位置文案。
  - AI 颜色风险规则同步精简为 6 色。

### 受影响文件

- `docs/miniprogram-demo.html` (主文件，多次迭代)
- `docs/tube-guide-illustration.png` (新增)
- `common/enums.ts` (v1.1 修订)
- `design/stitch-ui-prompts-v1.md` (v1.1 修订)
- `preview.html` (新增)
