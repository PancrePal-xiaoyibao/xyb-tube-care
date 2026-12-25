# 小胰宝·带管护理君

> 胰腺癌术后带管出院患者的每日引流管护理记录、拔管评估辅助、AI 助手 + 护理科普知识平台

## 产品定位

- **名称**: 小胰宝·带管护理君
- **用户**: 胰腺癌术后带管出院患者 + 家属 + 护士 & 医生
- **核心功能**:
  - 每日规范记录引流管数据（引流量、颜色、性状、淀粉酶、管口状况、体温等）
  - 自动生成拔管条件评估参考（绿/黄/红三级）
  - AI 护理助手（基于知识库的智能问答）
  - 护理科普知识文章（分类浏览 + 搜索）
  - 医护端患者随访管理
- **产品边界**: 教育 / 自我管理 / 随访协助工具，不是诊断工具
- **技术栈**: CloudBase（云开发）+ 微信小程序

## 快速开始

1. 克隆项目
2. 配置 `.env.local`（参考 `.env.local.example`）
3. 安装依赖: `cd cloudfunctions/<fn> && npm install`
4. 初始化数据库: 部署 `db-migrate` 云函数并执行迁移
5. 启动开发: 微信开发者工具打开项目

## 设计文档

| 文档 | 说明 |
|------|------|
| [PRD 产品设计](./docs/superpowers/specs/2026-07-28-pancreapal-tube-care-design-v1.0.md) | 完整产品需求规格 |
| [数据库 Schema](./docs/superpowers/specs/2026-07-28-pancreapal-tube-care-db-schema.md) | 数据库表结构设计 |
| [API 接口设计](./docs/superpowers/specs/2026-07-28-pancreapal-tube-care-api-design.md) | 接口规范 |
| [项目结构](./docs/superpowers/specs/2026-07-28-pancreapal-tube-care-project-structure.md) | 目录结构与组件设计 |
| [AGENTS.md](./AGENTS.md) | 开发规范与约定 |

## 开发分期

| 阶段 | 内容 | 状态 |
|------|------|------|
| **P0** | 项目骨架搭建、契约定义 | 设计中 |
| **M1A** | 患者闭环：首页看板 + 每日记录 + 记录历史 + 认证 | 待开发 |
| **M1B** | 医护随访：患者列表 + 患者详情 + 拔管评估模型 | 待开发 |
| **M2** | AI 助手 + 科普文章 + 照护绑定 | 待开发 |

## 环境变量

| 变量 | 说明 |
|------|------|
| `CLOUDBASE_ENV_ID` | CloudBase 环境 ID |
| `CLOUDBASE_DATABASE_URL` | PG 数据库连接串（仅服务端） |
| `WECHAT_APP_ID` | 微信小程序 AppID（仅云函数） |
| `FASTGPT_BASE_URL` | FastGPT 服务地址（M2, 仅服务端） |

## 许可协议

本项目公开仓库采用 **不可商用协议**：
- 代码与原型：[PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/)
- 文档与设计规范：[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

详见 [LICENSE](./LICENSE)。未经书面授权禁止用于任何商业用途。
