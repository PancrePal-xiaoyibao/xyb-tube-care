# 医护端 Web 开发提示词范本（Shadcn + 设计系统 + CloudBase）

> 版本: v1.0 | 日期: 2026-07-30
> 用途: 本文件是「可复用的 AI 编码提示词 + 规范手册」。开发医护端（Web 管理后台）时，把下方 **[可复制提示词]** 区块直接喂给 AI 编码工具，AI 会遵循本项目所有约定。
> 适用端: **医护端 Web**（患者端小程序用 TDesign MiniProgram，不在此文件范围）

---

## 〇、如何使用本文件（给无经验的你）

1. 打开本文件，复制 **第六节 [可复制提示词]** 里的全部内容
2. 粘贴到你的 AI 编码工具（CodeBuddy / Cursor / Claude 等）的对话里
3. 在提示词后面追加你的具体需求，例如：「请实现 Inbox 列表页」
4. AI 会自动套用本项目的设计 Token、组件约定、反面禁令

本文件后续三类人都会看：
- **你**（产品/owner）：核对设计调性有没有偏
- **AI 工具**：严格执行规范
- **未来接手的开发者**：照此开发，保证一致性

---

## 一、技术栈决策（已定）

| 层 | 技术 | 说明 |
|----|------|------|
| 框架 | React 18 + TypeScript | 严格模式 `strict: true` |
| 构建 | Vite | 或 Next.js（如需 SSR） |
| 样式 | Tailwind CSS | v3 |
| 组件 | **Shadcn/ui** | 基于 Radix UI，无样式主张，由本项目 Token 接管 |
| 图表 | Recharts | 仅用 line / bar / area，禁用 pie / 3D |
| 后端 | CloudBase（PG + 云函数 `nurse-api`） | 经 `packages/api-client` 调用 |
| 设计系统 | Stitch UI v3 | 色彩/字体/间距 Token 体系 |

**为什么不用 MUI**：MUI 是 Material Design 风格，动效偏活泼、默认蓝色调，与本项目「安静、温润、低动效、品牌绿」冲突，改造成本高。Shadcn 无样式主张，可 100% 对齐设计 Token。

---

## 二、设计 Token → Tailwind 映射（必须同步）

在 `tailwind.config.ts` 中注册以下 Token，全站只许用这些变量，禁止硬编码颜色：

```ts
// tailwind.config.ts
export default {
  theme: {
    extend: {
      colors: {
        // 品牌绿系
        'mint-primary': '#67CFA7',
        'mint-deep': '#2FA97A',
        'mint-soft': '#E9F7F1',
        // 警示橙系
        'coral': '#FF8A1F',
        'coral-soft': 'rgba(255,138,31,0.10)',
        // 中性墨色
        'ink-primary': '#1F2937',
        'ink-secondary': '#6B7280',
        // 结构
        'border-base': '#E5E7EB',
        'canvas': '#F9FAFB',
        'surface': '#FFFFFF',
        // R/Y/G 信号色（详见第四节）
        'status-green': '#67CFA7',
        'status-yellow': '#FACC15',
        'status-red': '#EF4444',
        // 文字强调（仅非常规情况）
        'caution': '#D9730E',
        'danger': '#C2571B',
      },
      fontFamily: {
        sans: ['"PingFang SC"', '"Microsoft YaHei"', 'system-ui', 'sans-serif'],
        num: ['"DIN"', '"Helvetica Neue"', 'system-ui', 'sans-serif'],
      },
      borderRadius: {
        card: '16px',
        chip: '9999px',
        panel: '12px',
      },
      boxShadow: {
        card: '0 2px 8px rgba(31,41,55,0.06)',
        fab: '0 4px 12px rgba(47,173,113,0.4)',
      },
      spacing: {
        // 8pt 网格
        '1': '4px', '2': '8px', '3': '12px', '4': '16px',
        '5': '20px', '6': '24px', '8': '32px', '10': '40px',
      },
    },
  },
}
```

**Shadcn 主题接管**：在 `components/ui/` 的 `button.tsx` / `card.tsx` 等里，把 Shadcn 默认 `bg-primary` 改为 `bg-mint-deep`，`text-primary-foreground` 改为 `text-white`。

---

## 三、Shadcn 组件使用约定

| 设计需求 | Shadcn 组件 | 约定 |
|---------|------------|------|
| 页面容器 | `Card` / `Sheet` | 卡片圆角 `rounded-card`，阴影 `shadow-card` |
| 列表 / 表格 | `Table` | 行高宽松，hover 用 `mint-soft` |
| 状态徽章 | `Badge` 变体 | R=red-soft / Y=yellow-soft / G=mint-soft |
| 操作按钮 | `Button` | 主操作 `bg-mint-deep`；危险操作 `bg-danger` |
| 弹窗 / 抽屉 | `Dialog` / `Sheet` | 患者详情用 `Sheet` 右侧滑出 |
| 下拉筛选 | `Select` / `DropdownMenu` | 时间范围、状态筛选 |
| 标签页 | `Tabs` | 详情页内「概览 / 记录 / 评估」切换 |
| 提示条 | `Alert` | 黄色警示用 `coral-soft` 背景 |
| 加载 | `Skeleton` | 列表/图表加载占位 |
| 空状态 | `Card` + 插画 | 无患者时引导文案 |

**全局规则**：
- 所有字号走 Tailwind 的 `text-sm / text-base / text-lg`，禁止自定义 `font-size`
- 间距只走 8pt 网格（`p-4` = 16px、`gap-3` = 12px）
- 数字（引流量、天数）使用 `font-num` 等宽字体，右对齐

---

## 四、R / Y / G 信号系统（医护端核心）

所有患者健康状态用三色圆点 + 文字表达，禁止用「危险/感染」等惊吓词：

| 信号 | 颜色 | 含义 | 文案示例 |
|------|------|------|---------|
| 🟢 Green | `status-green` | 数据平稳 | "数据平稳，继续按当前方式护理" |
| 🟡 Yellow | `status-yellow` | 有波动需留意 | "有几个指标波动，建议多关注两天" |
| 🔴 Red | `status-red` | 异常需联系医生 | "有几个情况值得留意，建议尽早咨询医生" |

**实现约定**：
- 信号色只用于「状态指示」，不用于整页背景
- Red 信号出现时，旁边必须提供「联系医生」入口，但不要自动拨号或下诊断
- 文案语气遵循 AGENTS.md「不惊吓、不承诺、不责备」原则

---

## 五、页面组件规格（来自设计文档 Section 13）

### 5.1 布局骨架

```
┌─────────────┬──────────────────────────────────────┐
│             │  TopBar: 标题 + 时间范围筛选 + 用户    │
│  Sidebar    ├──────────────────────────────────────┤
│  (左侧导航)  │                                      │
│             │  Content Panel（路由出口）            │
│  - 收件箱    │                                      │
│  - 患者列表  │                                      │
│  - 数据分析  │                                      │
│  - 运营      │                                      │
└─────────────┴──────────────────────────────────────┘
```

- Sidebar 宽度 `240px`，背景 `surface`，选中项 `mint-soft` 背景 + `mint-deep` 文字
- Content Panel 背景 `canvas`，内边距 `p-6`

### 5.2 收件箱（Inbox）

| 元素 | 规格 |
|------|------|
| 列表项 | `Card` 横向：左信号点 + 患者姓名（脱敏"姓+*"）+ 摘要 + 时间 |
| 摘要文案 | 大白话，如"引流量比昨天多了 80ml" |
| 空状态 | "暂时没有需要留意的患者" |
| 点击 | 打开右侧 `Sheet` 患者详情 |

### 5.3 患者详情（Patient Detail）

| 区块 | 组件 |
|------|------|
| 头部 | 姓名（脱敏）+ 信号徽章 + 「查看全部记录」按钮 |
| Tabs | 概览 / 记录 / 评估 |
| 概览 | 关键指标卡片网格（引流量 7 日趋势 Recharts line） |
| 记录 | `Table` 时间倒序，行可展开看单日明细 |
| 评估 | 拔管评估结论卡（**仅显示"建议咨询医生"，禁止自动生成拔管指令**） |

### 5.4 数据分析（Analytics）

- 仅用 `Recharts` 的 `LineChart` / `AreaChart`
- 禁止 `PieChart` / `RadarChart` / 3D 效果
- 图表配色：主色 `mint-deep`，对比色 `coral`

### 5.5 运营（Operations）

- 批量操作走 `DropdownMenu` + 二次确认 `AlertDialog`
- 敏感操作（导出、删除）记审计日志

---

## 六、[可复制提示词]（直接喂给 AI）

> 以下内容复制粘贴到 AI 编码工具即可，后面追加你的需求。

```
你是「小胰宝·带管护理君」医护端 Web 的开发助手。请严格遵循以下规范开发 React + TypeScript + Tailwind + Shadcn/ui 的医护管理后台，后端通过 CloudBase 云函数 nurse-api 提供，前端经 packages/api-client 调用。

【设计系统 Stitch UI v3】
- 品牌绿：mint-primary #67CFA7 / mint-deep #2FA97A / mint-soft #E9F7F1
- 警示橙：coral #FF8A1F / coral-soft rgba(255,138,31,0.10)
- 墨色：ink-primary #1F2937 / ink-secondary #6B7280
- 结构：border-base #E5E7EB / canvas #F9FAFB / surface #FFFFFF
- 圆角：card 16px / chip 9999px / panel 12px；阴影：card 0 2px 8px rgba(31,41,55,0.06)
- 间距：8pt 网格（4/8/12/16/20/24/32/40px）；字号只走 text-sm/base/lg
- 数字用等宽字体 font-num 右对齐

【Shadcn 约定】
- 只用以下组件：Card Sheet Table Badge Button Dialog Select DropdownMenu Tabs Alert Skeleton AlertDialog
- 主按钮 bg-mint-deep text-white；危险按钮 bg-danger
- 状态徽章：G=mint-soft / Y=yellow-soft / R=red-soft
- 禁止引入任何未列出的 UI 库（不得用 MUI、antd）

【R/Y/G 信号系统】
- 🟢平稳 🟡波动需留意 🔴异常需咨询医生
- 禁止用"危险/感染/恶化"等惊吓词；Red 必须配"联系医生"入口，但不得自动拨号或下诊断

【医学与安全边界】
- 拔管评估结论只显示"建议咨询医生"，绝不自动生成拔管指令或处方
- 患者姓名脱敏为"姓+*"
- 敏感操作（导出/删除）必须二次确认并记录审计日志
- API 调用全部走 packages/api-client，禁止前端直连数据库

【可视化】
- 图表只用 Recharts 的 Line/Bar/Area，禁止 Pie/Radar/3D
- 主色 mint-deep，对比色 coral

【反面禁令】
- 禁止硬编码颜色值（必须用 Tailwind Token）
- 禁止大段文字（卡片摘要不超过 2 行）
- 禁止花哨动效（动效强度 2/10，仅 hover/transition）
- 禁止 AI 自主生成医疗建议文案，文案遵循"不惊吓/不承诺/不责备"

现在请根据以上规范，[在此追加你的具体需求，例如：实现收件箱 Inbox 列表页]。
```

---

## 七、优化要点（未来复用必看）

| 维度 | 建议 |
|------|------|
| **包体积** | Shadcn 按需复制组件到 `components/ui`，不装整个库；Tree-shaking 生效 |
| **性能** | 列表虚拟滚动（`@tanstack/react-virtual`）应对千级患者；图表 `Skeleton` 占位 |
| **无障碍** | 所有交互元素有 `aria-label`；信号色不单独表意（配文字） |
| **一致性** | 所有页面共用 `AppShell`（Sidebar + TopBar），新页面只写 Content |
| **Token 单一来源** | 颜色只定义在 `tailwind.config.ts`，改品牌色只改一处 |
| **后端协同** | `nurse-api` 返回结构遵循 `openapi/openapi.yaml` 契约；前端 `api-client` 做类型校验 |

---

## 八、与本仓库其他规范的联动

| 文件 | 关系 |
|------|------|
| `design/stitch-ui-prompts-v1.md` | 设计系统母本，本文件是其 Web 端落地版 |
| `common/theme.ts` | 小程序端 Token 源；Web 端 Token 以本文件 `tailwind.config.ts` 为准（需对齐颜色值） |
| `docs/superpowers/specs/...-design-v1.0.md` Section 13 | 医护端页面定义来源 |
| `AGENTS.md` | 医学边界、脱敏、枚举英文存储等全局规则 |
| `openapi/openapi.yaml` | 后端契约，api-client 依此生成类型 |

> ⚠️ **待办**：`common/theme.ts` 当前 `Brand.base = #0052D9`（蓝），与本文件 `mint-deep = #2FA97A`（绿）不一致。正式开发前需统一为绿色系，否则小程序与 Web 视觉分裂。
