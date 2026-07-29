# 小胰宝·带管护理君 — Design System & Stitch Prompts v1.0

> **基于**: Pancrepal 小胰宝 UI 设计规范 V2.0 + 医院"肝胆胰脾外科带管出院患者管道引流日志"真实表格
> **用途**: 作为 Stitch（Google Labs AI 设计工具）的输入 prompt，生成小程序与 Web 管理端 UI 原型
> **平台**: 微信小程序（患者端）+ Web 管理后台（医护端）
> **组件库**: TDesign MiniProgram，按本规范 Token 映射
> **品牌 Logo**: `https://picgo-1302991947.cos.ap-guangzhou.myqcloud.com/images/Pop%20Mart%20Character%20Front%20View%20(2).png`

---

## 1. Visual Theme & Atmosphere

**气质**: 安静、可信、温润的术后康复陪伴界面——如同自然光下的病房窗台，信息清晰但不紧张，触感友好但不幼稚。

| 维度 | 值 | 说明 |
| --- | --- | --- |
| **视觉密度** | 4/10 | 患者端宽松留白，术后患者需要低认知负荷 |
| **不对称度** | 3/10 | 医疗工具保持可预测布局，仅在空状态/里程碑轻度不对称 |
| **动效强度** | 2/10 | 极克制——180ms 弹性过渡、骨架加载、静态界面为主 |

**不做什么**: 仪表盘密集布局、三排等宽卡片、全屏 Hero、视差滚动、自动轮播、霓虹发光、玻璃拟态、红色警告的惊吓 UI。

---

## 1.5. Less is More — 极简主义设计原则

> 好的工具不是数据的仓库，而是陪伴的伙伴。每一屏只回答一个问题、推动一个动作。**能用图形就不用文字，能用按钮就不用说明。**

### 四大聚焦元素（按优先级）

| 元素 | 作用 | 规则 |
| --- | --- | --- |
| **留白** | 让内容呼吸，引导视线落点 | 模块间距 ≥ 24px，卡片内不塞超过 3 条信息 |
| **对比** | 区分主次，建立信息层级 | 一屏只有一个视觉重心（主按钮/核心数字/关键状态） |
| **线条** | 分区间隔，不动声色的结构 | 仅用 `border` 色细线，禁止粗分割条、装饰线、渐变线 |
| **光影** | 浮层感知，不抢内容 | 仅弹窗/Sheet 用单层阴影，普通内容零阴影 |

### Graphic-First, Text-Light（图形优先）

| 场景 | 不要 | 要 |
| --- | --- | --- |
| 状态指示 | 文字 "正常"/"异常" | 绿点/珊瑚点 + 图标 |
| 引流量趋势 | "减少 20ml" 文字 | 微型趋势箭头 + 数值 |
| 管口状况 | "红肿"文字 | 图标 + 简短标签 |
| 操作入口 | "点击这里记录" | 图标按钮，最多 2 个汉字标签 |
| 空状态 | 大段说明文字 | 一个轻量插图 + 一个 CTA 按钮 |

### 文字减量规则

- 卡片标题 ≤ 8 个汉字，摘要 ≤ 15 个汉字
- 按钮文字 ≤ 4 个汉字（"今日记录"、"查看详情"、"知道了"）
- 弹窗正文 ≤ 30 个汉字
- 一个屏幕上，纯文字行不超过 3 行

### 布局克制

- 一屏最多 2 个主要卡片
- 卡片内信息 ≤ 3 行
- 按钮组 ≤ 3 个
- 底部固定栏仅允许 1 个主按钮 + 最多 1 个次要链接

---

## 2. Color Palette（严格对齐 Pancrepal UI V2.0 母规范）

> **来源**: Pancrepal 小胰宝 UI 设计规范 V2.0 — 颜色体系  
> **原则**: 3 色主色 + 中性灰，不超过 3 种色相，克制。

### 品牌色（核心绿系）

| Token | 色值 | 角色 |
| --- | --- | --- |
| `mint-primary` | `#67CFA7` | **主品牌色** — 主按钮、进度条、品牌区块（= Pancrepal 主品牌色） |
| `mint-deep` | `#2FA97A` | **深绿** — 页面标题、选中态、链接（= Pancrepal 深绿色） |
| `mint-soft` | `#E9F7F1` | **浅绿** — 卡片底色、弱提示、鼓励语卡片（= Pancrepal 浅绿色） |

### 辅助情感色（爱心橙）

| Token | 色值 | 角色 |
| --- | --- | --- |
| `coral` | `#FF8A1F` | **爱心橙** — 爱心图标、勋章、提醒/警示（= Pancrepal 辅助情感色） |
| `coral-soft` | `rgba(255,138,31,0.10)` ≈ `#FFF3E6` | 提醒卡片背景 |

### 中性色

| Token | 色值 | 角色 |
| --- | --- | --- |
| `ink-primary` | `#1F2937` | **主文本** — 正文、标题（= Pancrepal 中性色-主文本） |
| `ink-secondary` | `#6B7280` | **次文本** — 辅助文字、时间戳、来源说明（= Pancrepal 中性色-次文本） |
| `border` | `#E5E7EB` | **分割线** — 分割线、输入边框（= Pancrepal 中性色-分割线） |
| `canvas` | `#F9FAFB` | **页面背景** — 页面基底（= Pancrepal 中性色-页面背景） |
| `surface` | `#FFFFFF` | 卡片、表单白色面板 |

### 状态色（同色相变体，不引入新色相）

| Token | 色值 | 来源 | 角色 |
| --- | --- | --- | --- |
| `caution` | `#D9730E` | coral 暗化 | 需留意信号（引流量骤变、管口异常） |
| `danger` | `#C2571B` | coral 再暗化 | 删除/破坏性操作（极少用，<0.5%） |

### 使用比例

- **72%** 极淡绿与灰白背景（`canvas` + `mint-soft`）
- **20%** 白色表面、深灰文字、结构线（`surface` / `ink-primary` / `border`）
- **7%** 薄荷绿交互（`mint-primary` + `mint-deep`）
- **≤1%** 暖橙强调（`coral` 及衍生状态色）

**禁止**: 纯黑 `#000000`、霓虹/紫色/蓝色渐变、组件库默认灰色

---

## 3. Typography（严格对齐 Pancrepal UI V2.0 字体规范）

> **来源**: Pancrepal 小胰宝 UI 设计规范 V2.0 — 字体规范  
> **原则**: 中文统一 PingFang SC，英文/数字 SF Pro。按使用场景分 4 类，提醒用 Heiti SC 加重。

### 字体栈

| 场景 | 字体栈 | 字重 |
| --- | --- | --- |
| **中文正文/标题** | `"PingFang SC", -apple-system, sans-serif` | 按场景 |
| **英文/数字** | `"SF Pro", "SF Pro Display", -apple-system, sans-serif` | 按场景 |
| **提醒/警示** | `"Heiti SC", "STHeiti", "PingFang SC", -apple-system, sans-serif` | 700 |
| **等宽/数据** | `"SF Mono", "SFMono-Regular", Menlo, Monaco, Consolas, monospace` | 400 |

**可用字重**: `400 / 500 / 600 / 700`。  
**标题与提醒可用 700**；正文与辅助禁止 700。  
**数字**: `font-variant-numeric: tabular-nums`。

### 字号层级

| 角色 | px | 行高 | 字重 | 用于 |
| --- | --- | --- | --- | --- |
| 页面标题 | 24 | 32px | 600 | 每屏一个主标题 |
| 模块标题/数值 | 18-20 | 26px | 600 | 卡片标题、大数字（引流量） |
| 正文说明 | 16 | 24px | 400 | 主体内容、表单标签 |
| 控件/按钮 | 15 | 20px | 500 | 按钮文字、标签页 |
| 辅助文本 | 13 | 18px | 400 | 时间戳、来源、角标 |
| 提醒文本 | 14 | 20px | 700 (Heiti SC) | 警示条、重要提示 |
| 脚注 | 11 | 16px | 400 | 极小编号、水印 |

---

## 4. Spacing & Layout

### 间距（4px 基数）

| Token | px | 用于 |
| --- | --- | --- |
| `space-1` | 4 | 图标内微间距 |
| `space-2` | 8 | 同组紧密信息 |
| `space-3` | 12 | 控件内部 |
| `space-4` | 16 | 页面边距、卡片内边距 |
| `space-6` | 24 | 模块之间 |
| `space-8` | 32 | 章节之间 |

### 圆角

| Token | 用于 |
| --- | --- |
| `radius-8` | 小图标底座 |
| `radius-12` | 按钮、输入框 |
| `radius-16` | 卡片 |
| `radius-24` | Sheet 顶部、品牌图 |
| `radius-full` | 头像、标签 |

### 阴影（仅 3 层）

| 层级 | 值 | 用于 |
| --- | --- | --- |
| Sheet/Dialog | `0 12px 32px rgba(23,107,82,0.12)` | 半屏面板、弹窗 |
| 固定底栏 | 1px `border` 顶部 + `0 -4px 16px rgba(23,107,82,0.06)` | 底部操作栏 |
| — | `none` | 所有普通内容 |

### 布局规则

- 画板：390×844 逻辑像素
- 水平边距：16px
- 文字默认左对齐
- 单视口最多两个主要卡片容器
- 禁止三列等宽功能卡、九宫格入口、卡片嵌套卡片
- 最低触控 44px（88rpx）

---

## 5. Component Stylings

### Primary Button
- 背景 `mint-primary` `#67CFA7`，白色文字
- 按下: `#50B892`，禁用: `#B5E5D9`
- 48px 高，12px 圆角
- 无渐变、无外发光

### Secondary Button
- 白色底 + `mint-deep` 文字 + 1px `mint-deep` 边框

### Card
- 背景 `surface` 或 `mint-soft`
- 边框 `border`，16px 圆角，16px 内边距
- 标题≤两行，一张卡≤两个标签

### Tag / Chip
- `mint-soft` 背景 + `mint` 文字
- 引流管编号: ①②③ 圆标

### Form
- 标签固定在上方
- 每管一个独立表单区
- 网络失败保留所有已填内容

### State Coverage（每页必须）
- **加载**: 骨架屏匹配最终布局
- **空**: 说明为何为空 + 一个最有用下一步
- **错误**: 区分网络失败/数据冲突/权限不足

---

## 6. Motion & Interaction

- 弹窗/Sheet 入场: `180ms cubic-bezier(0.32, 0.72, 0, 1)`
- 屏幕切换: `200ms ease-out`
- 骨架→内容: `300ms` 交叉淡入淡出
- **禁止**: 线性缓动、弹跳、循环动画

---

## 7. Anti-Patterns（硬性禁止清单）

### 视觉
- ❌ 霓虹颜色、紫色渐变、发光按钮
- ❌ 纯黑 `#000000`
- ❌ Emoji 作为 UI 图标
- ❌ 液态玻璃、毛玻璃、3D 倾斜
- ❌ 红色感叹号、报警感 UI

### 布局
- ❌ 三列等宽功能卡片
- ❌ 卡片内嵌套卡片
- ❌ 九宫格入口
- ❌ `100vh`

### 文案
- ❌ 医学术语（患者端用大白话）
- ❌ 疗效承诺或责备语气
- ❌ 红色感叹号
- ❌ 空状态大段说明文字

---

## 8. IP Mascot Usage

- AI 助手入口: 小胰宝头像，呼吸光环动画，尺寸克制
- 空状态: 最多一个站立 IP + 一个实际下一步
- 不在每张卡片重复出现
- 医疗边界页以正式图标为主

---

## 9. AI Assistant（M2 预留）

- **入口**: 全屏悬浮 FAB 按钮，右下角，带呼吸光环
- **形态**: 全屏 Overlay，Header 头像 + "小胰宝 AI 助手" + 在线状态
- **免责**: 固定顶部 coral-soft 条（Heiti SC bold）"我不是医生，不能提供诊断或拔管建议"
- **回答结构**: 一句话结论 → 两三步建议 → `mint-soft` 来源块
- **禁止**: 拔管决策、医疗诊断、开放域闲聊

---

## 10. Patient Language Constraint（患者端强制）

| 专业术语 | 患者端必须用 |
| --- | --- |
| 引流液 | "引流管流出的液体" |
| 浆液性 | "清亮的" |
| 管口感染征象 | "管子出口发红、肿胀、疼痛、有脓" |
| 引流量骤变 | "引流量突然变化" |
| 拔管评估 | "看看数据是否适合咨询医生拔管" |
| 淀粉酶 | "引流液淀粉酶（需要医院化验）" |
| 腹腔引流管 | "肚子上的引流管" |

**人文红线**:
- ✅ "数据看起来很不错，可以咨询医生是否可以拔管了"
- ✅ "差一些没关系，坚持记录本身就是很好的习惯"
- ✅ "有几个情况值得留意，建议尽早咨询医生"
- ❌ "很快就能拔管了！"
- ❌ "你连续 3 天没记录了！"
- ❌ "可能感染了！"

---

## 11. Shared Design Foundation（前后端共用）

> **说明**: 以下设计基础同时适用于前端小程序（患者端）和后端 Web（医护管理端）。
> 在生成两个端的 Prompt 时，直接引用本节作为前置上下文。

```
SHARED DESIGN FOUNDATION for "小胰宝·带管护理君" —
applies to BOTH Patient Mini-Program (frontend) AND Nurse Web Admin (backend).
Aligned with Pancrepal UI Design System V2.0.

=== BRAND LOGO (USE EXACTLY THIS) ===
Logo URL: https://picgo-1302991947.cos.ap-guangzhou.myqcloud.com/images/Pop%20Mart%20Character%20Front%20View%20(2).png
Character: mint-green 3D mascot with white face and coral-orange heart (from Pancrepal brand).
DO NOT redesign, abstract, or replace the logo. Use the exact provided image.
Sizes: 40px (mini-program tab bar), 56px (FAB), 48px (web sidebar).

=== COLOR SYSTEM (Pancrepal V2.0 — 3 hues + neutrals) ===
BRAND GREEN:
mint-primary  #67CFA7 — primary buttons, progress bars, brand blocks
mint-deep     #2FA97A — page titles, selected states, links
mint-soft     #E9F7F1 — card backgrounds, tips, encouragement cards

ACCENT CORAL:
coral         #FF8A1F — heart icons, badges, warning/reminders, ≤5% usage
coral-soft    rgba(255,138,31,0.10) — reminder card backgrounds

NEUTRALS:
ink-primary   #1F2937 — primary text, headings
ink-secondary #6B7280 — secondary text, timestamps, sources
border        #E5E7EB — dividers, input borders
canvas        #F9FAFB — page background
surface       #FFFFFF — cards, forms, sheets

SEMANTIC DERIVATIVES (same hue family):
caution       #D9730E — attention signals (drainage changes, site issues)
danger        #C2571B — destructive actions only (<0.5%)

Ratio: 72% canvas+mint-soft / 20% surface+ink / 7% mint-primary+mint-deep / ≤1% coral.
No pure black. No neon, no purple, no blue, no pink.

=== TYPOGRAPHY (Pancrepal V2.0) ===
Chinese:    PingFang SC
English/Num: SF Pro / SF Pro Display
Reminders:  Heiti SC bold (weight 700)
Mono:       SF Mono (numbers/technical fields only)

Title (页面标题):  PingFang SC, 24px, weight 600
Module (模块标题): PingFang SC, 18-20px, weight 600
Body (正文说明):   PingFang SC, 16px, weight 400
Controls (控件):   PingFang SC, 15px, weight 500
Auxiliary (辅助):  PingFang SC, 13px, weight 400
Reminder (提醒):   Heiti SC, 14px, weight 700
Footnote (脚注):   PingFang SC, 11px, weight 400

Body line-height 1.6, headings 1.3. Tabular numerals.
Reminder text MUST use Heiti SC bold for urgency without alarm.

=== LESS IS MORE — GRAPHIC FIRST, TEXT LIGHT ===
White space as primary design element. Icons + indicators over text.
Card titles ≤8 Chinese chars, buttons ≤4 chars.

=== SPACING ===
4px base, scale 4-8-12-16-24-32px.

=== RADII ===
8px/12px/16px/24px/full.

=== SHADOWS ===
Only on floating layers. Sheet: 0 12px 32px rgba(103,207,167,0.12).
Normal content: no shadow.

=== COMPONENTS ===
- Primary Button: mint-primary fill, white label, 48px, 12px radius. Press:#50B892, Disabled:#B5E5D9
- Secondary Button: white + mint-deep text + 1px mint-deep border
- Cards: surface or mint-soft, border, 16px radius, 16px padding
- Tags: mint-soft bg + mint-deep text
- Inputs: label above, inline error below, preserve values after errors
- Empty state: illustration + one next action. No bare "暂无数据".

=== MOTION ===
180ms cubic-bezier(0.32,0.72,0,1) sheet entry. 200ms ease-out page transition.
Transform + opacity only. No linear, no bounce loop.

=== FLOATING AI BUTTON ===
Bottom-right, 56px circle with the exact brand logo image.
Breathing ring animation: 3 concentric rings, mint-primary color, sequential scale pulse.
Full-screen chat overlay on tap. Disclaimer bar at top.

=== NEVER (both platforms) ===
Emojis as UI icons, 3 equal-width cards, nested cards, centered hero,
neon glow, "Elevate/Seamless/Empower", generic names, round fake numbers,
red exclamation UI.
```

---

## 12. Patient Mini-Program Prompts（前端小程序）

> **平台**: 微信小程序 (WXML/WXSS/TS)  
> **画板**: 390×844 逻辑像素  
> **使用方式**: 以下每个 Prompt 均以前方"共用设计基础"为前置上下文，直接输入 Stitch 即可生成对应页面。

---

### 12.1 Patient Global Prompt（患者端总指令）

```
[TARGET: WeChat Mini Program — Patient Side]
[CONTEXT: Inherits all tokens from SHARED DESIGN FOUNDATION above]

Design a production-ready WeChat Mini Program interface for
"小胰宝·带管护理君", a post-operative drainage tube care companion
for pancreatic cancer patients discharged with tubes.

Canvas: 390×844 logical viewport, single-column operational layout.

NAVIGATION: Three-tab bottom bar (首页 / 历史记录 / 我的).
Central raised "+" button for quick daily record.

ATMOSPHERE: calm, warm, credible, low-pressure.
DENSITY 4/10, VARIANCE 3/10, MOTION 2/10.
Post-surgery companion — not a medical dashboard, not an alarm.

=== PATIENT LANGUAGE CONSTRAINT (HARD) ===
Plain language only — ZERO medical terminology on patient screens:
- 引流液 → "引流管流出的液体"
- 管口感染 → "管子出口发红、肿胀、疼痛、有脓"
- 浆液性 → "清亮的"
- 拔管评估 → "看看数据是否适合咨询医生拔管"
- 淀粉酶 → "引流液淀粉酶（需要医院化验）"

=== ENCOURAGEMENT RULES ===
✅ "数据看起来很不错，可以咨询医生是否可以拔管了"
✅ "差一些没关系，坚持记录本身就是很好的习惯"
✅ "有几个情况值得留意，建议尽早咨询医生"
❌ "很快就能拔管了！"
❌ "你连续3天没记录了！"
❌ "可能感染了！"
Encouragement in fixed top card, NEVER inside data cards.

=== FLOATING AI BUTTON (Mini-Program Specific) ===
Bottom-right FAB, 56px circle with the EXACT brand logo image.
3-layer breathing ring (mint color, sequential pulse).
Tap → full-screen overlay chat:
  - Header: logo + "小胰宝 AI 助手" + 在线·mint-green dot
  - Fixed warning bar (coral-soft bg, Heiti SC bold):
    "我不是医生，不能提供诊断或拔管建议"
  - Answer format: 一句话结论 → 两三步建议 → mint-soft 来源块
  - Input area: text + voice button
No open-domain chat, no diagnosis, no extubation decision.

=== STATE COVERAGE (EVERY PAGE) ===
- Loading: skeleton screen matching final layout
- Empty: why empty + one actionable next step
- Error: distinguish network failure / data conflict / permission denied

=== HARD BANS ===
Emoji icons, red exclamation UI, medical jargon, blame language,
efficacy promises, three-column cards, nested cards.
```

---

### 12.2 首页看板 — `/pages/index/index`

```
[TARGET: WeChat Mini Program — Patient Home]
[INHERIT: Patient Global Prompt + Shared Foundation]

Patient home dashboard. Canvas: 390×844.

TOP ZONE:
- Greeting "你好，[脱敏姓名]" + today's date
- Encouragement card (mint-soft bg, fixed position):
  "坚持记录本身就是很好的习惯"

MULTI-TUBE STATUS CARDS (1-3 tubes, each independent card):
Each card:
- Tube label ①/②/③ (small circle badge, mint bg)
- Tube type name
- 24h drainage volume — BIG NUMBER (32px, weight 600)
- Fluid color: small color dot + label (6 color options)
- Clarity status: 清澈 / 不澄清 (icon + label)

QUICK STATUS SECTION (2-column, 2-row grid):
- "今日记录状态": ✅ 已记录 / ⏳ 待记录
- "管口状况": 🟢 正常 / 🟡 需留意
- "体温": 36.5℃ + trend arrow (↑ same / ↓)
- "最近信号": 无 / 有N个 (caution text if >0)

CONDITIONAL ATTENTION CARD (caution bg, only when signals exist):
"有几个情况值得留意——建议尽早咨询医生"
Signal count + brief reason.

BOTTOM: Full-width "今日记录" primary button (mint, 48px).
```

---

### 12.3 每日记录 — `/pages/record/daily`

```
[TARGET: WeChat Mini Program — Daily Record Form]
[INHERIT: Patient Global Prompt + Shared Foundation]

Daily record form. Supports 1-3 drainage tubes.

PAGE HEADER:
"今日记录" title + calendar picker for date.

PATIENT INFO HEADER (collapsible, default collapsed):
Name, diagnosis, attending doctor, surgery date, discharge date, record date.
Toggle icon to expand/collapse.

PER-TUBE SECTION (repeat 1-3 times, each labeled ①②③):
- Tube type selector: 腹腔引流管 / 胰肠引流管 / 胆肠引流管
- Tube name input (optional text field)
- "24小时引流量" BIG number input (ml), keyboard=numeric
- Fluid color selector: 6 swatches in a row —
  淡黄色(bg:#FFF8E1) 暗红色(bg:#8B2500/white) 深黄色(bg:#DAA520)
  浑浊(bg:#C4A882) 绿色(bg:#7D9D6C/white) 其他
  Selected state: 2px mint border + tick
- Clarity toggle: 清澈 / 不澄清 (segmented control, mint selected)

SHARED METRICS SECTION (once for all tubes):
- "体温" ℃, number input, default 36.X
- "引流液淀粉酶" U/L + "化验日期" (both optional, collapsible)
- "管子出口状况" multi-select chips: 正常 / 红肿 / 渗液 / 疼痛 / 有脓
  (mint-soft bg for normal, coral-soft bg for abnormal)
- "管子出口照片" upload area (dashed border, camera icon, "拍照或选择照片")
- "肚子疼痛" segmented: 无 / 轻微 / 中度 / 严重
- "吃饭情况": 正常 / 比平时少 / 明显减少
- "排便情况": 正常 / 便秘 / 腹泻 / 未排便
- "备注" textarea (placeholder: "还有什么需要记录的...")

FIXED BOTTOM BAR:
"保存记录" primary button, full-width.
Success → toast "保存成功" → navigate back.
Network failure → inline error banner, preserve ALL filled content.
```

---

### 12.4 记录历史 — `/pages/record/history`

```
[TARGET: WeChat Mini Program — Record History]
[INHERIT: Patient Global Prompt + Shared Foundation]

Drainage record history list.

Date-grouped list, newest first. Each group has date header.

RECORD CARD (per day):
- Date badge + tube count "×2管"
- Per-tube summary row:
  [① color dot] 腹腔引流管 · 120ml · 淡黄色 · 清澈
  [② color dot] 胰肠引流管 · 80ml · 清亮 · 清澈
- Bottom row: 体温 36.5℃ · 管口 正常 · 腹痛 无

COLOR DOTS: Actual fluid color swatch, 10px circle.

EMPTY STATE:
Illustration (simple line art of a notebook)
"还没有记录，记下今天的数据吧"
"去记录" CTA button (mint secondary style)

LOADING: 3 skeleton cards matching card height.

Style: clean timeline, minimal info per card, one screen shows ~5 days.
```

---

## 13. Nurse Web Admin Prompts（后端医护 Web）

> **平台**: Web (Desktop 优先，响应式至 Tablet)  
> **画板**: 1440×900 典型视口  
> **使用方式**: 以下每个 Prompt 均以前方"共用设计基础"为前置上下文。  
> **与原 Global Prompt 的区别**: 移除小程序专属约束、患者语言约束、AI 悬浮按钮；新增桌面端布局（左右分栏、表格、图表）、医护专业术语。

---

### 13.1 Nurse Global Prompt（医护端总指令）

```
[TARGET: Web Admin Dashboard — Nurse/Professional Side]
[CONTEXT: Inherits all tokens from SHARED DESIGN FOUNDATION above]

Design a professional web admin interface for
"小胰宝·带管护理君" — nurse follow-up management for post-operative
drainage tube patients.

Canvas: 1440×900 viewport. Desktop-first, responsive to 768px tablet.

ATMOSPHERE: Professional, efficient, calm.
DENSITY 6/10, VARIANCE 2/10, MOTION 2/10.
Clinical follow-up tool — not a flashy dashboard.

LAYOUT: Left sidebar navigation (240px) + right content panel.
Sidebar stays fixed, content scrolls independently.

=== LEFT SIDEBAR ===
- Brand logo (48px exact mascot image from URL) + "小胰宝·带管护理君" + "医护工作台" tag
- Nav items with icons (mint-deep on active):
  数据看板(总览) · 收件箱(Inbox) · 全部患者 · 联系任务 · 数据分析 · 规则配置 · 设置
- Bottom: nurse avatar + name + logout

=== PROFESSIONAL TERMINOLOGY ===
Medical terminology IS allowed and expected:
引流液、浆液性、淀粉酶、管口感染征象、拔管评估.

=== R/Y/G SYSTEM (CRITICAL) ===
R/Y/G = data-quality + follow-up priority ONLY, NEVER diagnosis.
Use ONLY the 3-color family (no pure red/yellow/green):
- 🔴 Red dot: danger #C2571B — immediate follow-up (multiple signals)
- 🟡 Orange dot: caution #D9730E — monitor, follow-up within 48h
- 🟢 Green dot: mint-deep #2FA97A — stable, routine review
Display as small dots + text labels, NEVER as alarm UI or flashing.

=== DATA VISUALIZATION ===
- Line/bar charts for trends (7-day drainage volume, temperature)
- Timeline for fluid color/quality changes
- Color swatch dots for fluid color per day
- Use mint + coral + charcoal color palette for charts
- NO 3D charts, NO pie charts, NO gradient fills

=== COMPONENTS (Web Additional) ===
- Tables: striped rows (mint-soft alt rows), mint header row
- Search: input with magnifier icon, real-time filter
- Filter tabs: pill style, count badges
- Status badges: 待处理(coral-soft bg + coral text) / 处理中(mint-soft bg + charcoal text) / 稳定(mint-soft bg + mint text)
- Data confidence badge: "患者自记" / "家属代记" / "医护确认"
- Pagination: simple prev/next, page numbers on table bottom

=== DATA ANALYTICS CAPABILITIES (Web Specific) ===
The web admin includes a dedicated "数据分析" section with TWO sub-views:
A) 运营概览看板 (Operations Dashboard) — aggregate KPIs at a glance
B) 分析报表 (Analytics Reports) — drill-down with filters and rankings

Key metrics supported:
- 统计分析: 患者总数/活跃数/记录数/记录率 over time range
- 转化分析: registration → first record → daily record → 7-day streak
- 分布分析: patient distribution by tube count / diagnosis / surgery date / discharge duration
- 异常统计: total anomalies detected, by type (volume spike, color change, clarity change, temp spike, site issue)
- 依从性分析: daily record compliance rate per patient, 7/14/30-day windows
- Top-10 / Bottom-10: best and worst compliance patient lists (de-identified)
- 预警分析: patients with 3+ consecutive missed days, abnormal indicator alerts

Charts: line/bar/horizontal-bar only. NO pie charts, NO radar, NO 3D.
Color palette: mint-primary for normal/positive, coral for alerts/negative, mint-soft for neutral fill.
```

---

### 13.2 医护收件箱 — Inbox

```
[TARGET: Web Admin — Nurse Inbox]
[INHERIT: Nurse Global Prompt + Shared Foundation]

Nurse follow-up inbox. Full-width content panel.

TOP BAR:
Page title "患者收件箱" + notification bell with unread count.
Below: search input + filter controls.

PRIORITY TABS (pill style, horizontal):
全部 (N) · 红色 (N) · 橙色 (N) · 绿色 (N)
Each with count badge. Active tab with mint bg.

PATIENT ALERT CARDS (list, not grid):
Each card is a table-like row:
- R/Y/G dot (16px circle)
- Patient name (姓+* de-identified)
- Trigger reason: e.g. "引流量骤变 >50% 连续2天"
- Rule version tag + data range
- Time elapsed: "2小时前"
- Status badge: 待处理 / 已分配 / 处理中 / 稳定观察
- Arrow → to detail

Click card → right panel slides to patient detail (or navigate).

EMPTY STATE: "暂无患者信号，一切正常" with calm illustration.

LOADING: skeleton table rows matching row height.

Style: table-like efficiency, professional but not alarmist.
Sort/filter toolbar above list.
```

---

### 13.3 患者详情 — Patient Detail

```
[TARGET: Web Admin — Patient Detail View]
[INHERIT: Nurse Global Prompt + Shared Foundation]

Single patient drill-down. Can be split-view or full-page.

TOP HEADER (sticky):
← Back to Inbox
Patient: 李* | 女 56岁 | 诊断: 胰腺癌术后
Attending: 张教授 | 手术: 2026-07-15 | 出院: 2026-07-22
Data confidence badge: 患者自记

COMPREHENSIVE ASSESSMENT BOX (mint-soft bg, prominent):
🟢 整体稳定 · 可常规随访
OR
🟡 1个信号需留意 · 建议48h内联系
OR
🔴 3个信号触发 · 建议今日联系患者

SCROLL SECTIONS (vertical, clearly separated):

1. TUBE DRAINAGE TRENDS (per tube):
   7-day bar chart. Each bar = one day's volume.
   Threshold line (dashed, caution color) at 200ml.
   Tube selector tabs: ① 腹腔引流管 | ② 胰肠引流管

2. FLUID COLOR/CLARITY TIMELINE:
   Horizontal timeline, 7 days.
   Each day: color swatch dot + clarity icon (清澈/不澄清).

3. TEMPERATURE HISTORY:
   Line chart, 7 days. Normal range band (36.0-37.2) in mint-soft.

4. 引流液淀粉酶:
   Latest value + date + trend. History table below.

5. 管口照片:
   Recent photos in a 4-column grid. Click to enlarge.
   Date label below each.

6. 管口状况 TIMELINE:
   Vertical timeline: date + status icons.
   正常 → 红肿(07-28) → 正常(07-29).

7. ASSESSMENT SIGNAL DETAIL:
   Each triggered signal as an expandable row:
   - Signal name + R/Y/G dot
   - Triggering rule: "引流量 >50% 骤变 vs 前3日均值"
   - Data range: "07-27: 180ml → 07-28: 85ml (↓53%)"
   - Suggested action

8. FOLLOW-UP RECORDS:
   Last 3 entries. Each: date + nurse name + type + notes.
   "创建联系任务" CTA button.

FIXED BOTTOM BAR:
"创建联系任务" (mint) + "标记为已处理" + "返回收件箱"

Style: Higher information density than patient app, but clean.
Professional, scannable, action-oriented.
```

---

### 13.4 数据分析看板 — Analytics Dashboard

```
[TARGET: Web Admin — Analytics Dashboard (总览)]
[INHERIT: Nurse Global Prompt + Shared Foundation]

Full-width analytics dashboard. NO empty states — use placeholder data
with "暂无数据" badge where real data is unavailable.

TOP BAR:
Page title "数据分析" + date range picker (default: last 7 days).
Quick filter: 近7天 / 近14天 / 近30天 / 自定义范围.

=== ROW 1: KPI CARDS (4 cards, equal width, horizontal) ===
Each card: icon + label + BIG NUMBER + trend arrow + delta%.
Card 1 "管理患者": total count + new this week (+N)
Card 2 "今日记录率": % of active patients who recorded today + vs yesterday
Card 3 "异常信号": count of open R/Y alerts + trend
Card 4 "7日依从性": average compliance % + trend arrow

Background: surface white cards, 16px radius, 20px padding.
No empty cards — all 4 always visible.

=== ROW 2: CHARTS (2-column layout) ===
Left "记录趋势" (50% width):
  Line chart. X-axis = dates (7/14/30 days per filter).
  Two lines: "应记录人次" (mint-soft dashed) + "实际记录人次" (mint-primary solid).
  Y-axis = count. Legend top-right.
  If no data: show chart frame with "暂无数据" centered watermark.

Right "异常分布" (50% width):
  Horizontal bar chart. Y-axis = anomaly types:
  引流量骤变 / 颜色改变 / 清澈度改变 / 体温异常 / 管口异常.
  X-axis = count. Bars in coral descending.
  If no data: show chart frame with "暂无数据" centered watermark.

=== ROW 3: PATIENT RANKINGS (2-column layout) ===
Left "依从性 TOP-10" (50% width):
  Table: Rank (1-10) | 患者(姓+*) | 记录率(%) | 连续天数.
  Rank 1-3 with mint-deep badge. Table with mint-soft alt rows.
  If <10 patients: show available rows, rest marked "—".

Right "依从性 末位-10" (50% width):
  Table: Rank | 患者(姓+*) | 记录率(%) | 漏记天数 | 最后记录.
  Bottom-3 rows with coral-soft bg highlight.
  If <10 patients: show available rows, rest marked "—".

=== ROW 4: CONVERSION FUNNEL (full width) ===
Horizontal funnel: 注册 → 首次记录 → 持续记录(≥3天) → 连续7天.
Each stage = a horizontal bar, width proportional to count.
Count + conversion rate below each stage.
mint-primary fill, decreasing opacity per stage.
If no data: show empty funnel frame with "暂无数据".

=== ROW 5: DISTRIBUTION TABLES (2-column layout) ===
Left "按引流管数分布" (50% width):
  Table: 1根管(N) | 2根管(N) | 3根管(N) | 合计(N).
  Row for each: count + % of total. Bar chart inline.

Right "按出院时长分布" (50% width):
  Table: ≤7天 | 8-14天 | 15-30天 | 31-60天 | >60天.
  Row for each: count + % + small horizontal bar.

NO EMPTY ROWS. If a bucket has 0 patients, show "0 (0%)" with dimmed bar.
```

---

### 13.5 运营驱动模块 — Operations & Alerts

```
[TARGET: Web Admin — Operations & Alert Management]
[INHERIT: Nurse Global Prompt + Shared Foundation]

Split view: left side = 预警中心, right side = 运营驱动面板.
NO empty states — always show all sections with data or "暂无" placeholder.

TOP BAR (shared):
Tabs: 预警中心 | 运营驱动.
Date range picker at top-right.

============================================================
TAB 1: 预警中心 (Alert Center)
============================================================

=== SECTION 1: 连续未提交预警 (full width) ===
Alert banner at top (coral-soft bg, coral left border, Heiti SC bold title):
"⚠ 连续≥3天未提交记录的患者 (N)"

Below: patient table, sorted by consecutive missed days descending.
Columns: 患者(姓+*) | 管数 | 最后记录日期 | 连续未提交天数 | 此前依从性(%) | 操作.
Actions column: "联系患者" button (secondary) + "标记已知" button (muted).
Rows with ≥5 days missed → coral-soft bg highlight.

If no patients qualify: show "✅ 当前无连续≥3天未提交的患者" in mint-soft card.

=== SECTION 2: 指标异常预警 (full width) ===
Sub-tabs: 引流量异常 | 颜色/清澈度异常 | 体温异常 | 管口异常.

Each sub-tab = a filtered table:
Columns: 患者(姓+*) | 异常指标 | 当前值 | 阈值 | 触发日期 | 连续天数 | 操作.
Status dot per row (red/orange).
"查看详情" link → patient detail view.

Aggregate summary row at bottom of each sub-tab:
"共 N 名患者触发此异常，M 名已连续≥2天"

If no anomalies: "✅ 当前无此类异常" in mint-soft card.

=== SECTION 3: 预警汇总卡片 (sticky right panel, 280px) ===
Always visible summary sidebar:
- 🔴 红色预警: N (需立即联系)
- 🟡 橙色预警: N (48h内联系)
- 📊 未提交预警: N
- 📋 待处理联系任务: N

============================================================
TAB 2: 运营驱动 (Operations Drive)
============================================================

=== SECTION 1: 依从性驱动面板 (full width) ===
Header: "依从性管理" + "本月目标: 85%" + progress bar (mint-primary fill).

Two-column layout:

LEFT "依从性趋势" (60% width):
  Line chart. X-axis = dates (30 days). Y-axis = compliance % (0-100).
  Target line at 85% (mint-deep dashed).
  Actual line (mint-primary solid).
  Fill area below actual line (mint-soft gradient).
  If no data: chart frame with "暂无数据" watermark.

RIGHT "依从性分布" (40% width):
  Horizontal bar chart. Y-axis = compliance buckets:
  100% / 80-99% / 60-79% / 40-59% / <40%.
  X-axis = patient count.
  Colors: mint-deep → mint-primary → mint-soft → coral-soft → coral.
  Label per bar: count + %.

=== SECTION 2: 干预建议 (full width) ===
"基于当前数据，系统建议以下干预措施" (mint-soft bg header).

Table:
优先级 | 患者(姓+*) | 问题 | 建议行动 | 紧迫度.
Sorted by urgency desc.

Example rows:
- 高 | 王* | 连续5天未提交 + 此前引流量偏高 | 电话联系确认情况 | 🔴 今日
- 高 | 李* | 引流量3天骤变 >50% | 建议回院复查 | 🔴 今日
- 中 | 张* | 依从性连续2周 <60% | 发送鼓励消息 | 🟡 48h内
- 低 | 赵* | 首次使用、仅提交1次 | 推送使用指南 | 🟢 本周

Rows: coral-soft bg for 🔴, mint-soft for 🟡, no bg for 🟢.

If no actionable items: "✅ 当前所有患者状态良好，无需干预" in mint-soft card.

=== SECTION 3: 运营指标总览 (sticky right panel, 280px) ===
Always visible:
- 总注册患者: N
- 本周活跃: N (N%)
- 本月新增: N
- 平均依从性: N%
- 总记录条数: N
- 人均记录天数: N
- 平均带管时长: N天
- 拔管患者: N (N%)
```

## 14. Generation Order

```
== SHARED FOUNDATION (generate first) ==
1. Shared Design Foundation → common visual tokens for both platforms

== PATIENT MINI-PROGRAM (前端小程序) ==
2. Patient Global Prompt → unify patient-side experience
3. 首页看板 → core patient page, sets tone
4. 每日记录 → most critical entry path
5. 记录历史 → history timeline

== NURSE WEB ADMIN (后端医护 Web) ==
6. Nurse Global Prompt → unify professional experience
7. 数据看板(总览) → aggregate dashboard, KPI cards, distribution charts
8. 医护收件箱 → Inbox overview with priority filtering
9. 患者详情 → drill-down view with trends and assessment
10. 数据分析看板 → analytics with rankings, funnel, distributions
11. 运营驱动模块 → alerts (3-day miss, indicator anomalies) + operations drive
```

---

## 15. References

| Source | File |
| --- | --- |
| PRD v1.1 | `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-design-v1.0.md` |
| DB Schema | `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-db-schema.md` |
| API Design | `docs/superpowers/specs/2026-07-28-pancreapal-tube-care-api-design.md` |
| Enums | `common/enums.ts` |
| Nutrition Stitch v3 | `../营养小程序/design/stitch-ui-prompts-v3.md` |
| AGENTS.md | `AGENTS.md` |
