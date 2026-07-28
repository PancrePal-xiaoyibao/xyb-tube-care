# 小胰宝·带管护理君 — 项目结构设计

> 版本: v1.0 | 日期: 2026-07-28

---

## 1. 目录结构

```
小胰宝带管护理君/
├── .env.local                              # 环境变量
├── AGENTS.md                               # 项目规范
├── README.md                               # 项目说明
├── project.config.json                     # 小程序项目配置
├── project.private.config.json             # 个人配置（不提交）
│
├── docs/                                   # 文档
│   └── superpowers/
│       └── specs/
│           ├── 2026-07-28-pancreapal-tube-care-design-v1.0.md
│           ├── 2026-07-28-pancreapal-tube-care-db-schema.md
│           └── 2026-07-28-pancreapal-tube-care-api-design.md
│
├── design/                                 # 设计系统
│   ├── stitch-ui-prompts-v1.md             # 主题Token定义
│   ├── tokens/
│   │   ├── colors.css                      # 色彩变量
│   │   ├── typography.css                  # 字体排版
│   │   ├── spacing.css                     # 间距
│   │   └── README.md                       # Token清单
│   └── wireframes/
│       ├── index-dashboard.png
│       ├── record-daily.png
│       ├── record-history.png
│       ├── ai-chat.png
│       ├── kb-list.png
│       ├── kb-detail.png
│       ├── mine-index.png
│       └── nurse-patient-list.png
│
├── openapi/                                # API契约
│   └── openapi.yaml                        # OpenAPI 3.0 规格
│
├── common/                                 # 共享库
│   ├── enums.ts                            # 枚举值（前后端共用）
│   ├── constants.ts                        # 常量
│   ├── theme.ts                            # 主题Token
│   └── utils.ts                            # 工具函数
│
├── app.ts                                  # 小程序入口
├── app.json                                # 小程序配置
├── app.wxss                                # 全局样式
│
├── pages/                                  # 页面目录
│   ├── index/                              # 首页看板 (Tab 1 - 首页)
│   │   ├── index.ts
│   │   ├── index.wxml
│   │   ├── index.wxss
│   │   └── index.json
│   │
│   ├── record/                             # 记录模块
│   │   ├── daily/                          # 每日记录
│   │   │   ├── index.ts
│   │   │   ├── index.wxml
│   │   │   └── index.wxss
│   │   └── history/                        # 记录历史 (Tab 2 - 记录)
│   │       ├── index.ts
│   │       ├── index.wxml
│   │       └── index.wxss
│   │
│   ├── ai/                                 # AI助手
│   │   └── chat/
│   │       ├── index.ts
│   │       ├── index.wxml
│   │       └── index.wxss
│   │
│   ├── kb/                                 # 科普知识 (Tab 3 - 知识)
│   │   ├── list/
│   │   │   ├── index.ts
│   │   │   ├── index.wxml
│   │   │   └── index.wxss
│   │   └── detail/
│   │       ├── index.ts
│   │       ├── index.wxml
│   │       └── index.wxss
│   │
│   ├── mine/                               # 我的 (Tab 4 - 我的)
│   │   ├── index/
│   │   │   ├── index.ts
│   │   │   ├── index.wxml
│   │   │   └── index.wxss
│   │   ├── profile/
│   │   │   ├── index.ts
│   │   │   ├── index.wxml
│   │   │   └── index.wxss
│   │   ├── care-binding/
│   │   │   ├── index.ts
│   │   │   ├── index.wxml
│   │   │   └── index.wxss
│   │   └── consent/
│   │       ├── index.ts
│   │       ├── index.wxml
│   │       └── index.wxss
│   │
│   └── nurse/                              # 医护端
│       ├── patient-list/
│       │   ├── index.ts
│       │   ├── index.wxml
│       │   └── index.wxss
│       └── patient-detail/
│           ├── index.ts
│           ├── index.wxml
│           └── index.wxss
│
├── components/                             # 公共组件
│   ├── ai-sheet/                           # AI半屏对话Sheet
│   ├── color-picker/                       # 引流颜色选择器
│   ├── record-card/                        # 记录摘要卡片
│   ├── trend-chart/                        # 引流量趋势图
│   ├── assessment-badge/                   # 拔管条件标记
│   ├── article-card/                       # 文章卡片
│   └── site-condition/                     # 管口状况多选
│
├── packages/                               # 包
│   └── api-client/                         # API 客户端（契约驱动生成）
│       ├── index.ts
│       ├── client.ts
│       ├── types.ts
│       └── endpoints/
│           ├── patient.ts
│           ├── nurse.ts
│           ├── kb.ts
│           ├── ai.ts
│           └── common.ts
│
├── cloudfunctions/                         # 云函数
│   ├── db-migrate/                         # 数据库迁移
│   │   ├── index.ts
│   │   └── migrations/
│   │       ├── 001_create_schema_tube_care.sql
│   │       ├── ...
│   │       └── 014_enable_rls.sql
│   ├── patient-api/                        # 患者端API
│   │   ├── index.ts
│   │   └── services/
│   │       ├── profile.ts
│   │       ├── records.ts
│   │       ├── dashboard.ts
│   │       └── photos.ts
│   ├── nurse-api/                          # 医护端API
│   │   ├── index.ts
│   │   └── services/
│   │       ├── patients.ts
│   │       └── contacts.ts
│   ├── kb-api/                             # 科普API
│   │   ├── index.ts
│   │   └── services/
│   │       └── articles.ts
│   ├── ai-api/                             # AI对话API
│   │   └── index.ts
│   ├── common-api/                         # 通用API
│   │   ├── index.ts
│   │   └── services/
│   │       ├── auth.ts
│   │       ├── consent.ts
│   │       └── care-binding.ts
│   └── snapshot-worker/                    # 快照重算Worker
│       └── index.ts
│
└── images/                                 # 静态图片
    └── icons/
```

---

## 2. 页面详情

### 2.1 Tab 栏配置

```json
{
  "tabBar": {
    "color": "#999999",
    "selectedColor": "#0052D9",
    "backgroundColor": "#FFFFFF",
    "borderStyle": "black",
    "list": [
      {
        "pagePath": "pages/index/index",
        "text": "首页",
        "iconPath": "images/icons/home.png",
        "selectedIconPath": "images/icons/home-active.png"
      },
      {
        "pagePath": "pages/record/history",
        "text": "记录",
        "iconPath": "images/icons/record.png",
        "selectedIconPath": "images/icons/record-active.png"
      },
      {
        "pagePath": "pages/kb/list",
        "text": "知识",
        "iconPath": "images/icons/kb.png",
        "selectedIconPath": "images/icons/kb-active.png"
      },
      {
        "pagePath": "pages/mine/index",
        "text": "我的",
        "iconPath": "images/icons/mine.png",
        "selectedIconPath": "images/icons/mine-active.png"
      }
    ]
  }
}
```

### 2.2 主题 Token（沿用营养小程序 Stitch UI v3 体系）

| Token | 色值 | 用途 |
|-------|------|------|
| `--brand-base` | `#0052D9` | 主按钮、Tab选中、链接 |
| `--brand-light` | `#E8F0FE` | 浅色背景 |
| `--brand-soft` | `#F5F8FF` | 更浅背景 |
| `--success` | `#4CAF50` | 绿色标记（条件接近） |
| `--warning` | `#FFC107` | 黄色标记（需观察） |
| `--danger` | `#F44336` | 红色标记（不建议） |
| `--neutral` | `#9E9E9E` | 灰色标记（数据不足） |
| `--bg-page` | `#F5F5F5` | 页面背景 |
| `--bg-card` | `#FFFFFF` | 卡片背景 |
| `--text-primary` | `#1A1A1A` | 主文字 |
| `--text-secondary` | `#666666` | 次要文字 |
| `--text-hint` | `#999999` | 提示文字 |
| `--border` | `#E5E5E5` | 分割线 |
| `--radius-card` | `16rpx` | 卡片圆角 |
| `--radius-button` | `8rpx` | 按钮圆角 |

### 2.3 字体系统

| Token | 大小 | 用途 |
|-------|------|------|
| `--text-xl` | `36rpx` | 大数字（引流量） |
| `--text-lg` | `32rpx` | 页面标题 |
| `--text-md` | `28rpx` | 正文、卡片内容 |
| `--text-sm` | `24rpx` | 辅助信息、标签 |
| `--text-xs` | `20rpx` | 极小文字 |

### 2.4 间距系统

| Token | 值 | 用途 |
|-------|-----|------|
| `--space-xs` | `8rpx` | 极紧凑 |
| `--space-sm` | `16rpx` | 紧凑 |
| `--space-md` | `24rpx` | 常规 |
| `--space-lg` | `32rpx` | 宽松 |
| `--space-xl` | `48rpx` | 极宽松 |
| `--space-page` | `32rpx` | 页面水平内边距 |

---

## 3. 组件设计要点

### 3.1 AI 半屏对话 Sheet

```
┌─────────────────────────────┐
│ ← 带管护理小助手    [知识库] │  ← 固定Header
├─────────────────────────────┤
│                             │
│ [问题建议1]                  │
│ [问题建议2]                  │
│ [问题建议3]                  │
│                             │
│ ┌─────────────────────────┐│
│ │ 💬 管口发红怎么处理？    ││  ← 用户消息(右对齐)
│ └─────────────────────────┘│
│                             │
│ 管口轻度发红通常不需要      │  ← AI回答
│ 特别处理……                  │
│ ┌─────────────────────────┐│
│ │ 📚 知识库来源            ││  ← 来源块
│ │ 引流管护理知识库          ││
│ │ "管口轻度发红是正常..."  ││
│ └─────────────────────────┘│
│                             │
│ 以上仅供参考，请咨询医生     │  ← 边界声明
│                             │
├─────────────────────────────┤
│ [有帮助]  [没有解决]         │  ← 反馈
├─────────────────────────────┤
│ [输入你的问题...]      [发送]│  ← 输入栏
└─────────────────────────────┘
```

### 3.2 引流颜色选择器

水平滚动的色块选择，每种颜色带名称标签：
- ○ 清亮 / ⊚ 淡黄 / 🟠 淡红 / 🔴 暗红 / 🟡 浑浊黄 / 🟢 浑浊绿

选中的色块放大 + `brand` 边框高亮。

### 3.3 引流量趋势折线图

- Canvas 2D 绘制
- X 轴：日期，Y 轴：引流量(ml)
- 拔管阈值参考线（30ml，虚线）
- 数据点带颜色（绿色 = 达标，黄色 = 接近，红色 = 超标）

### 3.4 拔管条件标记

```
┌──────────────────┐
│ 🟢 条件接近       │   绿色标记
├──────────────────┤
│ ✅ 引流量达标 3天 │
│ ✅ 颜色清亮      │
│ ⬜ 淀粉酶未检测   │
│ ✅ 体温正常      │
│ ✅ 管口正常      │
│ ✅ 无腹痛        │
└──────────────────┘

┌──────────────────┐
│ 🟡 需观察         │   黄色标记
└──────────────────┘

┌──────────────────┐
│ 🔴 不建议         │   红色标记
└──────────────────┘
```

---

## 4. 数据流

### 4.1 首页数据加载

```
App.onLaunch / onShow
  → apiClient.getDashboard()
    → GET /api/v1/patient/dashboard
      → 云函数读取 dashboard_snapshots
        → 无快照? 立即计算
        → 有快照? 直接返回
  → 渲染看板

用户保存每日记录
  → POST /api/v1/patient/records
    → 返回 { dashboard_update_queued: true }
    → 入队快照重算任务 (60s防抖)
    → 重算完成 → 下次 onShow 获取新快照
```

### 4.2 AI 对话流程

```
用户点击情景入口
  → 打开 AI Sheet
  → GET /api/v1/ai/questions/suggestions?page=dashboard
    → 获取上下文建议问题

用户提问
  → POST /api/v1/ai/chat (SSE)
    → 云函数代理 → FastGPT
      → FastGPT RAG 检索知识库
      → 生成回答 + 来源
    → SSE 流式返回
  → 客户端逐字渲染
  → 回答完成 → 展示反馈按钮
```

---

## 5. 关键规范

### 5.1 患者端编码规范

- 枚举值一律使用英文 `snake_case` 字符存储，前端展示时通过映射表转换
- 医疗边界外一律加"建议联系医生确认"
- 禁止在任何文案中承诺疗效、确诊、替代拔管决策
- 鼓励语只出现在固定位置（首页顶部卡片），不混合在数据中
- 所有异常信号提示文案必须使用"建议尽早咨询医生"而非"必须立即就医"

### 5.2 性能规范

- 首页快照加载 < 2s
- 记录保存 < 1s
- AI 回答首字 < 3s
- 页面懒加载、按需加载
- 图片使用云存储压缩 + CDN
- Canvas 趋势图按需渲染（仅滚动到可视区域）

### 5.3 安全规范

- 患者数据必须通过 `patient_id` + RLS 双向校验
- 医护端患者查看仅限 `nurse_patient_relations` 关联
- 管口照片云存储文件需开启私有读写 + 临时链接
- 所有 API 入口校验认证
- 禁止云函数暴露管理密钥给小程序端
