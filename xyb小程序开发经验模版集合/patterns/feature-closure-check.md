# 二级三级功能闭环修复

## 问题

「我的」页面下的 6 个子页面存在大量半成品功能——要么 API 路径错配导致功能无效，要么仅有 UI 占位符、无实际数据持久化。

## 根因分析

### 1. 营养目标 API 错配（P0）

`api.getGoals()` 调用 `/goals`，但后端路由是 `GET /patients/:patientId/goals`。`api.upsertGoals()` 只收 1 个参数，但页面传入 2 个。目标编辑完全失效。

**修法**：修正 api.js 中的路径和参数签名，与服务端路由对齐。

### 2. 偏好设置不持久化（P1）

营养目标页的提醒开关、饮食类型、过敏、ONS/EN 等设置全是纯本地状态，页面重载即丢失。

**修法**：使用 `wx.setStorageSync` 本地持久化，key 绑定 patientId 区分多档案。

### 3. 数据导出假闭环（P1）

导出只复制 JSON 到剪贴板，不是真正文件。PDF 显示「后续版本支持」。

**修法**：用 `wx.getFileSystemManager().writeFile` + `wx.openDocument` 实现真文件导出（JSON + CSV），文件导出失败时降级到剪贴板。

### 4. 照护圈管理断裂（P1）

移除成员只在前端 filter，不调 API。权限编辑仅 toast。邀请仅客户端生成随机码，无服务端加入流程。

**修法**：
- 后端新增 6 个 API：`listMembers`、`removeMember`、`updateMemberRole`、`inviteMember`、`joinByInvite`、`joinByCode`
- 新增 `invite_codes` 表
- 前端用真实 API 替换本地模拟
- 新增「加入他人照护圈」入口

### 5. 图表占位符（P2）

个人信息页趋势图显示「功能开发中」。

**修法**：使用已有 echarts 组件，绘制热量/蛋白质/体重趋势折线图。

### 6. 记录编辑占位符（P2）

记录详情编辑按钮只弹出 toast。

**修法**：实现底部弹出编辑表单，支持各类型特有字段编辑，调用 PATCH 接口保存后刷新。

## 修复清单

| 文件 | 变更 |
|------|------|
| `services/api.js` | 修正 getGoals/upsertGoals 签名和路径；新增 listMembers/removeMember/updateMemberRole/inviteMember/joinByInvite/joinByCode |
| `pages/nutrition-goals/index.js` | 新增 preference 本地持久化（loadPreferences/savePreferences） |
| `pages/data-export/index.js` | onExport 重写为文件导出（JSON/CSV）；新增 toCSV/saveAndOpen |
| `pages/data-export/index.wxml` | PDF → JSON，文案修正 |
| `pages/data-export/index.wxss` | 移除 PDF 样式 |
| `pages/care-circle/index.js` | 全部重写，使用真实 API；新增 join-by-code |
| `pages/care-circle/index.wxml` | 重写，适配新 API 字段；新增邀请码弹窗和加入弹窗 |
| `pages/care-circle/index.wxss` | 新增弹窗和输入框样式 |
| `pages/record-detail/index.js` | 新增编辑表单和保存逻辑；新增 EDIT_FIELDS 定义 |
| `pages/record-detail/index.wxml` | 新增编辑弹窗 |
| `pages/record-detail/index.wxss` | 新增编辑弹窗样式 |
| `pages/personal-info/index.js` | 新增趋势图渲染（echarts）；新增 loadChartData/switchChartMetric |
| `pages/personal-info/index.wxml` | 图表占位符 → echarts canvas；新增指标选择器 |
| `pages/personal-info/index.json` | 注册 ec-canvas 组件 |
| `pages/personal-info/index.wxss` | 新增 chart-container/chart-type-tab 样式 |
| `cloudbase/functions/api/handlers/circle.js` | 新增 listMembers/removeMember/updateMemberRole/inviteMember/joinByInvite/joinByCode |
| `cloudbase/functions/api/handlers/index.js` | 新增 6 个路由 |
| `db/migrations-mysql/09-invite-codes.sql` | 新建 invite_codes 表 |
| `xyb小程序开发经验模版集合/patterns/feature-closure-check.md` | 本文档 |

## 自检清单（新增页面功能时）

```
[ ] API 路径与后端路由一致（检查参数数量和顺序）
[ ] 设置类功能有持久化（setStorageSync 或后端 API）
[ ] 导出/分享有真正的文件操作（非剪贴板）
[ ] 管理类操作有对应的后端 API（非前端 filter）
[ ] 占位符功能有明确的实现时间或已移除
[ ] 弹窗/模态框符合小程序 UI 规范
```
