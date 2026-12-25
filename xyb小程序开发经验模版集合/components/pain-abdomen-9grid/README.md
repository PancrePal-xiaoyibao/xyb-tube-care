# pain-abdomen-9grid — 腹痛九宫格选点组件

> 基于 `body-point-selector` 的腹痛专用组件。
> 九宫格定位 + NRS 疼痛评分 + 频率选择 + 补充描述。

## 使用模式

```xml
<pain-abdomen-9grid
  selectedZoneIds="{{selectedPainZones}}"
  bind:zoneselect="onPainZoneSelect"
/>
```

## 九宫格区域定义

基于医学腹部九区法 (9-region abdominal division)，坐标适配腹部轮廓图。

| ID | 通俗名称 | 标准名称 | 关联器官 |
|----|----------|----------|----------|
| `right_upper` | 右上腹 | 右季肋区 | 肝、胆囊、右肾、十二指肠 |
| `epigastric` | 上腹部 | 腹上区 | 胃、十二指肠、胰腺 |
| `left_upper` | 左上腹 | 左季肋区 | 脾、左肾、胰尾 |
| `right_mid` | 右中腹 | 右外侧区 | 升结肠、右输尿管 |
| `umbilical` | 脐周 | 脐区 | 小肠、横结肠 |
| `left_mid` | 左中腹 | 左外侧区 | 降结肠、左输尿管 |
| `right_lower` | 右下腹 | 右髂区 | 阑尾、盲肠 |
| `suprapubic` | 下腹部 | 耻区 | 膀胱、子宫、直肠 |
| `left_lower` | 左下腹 | 左髂区 | 乙状结肠 |

## 坐标参考（腹部轮廓 SVG/PNG 底图上的百分比位置）

```javascript
const ABDOMEN_9_ZONES = [
  { id: 'right_upper',  label: '右上腹', x: 65, y: 25 },
  { id: 'epigastric',   label: '上腹部', x: 50, y: 22 },
  { id: 'left_upper',   label: '左上腹', x: 35, y: 25 },
  { id: 'right_mid',    label: '右中腹', x: 65, y: 50 },
  { id: 'umbilical',    label: '脐周',   x: 50, y: 48 },
  { id: 'left_mid',     label: '左中腹', x: 35, y: 50 },
  { id: 'right_lower',  label: '右下腹', x: 65, y: 72 },
  { id: 'suprapubic',   label: '下腹部', x: 50, y: 75 },
  { id: 'left_lower',   label: '左下腹', x: 35, y: 72 },
];
```

## 选中区域后追加数据

选中腹部区域后，展示附加表单：

### 1. 疼痛频率（下拉菜单）

```javascript
const PAIN_FREQUENCY_OPTIONS = [
  { value: 'continuous',    label: '持续疼痛' },
  { value: 'every_hour',    label: '每小时 1-2 次' },
  { value: 'every_few_hours', label: '每几小时 1 次' },
  { value: 'several_daily', label: '每天几次' },
  { value: 'once_daily',    label: '每天 1 次' },
  { value: 'few_weekly',    label: '每周几次' },
  { value: 'occasional',    label: '偶尔' },
];
```

### 2. NRS 疼痛评分（0-10 滑动条）

| 分值 | 等级 | 描述 |
|------|------|------|
| 0 | 无痛 | 完全不痛 |
| 1-3 | 轻度 | 有痛感但可忽略，不影响日常 |
| 4-6 | 中度 | 疼痛明显，影响部分日常活动 |
| 7-9 | 重度 | 疼痛剧烈，严重影响生活 |
| 10 | 剧痛 | 无法忍受，需紧急处理 |

### 3. 疼痛性质（多选）

```javascript
const PAIN_NATURE_OPTIONS = [
  { value: 'dull', label: '钝痛' },
  { value: 'sharp', label: '刺痛' },
  { value: 'cramping', label: '绞痛' },
  { value: 'burning', label: '烧灼痛' },
  { value: 'pressing', label: '压迫痛' },
  { value: 'colicky', label: '阵发性痛' },
];
```

### 4. 补充描述（文本输入）

自由文本输入框，限制 200 字。

## 数据模型（提交格式）

```typescript
interface PainEntry {
  zone_id: string;          // 九宫格区域 ID
  frequency: string;        // 频率枚举
  nrs_score: number;        // NRS 0-10
  pain_nature: string[];    // 疼痛性质（多选）
  description: string;      // 补充描述
  recorded_at: string;      // ISO 时间戳
}
```

## 组件 Props

| 属性 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `imageSrc` | String | 内置腹图 | 腹部底图（可替换） |
| `selectedZoneIds` | Array | `[]` | 已选区域 |
| `painData` | Object | `{}` | `{ [zoneId]: PainEntry }` |

## 组件 Events

| 事件 | 参数 | 说明 |
|------|------|------|
| `zoneselect` | `{ zoneId, zones, selectedIds }` | 区域点击 |
| `painupdate` | `{ zoneId, painEntry }` | 疼痛数据变更 |
