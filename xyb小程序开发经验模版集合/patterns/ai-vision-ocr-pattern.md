# AI 图片识别与 OCR 文本提取模式

> **可复用模式** · 适用于通过 AI 大模型对图片进行视觉识别、OCR 文字提取
> **关键词**: FastGPT Vision、图片AI识别、OCR、多模态AI、配料表识别、拍照识餐、百度OCR

---

## 适用场景

- 拍照识别**菜品/食物**种类 → FastGPT Vision（AI 理解图片内容）
- 拍照识别**配料表/营养成分表**印刷文字 → 百度 OCR（专业文字提取）
- 名片/单据/发票的文字识别
- 任何需要「图片 → 结构化数据」的场景

**两种技术路线（按场景选，不可混用）**：

| 路线 | 技术 | 适用场景 | 精度 | 速度 | 成本 |
|------|------|----------|------|------|------|
| AI 视觉识别 | FastGPT Vision / GPT-4o | 识别**菜品食物种类**、场景理解、非印刷文字 | 估算 | 慢（需 AI 推理） | Token计费 |
| 专业 OCR | 百度 OCR / Tesseract | 印刷文字、表单、**包装配料表** | 精确 | **快**（纯文字提取） | 免费额度 |

> **定位原则**：FastGPT = 菜品/食物识别（类似 RollToolsApi 的图片版），百度 OCR = 配料表/包装文字解析。两者不通用的场景不要互换。

## 核心流程

```
┌──────────────────────────────────────────────────────┐
│                   小程序前端                           │
│  1. wx.chooseMedia() → 拍照/选图                      │
│  2. wx.cloud.uploadFile() → 上传云存储                 │
│  3. wx.cloud.getTempFileURL() → 获取临时下载链接       │
│  4. 调用云函数 (传 imageUrl)                           │
│  5. 展示结构化识别结果                                  │
└─────────────────────┬────────────────────────────────┘
                      │
┌─────────────────────▼────────────────────────────────┐
│            云函数 Handler (AI Vision)                  │
│  1. 从云存储下载图片 → 转 Base64                       │
│  2. 构造多模态 Prompt (text + image_url)              │
│  3. 调用 AI Vision API (FastGPT / OpenAI / Claude)   │
│  4. 多层 fallback 解析 JSON                           │
│  5. 返回结构化数据                                    │
└──────────────────────────────────────────────────────┘
```

## 一、前端拍照 + 上传模板

```js
// ===== 步骤 1：调起相机拍照 =====
onTakePhoto() {
  if (this.data.loading) return;
  
  wx.chooseMedia({
    count: 1,
    mediaType: ['image'],
    sourceType: ['camera'],      // 只拍照（或加 'album' 允许相册）
    sizeType: ['compressed'],    // 压缩节省带宽
    camera: 'Back',              // 后置摄像头
    success: (res) => {
      this._processPhoto(res.tempFiles[0].tempFilePath);
    },
    fail: (err) => {
      if (err.errMsg && err.errMsg.includes('cancel')) return;
      wx.showToast({ title: '拍照失败，请重试', icon: 'none' });
    },
  });
}

// ===== 步骤 2：上传云存储 → 获取临时链接 → 调用 AI =====
async _processPhoto(photoPath) {
  this.setData({ loading: true, error: '', result: null });

  try {
    // 2a. 上传到云存储
    const cloudPath = `photos/${this.data.patientId}/${Date.now()}_${Math.random().toString(36).slice(2, 8)}.jpg`;
    const uploadRes = await wx.cloud.uploadFile({
      cloudPath,
      filePath: photoPath,
    });

    if (!uploadRes.fileID) throw new Error('上传失败');

    // 2b. 获取临时下载链接（⚠️ fileID 不能直接用于 AI 接口）
    let imageUrl = '';
    try {
      const tempRes = await wx.cloud.getTempFileURL({ fileList: [uploadRes.fileID] });
      imageUrl = tempRes.fileList[0]?.tempFileURL || '';
    } catch (e) {
      // fallback: 使用 fileID 作为备选
      imageUrl = uploadRes.fileID;
    }

    if (!imageUrl) throw new Error('获取图片链接失败');

    // 2c. 调用 AI 识别云函数
    const result = await api.callAIVision(this.data.patientId, imageUrl);
    
    // 2d. 展示结果
    this._handleAIResult(result);

  } catch (e) {
    console.error('[photo] Error:', e);
    this.setData({ loading: false, error: e.message || '识别失败，请重试' });
  }
}
```

### 关键注意事项

| 问题 | 说明 | 解决方案 |
|------|------|----------|
| `fileID` 不能直接用 | 云存储 `fileID` 是内部标识，AI 接口无法直接访问 | 必须通过 `wx.cloud.getTempFileURL()` 转为临时 HTTP URL |
| 临时 URL 有过期时间 | 默认 2 小时有效 | 拍照后尽快调用 AI，不要缓存临时 URL |
| 图片过大 | AI Vision 通常限制 5-20MB | 使用 `sizeType: ['compressed']` 压缩 |

## 二、云函数 AI Vision Handler 模板

### 2.1 下载图片 → Base64

```js
const https = require('https');
const http = require('http');

/**
 * 从 URL 下载图片并转 Base64
 */
function downloadAsBase64(urlString) {
  return new Promise((resolve, reject) => {
    const parsed = new URL(urlString);
    const mod = parsed.protocol === 'https:' ? https : http;

    const options = {
      hostname: parsed.hostname,
      port: parsed.port || (parsed.protocol === 'https:' ? 443 : 80),
      path: parsed.pathname + parsed.search,
      method: 'GET',
      timeout: 30000,
      headers: { Accept: 'image/*' },
    };

    const req = mod.request(options, (res) => {
      if (res.statusCode >= 400) {
        reject(Object.assign(new Error(`Download HTTP ${res.statusCode}`), { status: 502 }));
        return;
      }
      const chunks = [];
      res.on('data', c => chunks.push(c));
      res.on('end', () => {
        const buf = Buffer.concat(chunks);
        if (buf.length === 0) {
          reject(Object.assign(new Error('Empty image'), { status: 502 }));
          return;
        }
        if (buf.length > 10 * 1024 * 1024) {
          reject(Object.assign(new Error('Image too large (>10MB)'), { status: 413 }));
          return;
        }
        const contentType = res.headers['content-type'] || 'image/jpeg';
        resolve({ base64: buf.toString('base64'), contentType });
      });
    });

    req.on('error', e => reject(Object.assign(new Error(`Download: ${e.message}`), { status: 502 })));
    req.on('timeout', () => { req.destroy(); reject(Object.assign(new Error('Timeout'), { status: 504 })); });
    req.end();
  });
}
```

### 2.2 调用 AI Vision API

```js
/**
 * 调用 FastGPT / OpenAI 兼容的 Vision API
 */
function callVisionAPI(base64Image, contentType, systemPrompt) {
  return new Promise((resolve, reject) => {
    const base = AI_BASE_URL.replace(/\/$/, '') + '/';
    const apiUrl = new URL('./v1/chat/completions', base);

    const payload = JSON.stringify({
      model: 'gpt-4o',  // 或其他支持 vision 的模型
      messages: [
        {
          role: 'user',
          content: [
            { type: 'text', text: systemPrompt },
            {
              type: 'image_url',
              image_url: {
                url: `data:${contentType};base64,${base64Image}`,
              },
            },
          ],
        },
      ],
      stream: false,
      temperature: 0.3,      // OCR/提取用低温度
      max_tokens: 2000,
    });

    const options = {
      hostname: apiUrl.hostname,
      port: apiUrl.port || 443,
      path: apiUrl.pathname + apiUrl.search,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${AI_API_KEY}`,
      },
      timeout: 90000,
    };

    const mod = apiUrl.protocol === 'https:' ? https : http;
    const req = mod.request(options, (res) => {
      const chunks = [];
      res.on('data', c => chunks.push(c));
      res.on('end', () => {
        try {
          resolve(JSON.parse(Buffer.concat(chunks).toString()));
        } catch (e) {
          reject(Object.assign(new Error('Invalid AI response'), { status: 502 }));
        }
      });
    });

    req.on('error', e => reject(Object.assign(new Error(`AI error: ${e.message}`), { status: 502 })));
    req.on('timeout', () => { req.destroy(); reject(Object.assign(new Error('AI timeout'), { status: 504 })); });
    req.write(payload);
    req.end();
  });
}
```

### 2.3 提取 AI 回复文本

```js
function extractReplyText(aiResponse) {
  // OpenAI 兼容格式
  if (aiResponse.choices && aiResponse.choices[0]) {
    return aiResponse.choices[0].message?.content || '';
  }
  // FastGPT 格式
  if (aiResponse.content) return aiResponse.content;
  // 原始文本
  if (typeof aiResponse === 'string') return aiResponse;
  return '';
}
```

## 三、JSON 解析策略（三层 fallback）

```js
/**
 * 多层 fallback 提取结构化 JSON
 */

// 策略 1: 从 Markdown 代码块提取 JSON
function tryParseJSONBlock(text) {
  // 匹配 ```json ... ``` 或 ``` ... ```
  const blockRe = /```(?:json)?\s*([\s\S]*?)```/;
  const match = text.match(blockRe);
  if (match) {
    try { return JSON.parse(match[1].trim()); } catch (_) {}
  }
  // 直接尝试整个文本作为 JSON
  try { return JSON.parse(text.trim().replace(/^['"]|['"]$/g, '')); } catch (_) {}
  return null;
}

// 策略 2: 正则从自然语言中提取
function tryRegexFallback(text) {
  const result = [];
  const lines = text.split(/[\n\r]+/);
  for (const line of lines) {
    // 按具体场景定制正则
    const itemRe = /([\u4e00-\u9fa5\w\s]+)\s*[：:]*\s*.*?(\d+[.]?\d*)\s*(?:千卡|kcal).*?(\d+[.]?\d*)\s*g/gi;
    // ...
  }
  return result.length > 0 ? { items: result } : null;
}

// 策略 3: 解析失败 → 返回原文摘要
function tryRawFallback(text) {
  return {
    rawOnly: true,
    summary: text.slice(0, 1000),
    items: [],
  };
}
```

### 完整解析流程

```js
function parseAIResponse(rawText) {
  if (!rawText || rawText.trim().length === 0) {
    throw Object.assign(new Error('AI 未返回结果'), { status: 502 });
  }

  // 层 1: JSON 代码块
  let parsed = tryParseJSONBlock(rawText);
  
  // 层 2: 正则提取
  if (!parsed) parsed = tryRegexFallback(rawText);
  
  // 层 3: 原文返回
  if (!parsed) return tryRawFallback(rawText);
  
  return parsed;
}
```

## 四、专业 OCR 引擎模式（百度 OCR）

> 适用于印刷体文字识别场景。相比 AI Vision，OCR 更精确、成本更低，但不理解图片语义。

### 4.0 百度 OCR 接入流程

```js
// cloudbase/functions/api/handlers/food-ingredient.js

// 1. 图片下载 → Base64
const https = require('https');
function downloadAsBase64(url) { /* 同 AI Vision 模式 */ }

// 2. 获取 access_token（带缓存）
let cachedToken = null, tokenExpiry = 0;

async function getAccessToken() {
  if (cachedToken && Date.now() < tokenExpiry - 60000) return cachedToken;
  const url = `https://aip.baidubce.com/oauth/2.0/token?grant_type=client_credentials&client_id=${API_KEY}&client_secret=${SECRET_KEY}`;
  const data = await httpGetJSON(url);
  cachedToken = data.access_token;
  tokenExpiry = Date.now() + (data.expires_in || 2592000) * 1000;
  return cachedToken;
}

// 3. 调用 OCR 高精度接口
async function callBaiduOcr(imageBase64) {
  const token = await getAccessToken();
  const url = `https://aip.baidubce.com/rest/2.0/ocr/v1/accurate_basic?access_token=${token}`;
  const body = new URLSearchParams({ image: imageBase64, detect_direction: 'true', paragraph: 'true' });
  // POST 百度 OCR API...
  return { words_result: [{ words: '识别文本行' }] };
}

// 4. 解析 OCR 文字 → 营养数据
function parseNutritionFromOcr(wordsResult) {
  const fullText = wordsResult.map(w => w.words).join('\n');
  // 正则匹配营养成分表：能量、蛋白质、脂肪、碳水、钠
  return { name: '', kcal: 0, protein: 0, fat: 0, carbs: 0, sodium: 0 };
}
```

### 4.0.1 营养标签解析策略

中国食品营养标签固定列顺序：项目 | 每100g | NRV%

```js
// 能量 (优先匹配 kcal，其次 kJ÷4.184)
const kcalMatch = fullText.match(/(?:能量|热量)[：:\s]*[\d,.]+(?:kJ|kj)[/／\s]*([\d,.]+)\s*(?:kcal|千卡)/i);

// 蛋白质 g/100g
const proteinMatch = fullText.match(/蛋白质[：:\s]*([\d,.]+)\s*(?:g|克)/i);

// 钠 mg/100g
const sodiumMatch = fullText.match(/钠[：:\s]*([\d,.]+)\s*(?:mg|毫克)/i);

// 食品名称：取前三行不含数字的短文字
// 配料表：取"配料："或"配料表："后的全部内容
```

### 4.0.2 与 AI Vision 的关键差异

| 对比项 | FastGPT RAG+VLLM | 百度 OCR |
|--------|------------------|----------|
| 角色定位 | 菜品/食物识别（主力）+ 配料表 fallback | 配料表专用（主力） |
| 输出 | 自然语言 JSON（需解析） | 结构化文字行 |
| 数字精准度 | 可能编造/Hallucination | 精确 OCR 提取 |
| 速度 | 慢（需 AI 推理） | **快**（纯文字提取，毫秒级） |
| 理解能力 | 能理解"这是红烧肉" | 只能识别文字 |
| 图像限制 | 5-20MB | 4MB |
| 免费额度 | 无/极少 | 1000次/日（标准版） |
| Token 缓存 | 无需 | access_token 30天缓存 |

### 4.0.3 配料表识别 fallback 链

```
百度 OCR (主力，速度快)
  ├── 成功 → 正则解析 → 返回结构化营养数据
  └── 失败/空结果/低置信度
       └── FastGPT RAG + VLLM (fallback 兜底)
            └── AI 视觉识别标签内容 → 返回结构化数据
```

## 五、Prompt 设计原则

### 5.1 通用模板

```
你是一名 [角色描述]。请从 [输入类型] 中提取 [目标信息]。

严格按照以下 JSON 格式回复（只返回 JSON，不要包含任何其他文字）：

{
  "field1": "值1",
  "field2": 数字,
  "items": [
    {
      "name": "条目名",
      "value": 数字,
      "confidence": "high/medium/low"
    }
  ],
  "notes": "简要说明（不超过50字）"
}

注意事项：
- 如果无法识别，返回空的 items 数组和说明原因。
- [其他场景特定约束]
- 只返回 JSON，不要加任何解释、问候语或 Markdown 标记。
```

#### 食物识别（拍照识餐）

#### 食物识别（拍照识餐）

```
你是一名专业的营养师助手。请识别照片中的食物种类并估计营养数据。

JSON 格式：
{
  "foods": [
    {
      "name": "食物名称",
      "kcal": 数字,
      "protein_g": 数字,
      "carbs_g": 数字,
      "fat_g": 数字,
      "portion": "份量描述（如 1碗、约300g）",
      "confidence": "high/medium/low"
    }
  ],
  "notes": "估计依据和不确定之处（不超过50字）"
}

注意事项：
- 营养数据以常见中国膳食数据库为参考估算
- 照片模糊无法判断时，confidence 设为 low
- 只返回 JSON
```

#### 配料表识别（FastGPT fallback 兜底）

> ⚠️ **已废弃作为主力路径**。百度 OCR 是配料表识别的主通道（速度快、精度高）。
> 此 Prompt 仅用于百度 OCR 失败时的 **fallback 兜底**。

```
你是营养分析助手。请从食品包装照片中提取营养信息。

JSON 格式：
{
  "name": "食品名称",
  "kcal": 数字（每100g热量 kcal）,
  "protein": 数字（蛋白质 g/100g）,
  "fat": 数字（脂肪 g/100g）,
  "carbs": 数字（碳水化合物 g/100g）,
  "ingredients": "主要配料列表"
}

注意事项：
- 如果包装上标注的是"每份"数据，请注明份量
- 如果照片模糊无法看清数字，填 0 并在 ingredients 中说明
- 只返回 JSON
```

### 4.3 Prompt 设计清单

| 原则 | 说明 |
|------|------|
| 🎯 明确角色 | 开头定义 AI 角色（营养师/数据分析师/客服） |
| 📐 指定输出格式 | 提供完整的 JSON schema，要求只返回 JSON |
| 🔒 边界约束 | 明确无法识别时的行为 |
| 🌡️ 温度控制 | OCR/提取用 0.1-0.3，创意分析用 0.7-0.9 |
| 📏 长度限制 | notes/说明控制在 50-200 字，避免废话 |

## 五、AI 回复格式兼容

不同 AI 服务返回格式各异，需要统一兼容：

```js
function extractContentFromAnyFormat(result) {
  return result.content
    || result.reply
    || result.raw
    || result.data?.content
    || result.data?.reply
    || result.choices?.[0]?.message?.content
    || result.choices?.[0]?.text
    || result.output
    || JSON.stringify(result);  // 兜底
}
```

## 六、完整 Handler 示例

```js
// cloudbase/functions/api/handlers/photo-recognize.js

async function recognizePhoto(ctx) {
  const { imageUrl } = ctx.body || {};

  if (!imageUrl) throw Object.assign(new Error('缺少 imageUrl'), { status: 400 });
  if (!AI_API_KEY) throw Object.assign(new Error('AI 服务未配置'), { status: 503 });

  // 1. 下载图片
  console.log('[recognize] Downloading:', imageUrl.slice(0, 100));
  const { base64, contentType } = await downloadAsBase64(imageUrl);

  // 2. 调用 AI
  console.log('[recognize] Calling AI...');
  const aiResp = await callVisionAPI(base64, contentType, SYSTEM_PROMPT);
  const rawReply = extractReplyText(aiResp);

  if (!rawReply) throw Object.assign(new Error('AI 未返回结果'), { status: 502 });

  // 3. 多层解析
  let parsed = tryParseJSONBlock(rawReply);
  if (!parsed) parsed = tryRegexFallback(rawReply);
  if (!parsed) return { rawOnly: true, summary: rawReply.slice(0, 1000), items: [] };

  // 4. 格式化和校验
  const items = (parsed.items || parsed.foods || []).map(normalizeItem);
  const totals = calculateTotals(items);

  return { items, totals, aiNotes: parsed.notes || '', rawSummary: rawReply.slice(0, 500) };
}

module.exports = { recognizePhoto };
```

## 七、错误处理与用户体验

| 状态 | 处理方式 |
|------|----------|
| 拍照取消 | `errMsg.includes('cancel')` → 静默忽略 |
| 云存储上传失败 | 提示用户重试，建议切换网络 |
| 图片下载超时 | 提示「图片加载超时，请换一张较小的照片」 |
| AI 无响应 | 提示「AI 识别服务繁忙，请稍后重试」 |
| AI 理解不了 | 返回 rawOnly + 原文，前端展示「AI 无法识别，请手动输入」 |
| JSON 解析失败 | 保留原文给用户参考，不作为强制结构化数据存储 |

## 八、环境变量

```bash
# .env.local（仅服务端）
FASTGPT_BASE_URL=https://your-fastgpt-instance.com/api
FASTGPT_API_KEY=sk-xxxxxxxxxxxxxxxx
```

## 九、实战案例

| 场景 | 技术路线 | 优先级 | 实现文件 |
|------|----------|--------|----------|
| 拍照识餐（菜品食物） | FastGPT RAG+VLLM | 主力 | `cloudbase/functions/api/handlers/food-recognize.js` |
| 配料表 OCR | 百度 OCR → FastGPT fallback | 主+兜底 | `cloudbase/functions/api/handlers/food-ingredient.js` |
| 配料表 FastGPT（旧版） | 纯 FastGPT Vision | ❌ 已废弃 | `apps/miniprogram/pages/index/index.js` |
