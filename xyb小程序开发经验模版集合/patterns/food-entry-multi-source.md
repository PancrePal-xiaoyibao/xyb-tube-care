# 食物热量/营养查询与多源录入功能设计

> **适用场景**: 营养管理、饮食记录、食谱分析等需要食物热量查询和录入的小程序
> **版本**: v1.2
> **关联模式**: `外包API代理模式` · `AI视觉识别模式` · `百度OCR识别模式`
> **实现文件**: `apps/miniprogram/pages/index/index.js` · `cloudbase/functions/api/handlers/food-search.js` · `cloudbase/functions/api/handlers/food-detail.js` · `cloudbase/functions/api/handlers/food-recognize.js` · `cloudbase/functions/api/handlers/food-ingredient.js`

---

## 一、功能概述

为营养管理小程序提供**四种食物录入路径**，按优先级与 fallback 链组织：

### 优先级链

```
文本优先: RollToolsApi 搜索（最快最准）
    ↓ 无文本/不认识时
图片识别: FastGPT RAG + VLLM（菜品/食物识别，类似 RollTools 图片版）
    
配料表专门通道:
    百度 OCR 高精度（印刷文字提取，速度快）
    ↓ OCR 识别失败/模糊时
    FastGPT RAG + VLLM（fallback 兜底识别）
```

### 四种路径

| 路径 | 优先级 | 技术 | 说明 | 适用场景 |
|------|--------|------|------|----------|
| 🔍 搜索热量 | P0 优先 | RollToolsApi | 输入食物名 → 查询营养数据 → 选择份量 | 知道吃了什么，查热量 |
| 📸 拍照识餐 | P1 图片 | FastGPT RAG+VLLM | 拍照 → AI 识别菜品食物 → 结构化数据 | 餐厅吃饭，拍整桌 |
| ✏️ 手动热量 | P0 文本 | 本地表单 | 手动输入名称+kcal+三大营养素 | 包装上写了热量 |
| 🏷️ 配料表识别 | 专用通道 | 百度OCR → FastGPT fallback | 拍照 → OCR 提取标签 → 失败则 AI 兜底 | 超市包装食品 |

## 二、架构设计

```
┌──────────────────────────────────────────────────────────┐
│                 小程序前端 (WXML/JS/WXSS)                   │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌─────────┐     │
│  │ 搜索面板  │ │ 拍照面板  │ │ 手动面板  │ │配料表面板│     │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬────┘     │
│       │            │            │            │           │
│  ┌────┴────────────┴────────────┴────────────┴─────┐     │
│  │           已选食物清单 + 营养合计                  │     │
│  └────────────────────────┬────────────────────────┘     │
│                           │                              │
└───────────────────────────┼──────────────────────────────┘
                            │ HTTP API
┌───────────────────────────┼──────────────────────────────┐
│                    云函数 API 网关                         │
│  ┌──────────┐ ┌──────────┐ ┌─────────┐ ┌──────────┐     │
│  │food-search│ │food-detail│ │food-rec.│ │food-ingr.│     │
│  └─────┬────┘ └─────┬────┘ └────┬────┘ └────┬─────┘     │
│        │            │           │           │            │
└────────┼────────────┼───────────┼───────────┼────────────┘
         │            │           │           │
    ┌────▼────┐  ┌────▼────┐ ┌───▼────┐ ┌───▼──────────┐
    │RollTools│  │RollTools│ │FastGPT │ │百度 OCR (主)  │
    │搜索API  │  │详情API  │ │RAG+VLLM│ │↓ fallback     │
    │(P0优先) │  │         │ │(P1图片)│ │FastGPT (兜底) │
    └─────────┘  └─────────┘ └────────┘ └──────────────┘
```

### 核心原则

1. **密钥安全**：所有第三方 API 密钥仅存放在云函数服务端，小程序禁止持有
2. **云函数代理**：小程序通过云函数间接调用第三方 API，不在前端暴露请求细节
3. **结构化存储**：食物数据统一为 `{name, kcal, protein_g, carbs_g, fat_g}` 结构
4. **优先级明确**：RollTools 文本优先；图片用 FastGPT；配料表专用百度OCR，失败 fallback FastGPT
5. **FastGPT 双重角色**：(a) 菜品食物图片识别（主），(b) 配料表 OCR 失败时的兜底识别

## 三、路径一：搜索热量

### 3.1 第三方 API 选型

使用 **RollToolsApi (mxnzp.com)** 免费食物营养 API：
- 提供食物名称搜索、详情查询
- 返回热量、蛋白质、脂肪、碳水、GI/GL 值
- APP_ID + APP_SECRET 认证，免费额度充足

### 3.2 搜索云函数

**文件**: `cloudbase/functions/api/handlers/food-search.js`

```js
// 代理 RollToolsApi 搜索接口
// GET /patients/:patientId/food-search?keyword=苹果&page=1
async function searchFood(ctx) {
  const { keyword, page = 1 } = ctx.query;
  if (!keyword) throw Object.assign(new Error('缺少 keyword'), { status: 400 });

  const apiUrl = `https://www.mxnzp.com/api/food_heat/food/search?keyword=${encodeURIComponent(keyword)}&page=${page}&app_id=${APP_ID}&app_secret=${APP_SECRET}`;
  // ... HTTP 请求 + 响应格式化
  return {
    list: items.map(formatFoodItem),
    total: data.total,
    hint: data.hint || '',
  };
}
```

### 3.3 详情云函数

**文件**: `cloudbase/functions/api/handlers/food-detail.js`

```js
// 代理 RollToolsApi 详情接口
// GET /patients/:patientId/food-detail?foodId=xxx
async function getFoodDetail(ctx) {
  const { foodId } = ctx.query;
  // 返回: protein, fat, carbohydrate, glycemicIndex { gi, giLabel, gl, glLabel }, healthLevel, healthLabel
}
```

### 3.4 前端搜索流程

```js
// 1. 防抖输入（400ms）
onSearchFood() {
  if (this._searchTimer) clearTimeout(this._searchTimer);
  this._searchTimer = setTimeout(() => this._doSearchFood(), 400);
}

// 2. 执行搜索
async _doSearchFood() {
  const result = await api.searchFood(patientId, keyword, 1);
  this.setData({ foodSearchResults: result.list, foodSearchHasMore: result.total > result.list.length });
}

// 3. 选择食物 + 获取详情
async onSelectFood(e) {
  const item = e.currentTarget.dataset.item;
  // 先加入基础热量数据
  const newItem = { uniqId, foodId: item.foodId, name: item.name, kcal: portionKcal, ... };
  // 后台异步获取详细营养 + GI/GL
  const detail = await api.getFoodDetail(patientId, item.foodId);
  // 更新蛋白质/脂肪/碳水/GI/GL
}
```

### 3.5 前端 API 封装

**文件**: `apps/miniprogram/services/api.js`

```js
async searchFood(patientId, keyword, page = 1) {
  return this.request('GET', `/patients/${patientId}/food-search`, { keyword, page });
}

async getFoodDetail(patientId, foodId) {
  return this.request('GET', `/patients/${patientId}/food-detail`, { foodId });
}
```

## 四、路径二：拍照识餐（AI 视觉识别）

### 4.1 设计思路

通过 FastGPT Vision API 识别餐盘照片中的食物，提取结构化营养数据。

### 4.2 云函数实现

**文件**: `cloudbase/functions/api/handlers/food-recognize.js`

```
POST /patients/:patientId/food-recognize

请求: { imageUrl: string }
响应: {
  foods: [{name, kcal, protein_g, carbs_g, fat_g, portion, confidence}],
  totals: {kcal, protein_g, carbs_g, fat_g},
  aiNotes: string,
  rawSummary: string
}
```

### 4.3 AI Prompt 设计

```
你是一名专业的营养师助手。请识别照片中的食物种类并估计营养数据。

严格按照 JSON 格式回复（只返回 JSON）：
{
  "foods": [
    {
      "name": "食物名称",
      "kcal": 数字,
      "protein_g": 数字,
      "carbs_g": 数字,
      "fat_g": 数字,
      "portion": "份量描述",
      "confidence": "high/medium/low"
    }
  ],
  "notes": "简要说明（不超过50字）"
}
```

### 4.4 解析策略（多层 fallback）

```
策略1: 从 ```json ... ``` 代码块提取 → JSON.parse
策略2: 直接 JSON.parse 全文
策略3: 正则 fallback 从自然语言中提取
策略4: 返回 rawOnly 原文给前端展示
```

### 4.5 调用流程

```
小程序选择照片 → 上传云存储 → 获取临时 URL
→ cloudFunctionCall('foodRecognize', { imageUrl })
→ 云函数下载图片转 Base64 → FastGPT Vision API
→ 解析结构化 JSON → 返回前端
```

## 五、路径三：手动热量输入

### 5.1 设计

简单的表单输入：食物名称 + 热量(kcal) + 蛋白质(g) + 碳水(g) + 脂肪(g)

```js
onAddManualFood() {
  const { name, kcal, protein, carbs, fat } = manualFood;
  // 校验 → 构造 item → 加入 foodSelectedList → _calcFoodTotals
  // 重置表单
}
```

## 六、路径四：配料表识别（百度 OCR → FastGPT fallback）

### 6.1 设计原理与 fallback 链

配料表识别采用**双层降级策略**：主用百度 OCR（精度高、速度快），识别失败时 fallback 到 FastGPT RAG + VLLM。

```
拍照 → 百度 OCR 高精度识别
         ├── 成功（90%+ 场景）→ 正则解析营养标签 → 返回结构化数据
         └── 失败/结果为空/置信度低
              └── fallback: FastGPT RAG + VLLM 兜底识别
```

**与"拍照识餐"本质不同**：

| 对比项 | 拍照识餐（菜品食物） | 配料表识别（包装标签） |
|--------|-------------------|---------------------|
| 主力技术 | FastGPT RAG + VLLM | 百度 OCR accurate_basic |
| fallback | — | FastGPT RAG + VLLM |
| 识别目标 | 菜品种类+份量估算 | 印刷文字→营养数据 |
| 速度 | 慢（AI 推理） | **快**（纯 OCR 文字提取） |
| 精度 | 估算（high/medium/low） | 精确（OCR 原文提取） |
| 适用 | 餐厅整桌、无包装 | 超市包装食品、有营养标签 |
| Token 成本 | 高（图文多模态） | 低（纯文字 OCR，无 Token 消耗） |

> **FastGPT 双重角色**：在菜品识别场景中作为主力引擎；在配料表场景中作为百度 OCR 的 fallback 兜底。

### 6.2 云函数实现

**文件**: `cloudbase/functions/api/handlers/food-ingredient.js`

```
POST /patients/:patientId/food-ingredient

请求: { imageUrl: string }
响应: {
  code: 0,
  message: "已识别: 食品名称",
  data: {
    words: ["OCR识别行1", "行2", ...],
    rawText: "完整识别原文",
    wordsCount: 30,
    parsed: {
      name: "食品名称",
      kcal: 358,
      protein: 8.5,
      fat: 12.0,
      carbs: 45.0,
      dietaryFiber: 2.0,
      sodium: 350,
      perUnit: "100g",
      ingredients: "小麦粉,白砂糖,..."
    }
  }
}
```

### 6.3 百度 OCR 认证流程

```js
// 1. 获取 access_token（带缓存，约 30 天有效）
const tokenUrl = `https://aip.baidubce.com/oauth/2.0/token?grant_type=client_credentials&client_id=${API_KEY}&client_secret=${SECRET_KEY}`;

// 2. 调用高精度识别
const ocrUrl = `https://aip.baidubce.com/rest/2.0/ocr/v1/accurate_basic?access_token=${token}`;
// POST Content-Type: application/x-www-form-urlencoded
// Body: image=<base64>&detect_direction=true&paragraph=true
```

### 6.4 营养信息解析算法

从 OCR 文字中正则匹配中国食品营养标签标准格式：

```js
// 能量: "1500kJ / 358kcal" → 优先取 kcal，否则 kJ÷4.184 换算
const kcalMatch = fullText.match(/(?:能量|热量)[：:\s]*[\d,.]+(?:kJ|kj)[/／\s]*([\d,.]+)\s*(?:kcal|千卡)/i);

// 蛋白质: "蛋白质 8.5g"
const proteinMatch = fullText.match(/蛋白质[：:\s]*([\d,.]+)\s*(?:g|克)/i);

// 脂肪、碳水、膳食纤维、钠 — 同上模式

// 食品名称: OCR 前几行中不含数字的较短文字
// 配料表: "配料: 小麦粉,..." 或 "配料表：" 后全部内容
```

### 6.5 前端拍照流程

```js
// 1. 调起相机拍照（仅后置摄像头）
onPhotoIngredientLabel() {
  wx.chooseMedia({
    count: 1,
    mediaType: ['image'],
    sourceType: ['camera'],
    sizeType: ['compressed'],
    camera: 'Back',
    success: (res) => this._processIngredientPhoto(res.tempFiles[0].tempFilePath),
  });
}

// 2. 上传 + Baidu OCR 识别
async _processIngredientPhoto(photoPath) {
  // 2a. 上传云存储
  const uploadRes = await wx.cloud.uploadFile({ cloudPath: `ingredient/${patientId}/${ts}.jpg`, filePath: photoPath });
  // 2b. 获取临时 URL
  const tempRes = await wx.cloud.getTempFileURL({ fileList: [uploadRes.fileID] });
  // 2c. 调用百度 OCR 云函数
  const result = await api.recognizeIngredient(patientId, tempRes.fileList[0].tempFileURL);
  // 2d. 直接使用解析结果（无需 JSON parse fallback）
  this.setData({ ingredientParsed: result.data.parsed });
}
```

### 6.6 与旧版 FastGPT OCR 的差异

| 对比项 | 旧版（FastGPT Vision） | 新版（百度 OCR） |
|--------|----------------------|-------------------|
| 识别方式 | AI 生成式回答 | 专业 OCR 引擎 |
| 输出格式 | JSON 字符串（需 parse） | 结构化文字 |
| 数字精度 | AI 可能编造数字 | 精确 OCR 提取 |
| 解析复杂度 | 三层 JSON fallback | 正则直接匹配 |
| 费用 | Token 计费（贵） | 1000次/日免费（标准版） |
| 适用场景 | 复杂场景通用 | 印刷文字专用 |

## 七、份量换算系统

### 7.1 单位映射表

```js
UNIT_WEIGHT_MAP: {
  '个': { default: 80, note: '约80g/个（馒头面包类）' },
  '碗': { default: 150, note: '约150g/碗（米饭类）' },
  '片': { default: 40, note: '约40g/片（面包类）' },
  '杯': { default: 250, note: '约250ml/杯' },
  'ml': { default: 1, note: '1ml ≈ 1g' },
  'g':  { default: 1, note: '克' },
  '斤': { default: 500, note: '500g' },
  '两': { default: 50, note: '50g' },
  '份': { default: 200, note: '约200g/份' },
  '根': { default: 150, note: '约150g/根' },
  '块': { default: 50, note: '约50g/块' },
  '勺': { default: 15, note: '约15g/勺' },
  '只': { default: 80, note: '约80g/只' },
}
```

### 7.2 份量计算

```js
calcPortionKcal(caloryPer100, gram) {
  if (!caloryPer100 || !gram) return 0;
  return Math.round((caloryPer100 / 100) * gram);
}
```

### 7.3 输入解析

用户输入 "苹果2个" → 解析为 `{ keyword: "苹果", quantity: 2, unit: "个" }`

```js
parseFoodInput(input) {
  const re = /^(.+?)(\d+(?:\.\d+)?)\s*(个|碗|片|杯|ml|g|斤|两|份|根|块|勺|只)?$/;
  const match = text.match(re);
  // ...
}
```

## 八、已选食物清单

### 8.1 数据结构

```js
foodSelectedList: [
  {
    uniqId: 'food_xxx',        // 前端唯一 ID
    foodId: 'api_food_id',      // API 食物 ID
    name: '苹果',
    kcal: 104,
    protein: 0.5,
    carbs: 27.6,
    fat: 0.3,
    giLabel: '低GI',
    glLabel: '中GL',
    healthLabel: '绿灯食物',
    portionGram: 200,
    portionDesc: '200g',
    source: 'api_search',       // api_search | manual | ingredient_ocr
  }
]
```

### 8.2 营养合计

```js
_calcFoodTotals(list) {
  const totals = { kcal: 0, protein: 0, carbs: 0, fat: 0 };
  (list || []).forEach(item => {
    totals.kcal = Math.round((totals.kcal + (item.kcal || 0)) * 10) / 10;
    totals.protein = Math.round((totals.protein + (item.protein || 0)) * 10) / 10;
    // ...
  });
  this.setData({ foodTotals: totals });
}
```

## 九、保存到服务端

提交时将结构化食物清单转为 API 格式：

```js
const items = foodSelectedList.map(item => ({
  food_name: item.name,
  portion_description: item.portionDesc || '',
  energy_kcal: item.kcal || 0,
  protein_g: item.protein || 0,
  fat_g: item.fat || 0,
  carbs_g: item.carbs || 0,
  dietary_fiber_g: item.dietaryFiber || null,
  sodium_mg: item.sodium || null,
  per_unit: item.perUnit || null,
  ingredients: item.ingredients || null,
  source: item.source || 'manual',
  is_estimated: false,
}));

await api.createMealLog(patientId, {
  meal_slot: mealSlot,
  record_mode: 'structured',
  items,
  totals_kcal: foodTotals.kcal,
  totals_protein_g: foodTotals.protein,
});
```

无结构化清单时兜底纯文字备注模式（向后兼容）。

### 9.2 CloudBase 数据库字段映射

> **表**: `meal_items`（CloudBase MySQL 8.0 / TDSQL-C）  
> **迁移**: `db/migrations-mysql/11-add-meal-item-nutrition-fields.sql`  
> **Handler**: `cloudbase/functions/api/handlers/ledger.js` `createMealLog()`

| 前端字段 | API 字段 | DB 列 | 类型 | 来源 |
|----------|----------|-------|------|------|
| `name` | `food_name` | `food_name` | VARCHAR(256) | 所有路径 |
| `portionDesc` | `portion_description` | `portion_description` | VARCHAR(128) | 所有路径 |
| `kcal` | `energy_kcal` | `estimated_energy_kcal` | INT | RollTools / FastGPT / OCR / 手动 |
| `protein` | `protein_g` | `estimated_protein_g` | DECIMAL(5,1) | RollTools / FastGPT / OCR / 手动 |
| `fat` | `fat_g` | `estimated_fat_g` | DECIMAL(5,1) | RollTools / FastGPT / OCR / 手动 |
| `carbs` | `carbs_g` | `estimated_carbs_g` | DECIMAL(5,1) | RollTools / FastGPT / OCR / 手动 |
| `dietaryFiber` | `dietary_fiber_g` | `dietary_fiber_g` | DECIMAL(5,1) | RollTools / 百度OCR |
| `sodium` | `sodium_mg` | `sodium_mg` | DECIMAL(7,1) | RollTools / 百度OCR |
| `perUnit` | `per_unit` | `per_unit` | VARCHAR(16) | 百度OCR |
| `ingredients` | `ingredients` | `ingredients` | TEXT | 百度OCR |
| `source` | `source` | `source` | VARCHAR(32) | `api_search` / `manual` / `ingredient_ocr` / `ai_photo` |

> **注意**: `dietary_fiber_g` 和 `sodium_mg` 为可选项，不影响现有 kcal/protein 核心计算逻辑。`ingredients` 为 TEXT 大字段，仅配料表 OCR 路径写入。

## 十、UI/交互设计

### 10.1 四按钮入口行

```
┌─────────┬─────────┬─────────┬─────────┐
│ 🔍搜索   │ 📸拍照   │ ✏️手动   │ 🏷️配料表 │
└─────────┴─────────┴─────────┴─────────┘
```

### 10.2 面板切换

- 每个按钮绑定 `data-mode`，点击切换 `foodEntryMode`
- 搜索面板：输入框 + 搜索结果列表 + 份量输入 + 添加按钮
- 配料表面板：拍照按钮 + 加载态 + 识别结果展示 + 确认按钮
- 手动面板：食物名称 + kcal/protein/carbs/fat 四个输入框 + 添加按钮

### 10.3 已选食物清单

```
┌──────────────────────────────────────┐
│ 📋 已选食物 (3)        合计 520 kcal  │
├──────────────────────────────────────┤
│ 🟢 苹果 200g ...... 104 kcal    ✕   │
│ 🟡 红烧肉 150g ..... 316 kcal    ✕   │
│ ⚪ 米饭 100g ....... 116 kcal    ✕   │
├──────────────────────────────────────┤
│ 蛋白质 15.5g | 碳水 62.3g | 脂肪 22.1g│
└──────────────────────────────────────┘
```

## 十一、关键技术要点

| 要点 | 说明 |
|------|------|
| 输入防抖 | 搜索输入 400ms 防抖，避免频繁 API 请求 |
| 异步详情 | 先展示基础热量，后台异步加载 GI/GL 等详情 |
| 唯一 ID | 前端 `uniqId = food_${timestamp}_${random}` 追踪每项 |
| 来源标记 | `source` 字段区分 api_search / manual / ingredient_ocr |
| 向后兼容 | 无结构化清单时 fallback 纯文字备注 |
| 云存储 | 配料表照片存 `ingredient/{patientId}/{timestamp}.jpg` |
| 临时 URL | `wx.cloud.getTempFileURL()` 将 fileID 转为可访问链接 |
| OCR Token 缓存 | 百度 access_token 缓存约 30 天，避免每次请求 |
| OCR 图片限制 | 4MB 以内，拍照时使用 `compressed` 压缩 |

## 十二、环境变量

| 变量 | 位置 | 说明 |
|------|------|------|
| `MXNZP_APP_ID` | 云函数 | RollToolsApi (mxnzp.com) APP_ID |
| `MXNZP_APP_SECRET` | 云函数 | RollToolsApi APP_SECRET |
| `BAIDU_OCR_APP_ID` | 云函数 | 百度 OCR AppID |
| `BAIDU_OCR_API_KEY` | 云函数 | 百度 OCR API Key |
| `BAIDU_OCR_SECRET_KEY` | 云函数 | 百度 OCR Secret Key |
| `FASTGPT_BASE_URL` | 云函数 | FastGPT 地址 |
| `FASTGPT_API_KEY` | 云函数 | FastGPT API 密钥 |
