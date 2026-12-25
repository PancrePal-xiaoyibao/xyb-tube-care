# body-point-selector — 人体可视化选点组件

> 通用"人体图 + 可点击区域"组件。
> 图案可替换（胸腹、四肢、全身），区域坐标自定义，交互状态统一。

## 设计来源

提取自「小胰宝带管护理君」项目 `docs/miniprogram-demo.html` 引流管人体可视化设计。
核心方法：**底图 + 绝对定位指示点 + 百分比坐标 + 交互状态管理**。

### 原始实现分析

```javascript
// 1. 坐标配置 → 区域定义（数据层）
const TUBE_POSITIONS = [
  { key: 'right_upper', label: '右上腹引流管', x: 60, y: 45 },
  { key: 'right_lower', label: '右下腹引流管', x: 58, y: 58 },
  { key: 'left_upper',  label: '左上腹引流管', x: 42, y: 48 },
  { key: 'left_lower',  label: '左下腹引流管', x: 38, y: 45 }
];

// 2. 点选状态 → 运行时状态（视图层）
let tubeGuideConfig = [
  { id: 1, position: 'left_upper',  completed: false },
  { id: 2, position: 'right_lower', completed: false }
];

// 3. 渲染映射 → 状态驱动 DOM
tubeGuideConfig.forEach(t => {
  const meta = getTubePositionMeta(t.position);  // 数据 → 坐标
  dot.style.left = meta.x + '%';                  // 百分比定位
  dot.style.top  = meta.y + '%';
  dot.className = `guide-hotspot ${t.completed ? 'completed' : 'pending'}`;
  dot.onclick = () => selectTubeFromGuide(t.id);  // 事件绑定
});
```

### 提炼的通用模式

```
┌──────────────────────────────────────────────────────┐
│  配置层 (data)           运行时状态层 (state)          │
│  ┌────────────────┐     ┌────────────────────┐       │
│  │ zoneDefs[N]     │     │ zoneStates[N]       │       │
│  │ - id            │────▶│ - id                │       │
│  │ - label         │     │ - selected          │       │
│  │ - x, y (%, %)   │     │ - disabled          │       │
│  │ - metadata      │     │ - extraData         │       │
│  └────────────────┘     └────────────────────┘       │
│                                       │               │
│          ┌────────────────────────────┘               │
│          ▼                                            │
│  渲染层 (view)                                        │
│  ┌──────────────────────────────────────────────┐    │
│  │  position: relative 容器                      │    │
│  │  ├── <image ... /> (底图)                     │    │
│  │  ├── <view class="hotspot" ... /> 区域 1     │    │
│  │  ├── <view class="hotspot" ... /> 区域 2     │    │
│  │  └── ...                                     │    │
│  └──────────────────────────────────────────────┘    │
│                                                       │
│  交互层 (event)                                       │
│  ┌────────────────────────────────────────────┐      │
│  │  bindtap → onZoneTap(zoneId)                │      │
│  │  组件 emit: 'zoneselect' { zoneId, meta }   │      │
│  └────────────────────────────────────────────┘      │
└──────────────────────────────────────────────────────┘
```

## 通用化关键设计决策

### 1. 百分比坐标系统

所有区域坐标使用 **百分比**（0–100）而不是像素，确保不同尺寸设备一致。

```typescript
interface ZoneDef {
  id: string;           // 区域唯一标识
  label: string;        // 展示名称
  x: number;            // 热点圆心 X（%），相对容器宽度
  y: number;            // 热点圆心 Y（%），相对容器高度
  color?: string;       // 区域色标（可选，覆盖默认）
  meta?: Record<string, any>; // 扩展元数据（如可能病因、器官名）
}
```

### 2. 状态分层

- **配置层** `zoneDefs`：只读，区域定义
- **状态层** `zoneStates`：可变，运行时选中/禁用/进度
- **事件层**：通过 `triggerEvent` 上报父组件

### 3. 交互状态枚举

| 状态 | CSS Class | 视觉效果 |
|------|-----------|----------|
| `idle` | — | 默认空心圆 |
| `selected` | `.selected` | 填充品牌色，可加脉冲 |
| `disabled` | `.disabled` | 灰色半透明，不可点击 |
| `completed` | `.completed` | 绿色实心（引导流程场景） |

### 4. 通用 Props

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `imageSrc` | String | — | 人体底图路径 |
| `zones` | Array\<ZoneDef\> | `[]` | 区域定义列表 |
| `selectedIds` | Array\<String\> | `[]` | 已选中区域 ID 列表 |
| `multiSelect` | Boolean | `true` | 是否多选 |
| `dotSize` | Number | `40` | 热点大小（rpx） |
| `activeColor` | String | `'#176B52'` | 选中态颜色 |
| `showLabels` | Boolean | `true` | 是否在图下方显示标签列表 |
| `showProgress` | Boolean | `false` | 是否显示进度条 |

### 5. 通用 Events

| 事件名 | 参数 | 说明 |
|--------|------|------|
| `zoneselect` | `{ zoneId, zones, selectedIds }` | 点击区域时触发 |
| `zonechange` | `{ selectedIds, zones }` | 选中状态变更后触发 |

## 腹痛九宫格适配

`pain-abdomen-9grid` 组件基于 `body-point-selector`，配置 9 区腹部图：

```
┌──────────────┬──────────────┬──────────────┐
│  右上腹       │   上腹部      │  左上腹       │
│  right_upper │ epigastric   │ left_upper   │
│  肝、胆、右肾 │  胃、十二指肠 │ 脾、左肾      │
├──────────────┼──────────────┼──────────────┤
│  右中腹       │   脐周        │  左中腹       │
│  right_mid   │ umbilical    │ left_mid     │
│  升结肠、输尿管│ 小肠          │ 降结肠、输尿管 │
├──────────────┼──────────────┼──────────────┤
│  右下腹       │   下腹部      │  左下腹       │
│  right_lower │ suprapubic   │ left_lower   │
│  阑尾、盲肠   │  膀胱、子宫   │ 乙状结肠      │
└──────────────┴──────────────┴──────────────┘
```

### 患者端 vs 专业端展示差异

| 层级 | 患者端 | 专业端 |
|------|--------|--------|
| 网格标签 | 通俗名称（右上腹…） | 医学术语 + 器官名称 |
| 可能原因 | **不展示** | 展示关联疾病 |
| 警示说明 | "这个位置不舒服可以和医生聊聊" | 无额外限制 |

### NRS 疼痛评分联动

选中位置后展示：
- 频率选择（下拉：1-2次/小时 / 每天几次 / …）
- NRS 评分（0-10 滑动条，附描述文案）
- 补充描述文本框
