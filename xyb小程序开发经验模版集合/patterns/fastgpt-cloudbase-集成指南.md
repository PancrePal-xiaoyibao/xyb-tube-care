# FastGPT + CloudBase 云函数集成开发指南

> 适用场景：微信小程序通过 CloudBase 云函数代理调用 FastGPT 文本对话与图片分析 API，图片通过 CloudBase 云存储上传并获取临时链接。

---

## 一、整体架构

```
微信小程序客户端
  │
  ├─ 文本对话 ─────────────────────────────────────┐
  │  wx.cloud.callFunction('api', {                 │
  │    path: '/patients/:id/chat',                  │
  │    body: { messages [...] }                     │
  │  })                                             │
  │                                                 ▼
  │                                     CloudBase 云函数 (api)
  │                                       │
  │                                       ├─ POST /chat
  │                                       │  ai-chat.js
  │                                       │  https.request → FastGPT
  │                                       │  /v1/chat/completions
  │                                       │
  │                                       └─ POST /chat-image
  │                                          ai-chat-image.js
  │                                          下载图片 → base64
  │                                          https.request → FastGPT Vision
  │
  │
  ├─ 图片上传 ──────────────────────────────────────┐
  │  wx.chooseMedia() → tempFilePath                 │
  │  wx.cloud.uploadFile({ cloudPath, filePath })     │
  │  wx.cloud.getTempFileURL({ fileList: [fileID] })  │
  │  → imageUrl (临时链接，传给云函数)               │
  │
  └─ 完整链路
     客户端：选择 → 上传COS → 获取URL → 传给云函数
     云函数：接收URL → 下载图片 → base64 → FastGPT Vision
```

---

## 二、CloudBase 云存储：图片上传与获取链接

### 2.1 初始化

在 `app.js` 中初始化 CloudBase（仅需一次）：

```js
// app.js
App({
  onLaunch() {
    wx.cloud.init({
      env: 'cloud1-d7gruhyat6662e416',  // 你的 CloudBase 环境 ID
      traceUser: true,
    });
  }
});
```

### 2.2 小程序端上传图片 + 获取临时链接

```js
// 页面中的 chooseImage 方法
async chooseImage() {
  try {
    // 1. 选择图片（相册或拍照）
    const mediaRes = await wx.chooseMedia({
      count: 1,
      mediaType: ['image'],
      sourceType: ['album', 'camera'],
      sizeType: ['compressed'],       // 建议压缩以节省带宽
    });
    const tempFilePath = mediaRes.tempFiles[0].tempFilePath;

    // 2. 上传到 CloudBase 云存储
    const cloudPath = `chat-images/${Date.now()}_${Math.random().toString(36).slice(2, 8)}.jpg`;
    const uploadRes = await wx.cloud.uploadFile({
      cloudPath,                     // 云端路径（相对于存储根目录）
      filePath: tempFilePath,        // 小程序本地临时路径
    });
    // uploadRes.fileID → "cloud://cloud1-xxx.636c-cloud1-xxx/chat-images/xxx.jpg"

    // 3. 获取临时访问链接（有效期约 2 小时）
    const urlRes = await wx.cloud.getTempFileURL({
      fileList: [uploadRes.fileID],
    });
    const imageUrl = urlRes.fileList[0].tempFileURL;
    // imageUrl → "https://636c-cloud1-xxx.tcb.qcloud.la/chat-images/xxx.jpg?sign=xxx"

    if (!imageUrl) throw new Error('获取临时链接失败');

    // 4. 传给云函数进行图片分析
    const result = await api.sendChatImageMessage(patientId, messages, imageUrl);

  } catch (err) {
    if (err.errMsg && err.errMsg.includes('cancel')) return; // 用户取消
    wx.showToast({ title: '图片上传失败，请重试', icon: 'none' });
  }
}
```

### 2.3 关键 API 说明

| API | 用途 | 关键参数 | 返回 |
|-----|------|----------|------|
| `wx.chooseMedia` | 选择图片/视频 | `count`, `mediaType`, `sourceType`, `sizeType` | `{ tempFiles: [{ tempFilePath }] }` |
| `wx.cloud.uploadFile` | 上传到云存储 | `cloudPath`（云端路径）, `filePath`（本地路径） | `{ fileID }`（cloud:// 格式） |
| `wx.cloud.getTempFileURL` | 获取临时外网链接 | `fileList`（fileID 数组） | `{ fileList: [{ tempFileURL }] }` |

### 2.4 存储桶信息（本项目参考）

| 项目 | 值 |
|------|-----|
| 环境 ID | `cloud1-d7gruhyat6662e416` |
| 存储桶名称 | `636c-cloud1-d7gruhyat6662e416-1460563127` |
| 地域 | 上海（ap-shanghai） |
| 权限 | PRIVATE（推荐，通过临时链接访问） |

**提示**：不需要公开存储桶。使用 `getTempFileURL` 获取带签名的临时链接传给云函数即可，云函数内部下载后转 base64 发送给 FastGPT。

---

## 三、云函数：文本对话（FastGPT RAG）

### 3.1 云函数配置（必须）

| 配置项 | 推荐值 | 说明 |
|--------|--------|------|
| **Timeout** | **60s** | FastGPT RAG 检索通常 20-35s，低于 15s 必然超时 |
| **Memory** | **512MB** | 处理较多消息历史时需要更多内存 |
| **Runtime** | Node.js 16/18 | 标准 Node.js 即可 |
| **envVariables** | 见 6.1 | **必须**：FASTGPT_API_KEY 等密钥，缺失会导致请求直接 503 |

> **踩坑记录**：默认 15s timeout 导致"你是谁"能过、专业问题全部超时。必须提升到 60s 以上。
>
> **致命坑（线上真实事故）**：云函数目录**缺少 `config.json`** 时，CloudBase 使用**默认 3 秒超时** + **空环境变量**，结果所有 AI 请求都被云函数平台在 3s 内强制杀掉、且 `FASTGPT_API_KEY` 为 undefined 直接返回 503。手机端表现就是"AI 永远不回复"。必须创建 `config.json` 并**重新部署云函数**才能生效。

### 3.2 云函数代码（ai-chat.js）

```js
// cloudbase/functions/api/handlers/ai-chat.js
const https = require('https');
const url = require('url');

const FASTGPT_BASE_URL = process.env.FASTGPT_BASE_URL || 'https://admin.xiaoyibao.com.cn/api';
const FASTGPT_API_KEY = process.env.FASTGPT_API_KEY || '';

/**
 * POST /patients/:id/chat
 * 发送消息到 FastGPT RAG，返回 AI 回答
 */
async function chat(ctx) {
  const { body, params } = ctx;
  const messages = body?.messages || [];
  const patientId = params?.patientId || body?.patientId || '';

  if (!messages.length) return { status: 400, error: 'messages array is required' };
  if (!patientId) return { status: 400, error: 'patientId is required' };
  if (!FASTGPT_API_KEY) return { status: 503, error: 'FastGPT API key not configured' };

  try {
    console.log('[ai-chat] Starting for patient:', patientId, 'messages:', messages.length);
    const startTime = Date.now();

    const result = await callFastGPT(patientId, messages);

    console.log(`[ai-chat] Response in ${Date.now() - startTime}ms, content: ${(result.content || '').length} chars`);
    return {
      reply: result.content || '',
      sources: result.sources || [],
      model: result.model || 'fastgpt',
      usage: result.usage || null,
    };
  } catch (err) {
    console.error('[ai-chat] Error:', err.message);
    return {
      reply: '抱歉，AI 服务暂时不可用，请稍后重试。如果问题紧急，建议直接联系医生或营养师。',
      sources: [],
      model: 'fallback',
      error: err.message,
    };
  }
}

function callFastGPT(patientId, messages) {
  return new Promise((resolve, reject) => {
    const apiUrl = new url.URL('./v1/chat/completions', FASTGPT_BASE_URL.replace(/\/$/, '') + '/');

    const payload = JSON.stringify({
      model: 'gpt-3.5-turbo',        // FastGPT 兼容 OpenAI 格式
      messages,
      user: String(patientId),        // 用于 FastGPT 会话记忆关联
      stream: false,                  // 非流式（小程序端不支持 SSE）
      temperature: 0.7,
      max_tokens: 1500,
    });

    const bodySize = Buffer.byteLength(payload);
    console.log(`[ai-chat] Payload: ${(bodySize / 1024).toFixed(1)}KB`);

    const req = https.request({
      hostname: apiUrl.hostname,
      port: 443,
      path: apiUrl.pathname + apiUrl.search,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${FASTGPT_API_KEY}`,
        'Content-Length': bodySize,
      },
      timeout: 60000,                // ⚠️ 必须 60s，FastGPT RAG 检索需要时间
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        console.log(`[ai-chat] HTTP ${res.statusCode}, response: ${data.length}B`);

        if (res.statusCode >= 500) {
          reject(new Error(`FastGPT server error ${res.statusCode}`));
          return;
        }

        const json = JSON.parse(data);
        if (res.statusCode >= 400) {
          reject(new Error(`API error ${res.statusCode}: ${json.error?.message || data.slice(0, 200)}`));
          return;
        }

        const content = json.choices?.[0]?.message?.content || '';
        if (!content) {
          console.warn('[ai-chat] Empty content, choices:', JSON.stringify(json.choices).slice(0, 200));
        }

        resolve({
          content,
          sources: (json.metadata?.sources || []).map(s => ({
            name: s.name || s.title || '知识库',
            text: s.content || s.text || '',
            updatedAt: s.updatedAt || null,
          })),
          model: json.model || 'fastgpt',
          usage: json.usage || null,
        });
      });
    });

    req.on('error', (e) => {
      console.error('[ai-chat] Network error:', e.message);
      reject(new Error(`Connection failed: ${e.message}`));
    });

    req.on('timeout', () => {
      req.destroy();
      console.error('[ai-chat] Timeout after 60s');
      reject(new Error('Request timeout (60s)'));
    });

    req.write(payload);
    req.end();
  });
}

module.exports = { chat };
```

### 3.3 客户端调用

```js
// services/api.js — 统一通过 wx.cloud.callFunction 调用
function sendChatMessage(patientId, messages) {
  return callApi(`/patients/${patientId}/chat`, 'POST', { messages });
}

// 基础封装（推荐统一使用）
function callApi(path, method = 'GET', body = null) {
  return new Promise((resolve, reject) => {
    wx.cloud.callFunction({
      name: 'api',
      data: { path, method, body },
      success(res) {
        if (res.result.status >= 200 && res.result.status < 300) {
          resolve(res.result.data);
        } else {
          reject(new Error(res.result.error || `API error ${res.result.status}`));
        }
      },
      fail(err) {
        reject(new Error(err.errMsg || '云函数调用失败'));
      },
    });
  });
}
```

### 3.4 消息格式

```json
{
  "model": "gpt-3.5-turbo",
  "messages": [
    { "role": "user", "content": "胰腺术后可以吃海鲜吗？" }
  ],
  "user": "patient-123",     // FastGPT 用此字段关联会话记忆
  "stream": false,
  "temperature": 0.7,
  "max_tokens": 1500
}
```

### 3.5 响应格式

```json
{
  "choices": [{
    "message": {
      "content": "胰腺术后患者可以适量吃海鲜..."
    }
  }],
  "metadata": {
    "sources": [{
      "name": "营养知识库",
      "content": "..." ,
      "updatedAt": "2026-07-01"
    }]
  },
  "model": "gpt-3.5-turbo",
  "usage": { "prompt_tokens": 120, "completion_tokens": 350 }
}
```

---

## 四、云函数：图片分析（FastGPT Vision）

### 4.1 云函数代码（ai-chat-image.js）

```js
const https = require('https');
const http = require('http');
const url = require('url');

const FASTGPT_BASE_URL = process.env.FASTGPT_BASE_URL || 'https://admin.xiaoyibao.com.cn/api';
const FASTGPT_API_KEY = process.env.FASTGPT_API_KEY || '';

/**
 * POST /patients/:patientId/chat-image
 * 图片解读 — 云函数下载图片 → base64 内联 → FastGPT Vision（无需公开 URL）
 *
 * Request Body:
 * {
 *   messages: [{ role: 'user', content: '请分析这张图片' }],
 *   imageUrl: 'https://xxx.tcb.qcloud.la/chat-images/xxx.jpg?sign=xxx'
 * }
 */
async function chatImage(ctx) {
  const { body } = ctx;
  const imageUrl = body?.imageUrl || '';
  const messages = body?.messages || [];
  const patientId = ctx.params?.patientId || body?.patientId || '';

  if (!imageUrl) return { status: 400, error: 'imageUrl is required' };
  if (!messages.length) return { status: 400, error: 'messages array is required' };
  if (!patientId) return { status: 400, error: 'patientId is required' };
  if (!FASTGPT_API_KEY) return { status: 503, error: 'FastGPT API key not configured' };

  try {
    // 步骤 1：从临时签名 URL 下载图片
    const imageBase64 = await downloadImageAsBase64(imageUrl);

    // 步骤 2：构建 Vision 消息格式
    const visionMessages = buildVisionMessages(messages, imageBase64);

    // 步骤 3：调用 FastGPT
    const result = await callFastGPTVision(patientId, visionMessages);
    return result;
  } catch (err) {
    console.error('[ai-chat-image] Error:', err.message);
    if (err.status) return { status: err.status, error: err.message };
    return { status: 502, error: 'Image analysis service unavailable' };
  }
}

/**
 * 下载远程图片 → data URI base64
 */
function downloadImageAsBase64(imageUrl) {
  return new Promise((resolve, reject) => {
    const parsed = url.parse(imageUrl);
    const client = parsed.protocol === 'https:' ? https : http;

    const req = client.request({
      hostname: parsed.hostname,
      port: parsed.port,
      path: parsed.path,
      method: 'GET',
      timeout: 30000,         // 图片下载 30s 超时
      headers: { Accept: 'image/*' },
    }, (res) => {
      if (res.statusCode >= 400) {
        reject(Object.assign(new Error(`Download failed: HTTP ${res.statusCode}`), { status: 502 }));
        return;
      }

      const contentType = res.headers['content-type'] || 'image/jpeg';
      const chunks = [];
      res.on('data', (chunk) => chunks.push(chunk));
      res.on('end', () => {
        const buffer = Buffer.concat(chunks);
        if (buffer.length === 0) {
          reject(Object.assign(new Error('Downloaded image is empty'), { status: 502 }));
          return;
        }
        if (buffer.length > 10 * 1024 * 1024) {  // 限制 10MB
          reject(Object.assign(new Error('Image too large (>10MB)'), { status: 413 }));
          return;
        }
        const base64 = buffer.toString('base64');
        const dataUri = `data:${contentType};base64,${base64}`;
        console.log(`[ai-chat-image] Downloaded: ${buffer.length}B, type: ${contentType}`);
        resolve(dataUri);
      });
    });

    req.on('error', (e) => reject(Object.assign(new Error(`Download error: ${e.message}`), { status: 502 })));
    req.on('timeout', () => {
      req.destroy();
      reject(Object.assign(new Error('Image download timeout (30s)'), { status: 504 }));
    });
    req.end();
  });
}

/**
 * 构建 Vision 格式消息
 * - 历史消息保持纯文本
 * - 最后一条用户消息：content → [{ type: 'text', text }, { type: 'image_url', image_url: { url: dataUri } }]
 */
function buildVisionMessages(messages, imageBase64) {
  const result = [];
  for (let i = 0; i < messages.length; i++) {
    const m = messages[i];
    if (i === messages.length - 1 && m.role === 'user') {
      const text = typeof m.content === 'string' ? m.content : m.content?.[0]?.text || '请分析这张图片';
      result.push({
        role: 'user',
        content: [
          { type: 'text', text },
          { type: 'image_url', image_url: { url: imageBase64 } },  // data URI 内联
        ],
      });
    } else {
      result.push({ role: m.role, content: m.content });
    }
  }
  return result;
}

/**
 * 调用 FastGPT Vision
 */
function callFastGPTVision(patientId, messages) {
  return new Promise((resolve, reject) => {
    const apiUrl = new url.URL('./v1/chat/completions', FASTGPT_BASE_URL.replace(/\/$/, '') + '/');

    const payload = JSON.stringify({
      model: 'gpt-3.5-turbo',
      messages,
      user: String(patientId),
      stream: false,
      temperature: 0.7,
      max_tokens: 2000,          // 图片分析通常需要更多 tokens
    });

    console.log(`[ai-chat-image] Payload: ${(Buffer.byteLength(payload) / 1024).toFixed(1)}KB`);

    const req = https.request({
      hostname: apiUrl.hostname,
      port: 443,
      path: apiUrl.pathname + apiUrl.search,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${FASTGPT_API_KEY}`,
      },
      timeout: 90000,            // 图片分析允许 90s
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        const json = JSON.parse(data);
        if (json.choices?.[0]?.message?.content) {
          resolve({ reply: json.choices[0].message.content, model: json.model || null });
        } else {
          reject(Object.assign(
            new Error(json.error?.message || 'Empty vision response'),
            { status: 502 }
          ));
        }
      });
    });

    req.on('error', (e) => reject(Object.assign(new Error(e.message), { status: 502 })));
    req.on('timeout', () => {
      req.destroy();
      reject(Object.assign(new Error('Vision timeout (90s)'), { status: 504 }));
    });

    req.write(payload);
    req.end();
  });
}

module.exports = { chatImage };
```

### 4.2 客户端调用

```js
// services/api.js
function sendChatImageMessage(patientId, messages, imageUrl) {
  return callApi(`/patients/${patientId}/chat-image`, 'POST', {
    messages,
    imageUrl,     // getTempFileURL 获取的临时链接
    patientId,
  });
}

// 页面中使用
async _callImageAI(userText, imageUrl) {
  this.setData({ typing: true });

  // 3s 后还未返回 → 显示"正在分析"提示
  const thinkingTimer = setTimeout(() => {
    if (this.data.typing) {
      // 添加临时 thinking 消息
      this.setData({
        messages: [...msgs, { id: Date.now(), role: 'bot', text: '🔍 正在分析图片内容...', isThinking: true }],
      });
    }
  }, 3000);

  try {
    const result = await api.sendChatImageMessage(patientId, apiMessages, imageUrl);
    clearTimeout(thinkingTimer);

    // 移除 thinking 消息，添加真实回复
    const msgs = this.data.messages.filter(m => !m.isThinking);
    msgs.push({ id: ++this.data.msgCounter, role: 'bot', text: result.reply });
    this.setData({ typing: false, messages: msgs });
  } catch (err) {
    clearTimeout(thinkingTimer);
    // 错误降级
    const msgs = this.data.messages.filter(m => !m.isThinking);
    msgs.push({
      id: ++this.data.msgCounter,
      role: 'bot',
      text: '抱歉，图片分析服务暂不可用，请稍后重试。如果问题紧急，建议直接联系医生或营养师。',
    });
    this.setData({ typing: false, messages: msgs });
  }
}
```

### 4.3 Vision API 消息格式

```json
{
  "model": "gpt-3.5-turbo",
  "messages": [
    {
      "role": "user",
      "content": [
        { "type": "text", "text": "请描述这张图片里是什么" },
        {
          "type": "image_url",
          "image_url": { "url": "data:image/jpeg;base64,/9j/4AAQ..." }
        }
      ]
    }
  ],
  "max_tokens": 2000
}
```

> **关键点**：图片通过 `data:` URI 内联，不依赖图片 URL 可公开访问。这样即使存储桶为 PRIVATE 也可以使用。

---

## 五、完整数据流（图片识别端到端）

```
┌──────────────────────────────────────────────────────────┐
│                    小程序客户端                          │
│                                                          │
│  wx.chooseMedia({ count: 1, mediaType: ['image'] })      │
│       ↓ tempFilePath                                     │
│  wx.cloud.uploadFile({                                   │
│    cloudPath: 'chat-images/1743000123_abc.jpg',          │
│    filePath: tempFilePath                                │
│  })                                                      │
│       ↓ fileID = "cloud://xxx.jpg"                       │
│  wx.cloud.getTempFileURL({ fileList: [fileID] })         │
│       ↓ tempFileURL = "https://xxx.tcb.qcloud.la/.."     │
│  wx.cloud.callFunction({                                 │
│    name: 'api',                                          │
│    data: {                                               │
│      path: '/patients/p1/chat-image',                    │
│      body: { messages: [...], imageUrl: tempFileURL }    │
│    }                                                     │
│  })                                                      │
│                                                          │
└──────────────────────┬───────────────────────────────────┘
                       │
            ┌──────────▼──────────┐
            │  CloudBase 云函数   │
            │  (api)              │
            │                     │
            │  1. 接收 imageUrl   │
            │  2. https.get(URL)  │
            │     → Buffer (图片) │
            │  3. → base64        │
            │     → data:image/jpeg;base64,... │
            │  4. 构建 Vision msg │
            │  5. → FastGPT       │
            │  6. ← AI 回复       │
            └──────────┬──────────┘
                       │
            ┌──────────▼──────────┐
            │      FastGPT        │
            │  /v1/chat/completions│
            │  (Vision + RAG)     │
            └─────────────────────┘
```

---

## 六、关键配置速查

### 6.1 云函数配置（config.json 完整模板）

`config.json` 必须放在云函数根目录（`cloudbase/functions/api/config.json`），**三个字段缺一不可**：

```json
{
  "timeout": 60,
  "memorySize": 512,
  "runtime": "Nodejs18.15",
  "envVariables": {
    "FASTGPT_BASE_URL": "https://admin.xiaoyibao.com.cn/api",
    "FASTGPT_API_KEY": "openapi-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "NODE_ENV": "production",
    "MOCK_DATA_ENABLED": "false"
  }
}
```

| 字段 | 必须 | 说明 |
|------|------|------|
| `timeout` | ✅ | 云函数**平台侧**执行上限（秒）。默认仅 **3 秒**，AI 必然超时，**必须 ≥ 60** |
| `memorySize` | ✅ | 内存（MB），图片 base64 + 大消息历史需要 **512** |
| `runtime` | ✅ | Node.js 版本，建议 `Nodejs18.15`（或 16.13） |
| `envVariables` | ✅ | **最关键**：云函数运行时的环境变量。`FASTGPT_API_KEY` 必须从这里注入，否则 `process.env.FASTGPT_API_KEY` 为 undefined，所有请求返回 503 |

> ⚠️ **`envVariables` 是新手最常漏的字段**：代码里写 `process.env.FASTGPT_API_KEY` 只是"读取"，真正的值必须靠 `config.json`（或 CloudBase 控制台）注入。没有它，本地/控制台测试可能碰巧有值，但线上部署后为空。

**部署方式（任选其一）**：

```bash
# 方式 A：CloudBase CLI 部署整个函数（config.json 随之生效）
npx tcb fn deploy api --envId cloud1-d7gruhyat6662e416

# 方式 B：CloudBase 控制台
#   函数管理 → 选择 api → 点击「更新代码」→ 上传含 config.json 的函数目录
#   或 函数配置页 手动设置 超时=60s / 内存=512MB / 环境变量

# 方式 C：云 API（仅更新配置，不重新上传代码）
POST /UpdateFunctionConfiguration
{
  "EnvId": "cloud1-d7gruhyat6662e416",
  "FunctionName": "api",
  "Timeout": 60,
  "MemorySize": 512,
  "Environment": { "Variables": [{ "Key": "FASTGPT_API_KEY", "Value": "openapi-xxx" }] }
}
```

> **部署后必须验证**：在 CloudBase 控制台 → 云函数 `api` → 「函数配置」确认：超时=60s、内存=512MB、环境变量 `FASTGPT_API_KEY` 存在。三者缺一都会在真机表现为"AI 不回复"。

### 6.2 超时设置三层对比

| 层级 | 配置位置 | 推荐值 | 说明 |
|------|---------|--------|------|
| 云函数执行 | CloudBase 控制台/API | **60s** | 总执行时间上限，最关键 |
| HTTP 请求（文本） | `ai-chat.js` timeout | **60s** | https.request 超时 |
| HTTP 请求（图片） | `ai-chat-image.js` timeout | **90s** | 图片下载 + Vision 需要更久 |
| 图片下载 | `downloadImageAsBase64` timeout | **30s** | 单独下载超时 |
| 客户端等待 | 微信小程序 | 不限（系统默认） | 通过 thinking 动画避免卡死感 |

> **踩坑教训**：云函数平台超时是关键闸门。两种情况都会超时：
> 1. `config.json` 存在但 `timeout` 设太低（如 15s < 实际耗时 25s）→ 直接杀进程；
> 2. **`config.json` 完全缺失** → CloudBase 用**默认 3 秒**，AI 必然超时且 `FASTGPT_API_KEY` 为空。
> 代码里 `https.request` 设 60s 也没用——云函数平台先到上限直接杀进程。必须从 `config.json` / 控制台/API 提升。

### 6.3 环境变量

```bash
# .env.local（仅服务端，不进入小程序包）
FASTGPT_BASE_URL=https://admin.xiaoyibao.com.cn/api
FASTGPT_API_KEY=sk-xxxxxxxxxxxxxxxx

# 小程序端可读（publishable key，role=anon）
VITE_CLOUDBASE_ENV_ID=cloud1-d7gruhyat6662e416
```

---

## 七、故障排查与最佳实践

### 7.1 常见问题

| 问题 | 症状 | 根因 | 解法 |
|------|------|------|------|
| 简单问题正常、复杂问题空回复 | "你是谁"正常，专业问题无回复 | 云函数 timeout 15s < 实际耗时 25s | 提升云函数 timeout 到 60s+ |
| **手机端永久不回复、无任何报错** | 发消息后一直转圈或秒回"服务不可用" | **云函数缺失 `config.json`**：默认 3s 超时 + 空环境变量（FASTGPT_API_KEY 为 undefined） | **创建 `config.json`（timeout=60 / memorySize=512 / envVariables.FASTGPT_API_KEY），重新部署后在控制台确认三项配置生效** |
| 所有请求秒回 503 `FastGPT API key not configured` | 服务端日志打印该错误 | `envVariables` 未注入云函数运行时 | `config.json` 加 `envVariables.FASTGPT_API_KEY`，或控制台手动配置环境变量 |
| 图片上传失败 | chooseMedia 无反应 | 未在 app.json 配置 `wx.cloud.init` | 在 app.js onLaunch 中 init |
| getTempFileURL 返回空 | tempFileURL 为空 | 存储桶权限问题 | 检查云存储权限配置 |
| 图片分析超时 | 等了很久然后报 timeout | Vision 处理大图慢 | 限制图片 ≤ 10MB，前端压缩 |
| 图片内容被拒答 | FastGPT 回复"I'm a nutrition assistant" | FastGPT 工作流安全策略 | 提示词聚焦营养/健康领域 |
| 部署后 config.json 修改不生效 | 改了 timeout 仍超时 | 只改文件未重新部署云函数 | 改完 `config.json` 必须重新 `tcb fn deploy` 或控制台"更新代码" |

### 7.2 最佳实践清单

```
□ 系统提示词由 FastGPT 工作流管理，不硬编码在云函数中
□ FASTGPT_API_KEY 仅存在环境变量中，不进入代码仓库和小程序包
□ 云函数 timeout ≥ 60s（FastGPT RAG 检索耗时）
□ 图片通过 data URI 内联，不依赖公开 URL
□ 图片上传后立即获取临时链接，链接有效期约 2 小时
□ 客户端加 3s thinking 动画，避免用户感觉卡死
□ 错误降级展示人文关怀文案，不吐技术栈错误
□ 图片压缩选 sizeType: 'compressed' 节省带宽
□ 日志完整记录请求参数、耗时、响应大小、错误原因
□ FastGPT 的 user 字段用 patientId，关联会话记忆
```

### 7.3 降级文案模板

```js
// 网络/超时错误
'抱歉，AI 服务暂时不可用，请稍后重试。如果问题紧急，建议直接联系医生或营养师。'

// 空回复
'抱歉，暂时没能获取到回答，请稍后重试。'

// 图片分析错误
'抱歉，图片分析服务暂不可用，请稍后重试。如果问题紧急，建议直接联系医生或营养师。'
```

---

## 八、相关文件索引

| 文件 | 说明 |
|------|------|
| `apps/miniprogram/pages/ai-chat/index.js` | 小程序 AI 对话页面（文本+图片） |
| `apps/miniprogram/services/api.js` | 客户端 API 封装（callApi → 云函数） |
| `cloudbase/functions/api/handlers/ai-chat.js` | 云函数文本对话处理 |
| `cloudbase/functions/api/handlers/ai-chat-image.js` | 云函数图片分析处理 |
| `cloudbase/functions/api/index.js` | 云函数路由入口 |
| `.env.local` | 环境变量（FASTGPT_API_KEY 等） |

---

> **版本**：v1.0 | **适用平台**：微信小程序 + CloudBase | **后端**：CloudBase 云函数 (Node.js) | **AI**：FastGPT (OpenAI 兼容格式)
