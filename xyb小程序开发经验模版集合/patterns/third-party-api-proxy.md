# 第三方API云函数代理模式

> **可复用模式** · 适用于所有需要通过云函数安全代理调用外部 API 的场景
> **关键词**: 密钥安全、API代理、云函数网关、防止前端泄露

---

## 适用场景

- 需要调用需要 API Key/Secret 的第三方服务
- 前端不能暴露服务端密钥
- 需要对第三方 API 响应做格式转换/缓存/限流
- 小程序 HTTPS 白名单受限，需要通过云函数中转

## 核心原则

```
❌ 直接调用:  小程序 → 第三方 API（密钥暴露在客户端）
✅ 云函数代理: 小程序 → 云函数 → 第三方 API（密钥仅服务端）
```

## 模式结构

```
┌────────────────────────────────────────────────────┐
│                    小程序前端                        │
│  api.searchFood(keyword)                           │
│  调用: request('GET', '/patients/:id/food-search') │
└─────────────────────┬──────────────────────────────┘
                      │ HTTPS (免域名配置，走云开发)
┌─────────────────────▼──────────────────────────────┐
│              云函数 Handler (food-search.js)         │
│  1. 读取环境变量密钥                                  │
│  2. 构造第三方 API URL                               │
│  3. 发起 HTTP 请求                                  │
│  4. 格式化响应 (前端友好的字段名)                      │
│  5. 错误处理/降级                                    │
└─────────────────────┬──────────────────────────────┘
                      │ HTTPS (服务端)
┌─────────────────────▼──────────────────────────────┐
│            第三方 API (mxnzp.com / 百度 OCR / ...)  │
└────────────────────────────────────────────────────┘
```

## 实现模板

### 1. 云函数 Handler 模板

```js
// cloudbase/functions/api/handlers/xxx-api.js
const https = require('https');

// 密钥仅从环境变量/云函数配置读取，不硬编码
const API_BASE = process.env.THIRD_PARTY_API_BASE || 'https://api.example.com';
const API_KEY  = process.env.THIRD_PARTY_API_KEY || '';
const API_SECRET = process.env.THIRD_PARTY_API_SECRET || '';

/**
 * 通用第三方 API 代理 handler
 */
async function proxyThirdPartyApi(ctx) {
  // 1. 从请求中提取参数（ctx.query / ctx.params / ctx.body）
  const { param1, param2 } = ctx.query;
  
  // 2. 参数校验
  if (!param1) throw Object.assign(new Error('缺少参数'), { status: 400 });
  
  // 3. 服务可用性检查
  if (!API_KEY) throw Object.assign(new Error('服务未配置'), { status: 503 });

  // 4. 构造请求 URL
  const apiUrl = `${API_BASE}/api/endpoint?param1=${encodeURIComponent(param1)}&key=${API_KEY}`;

  // 5. 发起请求
  const data = await httpsGet(apiUrl);  // 见下方通用 httpsGet

  // 6. 检查第三方 API 返回
  if (data.code !== 0 && data.code !== 1) {
    throw Object.assign(new Error(data.msg || '第三方服务异常'), { status: 502 });
  }

  // 7. 格式化返回数据（字段名转换、过滤、汇总）
  return {
    list: (data.data || []).map(formatItem),
    total: data.total || 0,
  };
}

// 通用 HTTPS GET 工具函数
function httpsGet(urlString) {
  return new Promise((resolve, reject) => {
    const parsed = new URL(urlString);
    const options = {
      hostname: parsed.hostname,
      path: parsed.pathname + parsed.search,
      method: 'GET',
      headers: { Accept: 'application/json' },
      timeout: 15000,
    };
    const req = https.request(options, (res) => {
      const chunks = [];
      res.on('data', c => chunks.push(c));
      res.on('end', () => {
        try {
          resolve(JSON.parse(Buffer.concat(chunks).toString()));
        } catch (e) {
          reject(Object.assign(new Error('Invalid JSON response'), { status: 502 }));
        }
      });
    });
    req.on('error', e => reject(Object.assign(new Error(`Request error: ${e.message}`), { status: 502 })));
    req.on('timeout', () => { req.destroy(); reject(Object.assign(new Error('Timeout'), { status: 504 })); });
    req.end();
  });
}

// 数据格式化（字段名统一）
function formatItem(raw) {
  return {
    id: raw.foodId || raw.id,
    name: raw.name || '',
    // 将第三方字段映射到项目内部字段
    keyField: raw.externalField,
  };
}

module.exports = { proxyThirdPartyApi };
```

### 2. 路由注册模板

```js
// cloudbase/functions/api/handlers/index.js
const { proxyThirdPartyApi } = require('./xxx-api');

// 在路由表中注册
router.get('/patients/:patientId/xxx-search', proxyThirdPartyApi);
router.get('/patients/:patientId/xxx-detail', proxyThirdPartyApi);
```

### 3. 前端 API 封装模板

```js
// apps/miniprogram/services/api.js

// 通用 request 方法（如已存在则复用）
async request(method, path, params = {}) {
  const queryStr = method === 'GET' 
    ? '?' + Object.entries(params).map(([k,v]) => `${k}=${encodeURIComponent(v)}`).join('&')
    : '';
  return wx.cloud.callFunction({
    name: 'api',
    data: { httpMethod: method, path: path + queryStr, body: method !== 'GET' ? params : undefined },
  }).then(res => res.result);
}

// 业务 API 方法
async searchXxx(patientId, keyword, page = 1) {
  return this.request('GET', `/patients/${patientId}/xxx-search`, { keyword, page });
}

async getXxxDetail(patientId, id) {
  return this.request('GET', `/patients/${patientId}/xxx-detail`, { id });
}
```

## 安全清单

| 检查项 | 说明 |
|--------|------|
| 🔑 密钥仅服务端 | API Key/Secret 只在云函数环境变量，小程序代码中不出现 |
| 🌐 HTTPS 强制 | 所有外部请求走 HTTPS |
| ⏱️ 超时控制 | 设置合理 timeout（搜索 15s，AI 90s） |
| 🛡️ 限流保护 | 可选的请求频率限制（防滥用/恶意调用） |
| 📝 日志脱敏 | 日志中不打印完整密钥，仅打印前缀 |
| 🔄 降级策略 | 第三方不可用时返回明确错误，不静默失败 |

## 常见变体

### 变体 A：API 需要 POST + 签名

```js
const crypto = require('crypto');

function generateSignature(params, secret) {
  const sorted = Object.keys(params).sort().map(k => `${k}=${params[k]}`).join('&');
  return crypto.createHmac('sha256', secret).update(sorted).digest('hex');
}

async function proxyWithSignature(ctx) {
  const params = { app_id: APP_ID, timestamp: Date.now(), keyword: ctx.query.keyword };
  params.sign = generateSignature(params, APP_SECRET);
  
  // POST 请求，body 为签名后的参数
  const result = await httpsPost(API_BASE + '/api', params);
}
```

### 变体 B：带缓存层

```js
// 对热门查询结果设置短期缓存，减少外部 API 调用
const cache = new Map(); // 生产环境建议用 Redis

async function searchWithCache(keyword) {
  const cacheKey = `search:${keyword}`;
  if (cache.has(cacheKey)) {
    const { data, expiry } = cache.get(cacheKey);
    if (Date.now() < expiry) return data;
    cache.delete(cacheKey);
  }
  const result = await callExternalAPI(keyword);
  cache.set(cacheKey, { data: result, expiry: Date.now() + 5 * 60 * 1000 }); // 5分钟
  return result;
}
```

## 实战案例

| 项目 | 代理的 API | 文件 |
|------|-----------|------|
| 小胰宝 | RollToolsApi 食物营养 | `food-search.js`, `food-detail.js` |
| 小胰宝 | FastGPT RAG+VLLM 菜品识别 + AI 对话 | `ai-chat.js`, `food-recognize.js` |
| 小胰宝 | 百度 OCR 配料表识别（主）→ FastGPT fallback | `food-ingredient.js` |
