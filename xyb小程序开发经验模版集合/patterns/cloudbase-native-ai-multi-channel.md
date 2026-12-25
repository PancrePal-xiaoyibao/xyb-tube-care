# CloudBase 原生 AI 多通道集成模式

> 适用场景：需要在云函数中使用 CloudBase 原生大模型，同时保留外部 AI 服务（如 FastGPT）作为降级通道。
> 小胰宝·营养管家 实战验证。

## 一句话概括

CloudBase 原生 AI（HY3）**不是**走标准 `cloudbase.init()` 初始化路径，
而是云函数内独立 `require('@cloudbase/node-sdk')`，与 FastGPT 以并列通道方式工作，
由 `rag-dispatcher` 按优先级路由分发。

## 背景

在小胰宝项目中，需要接入 AI 对话和食物图片识别能力。已有自托管 FastGPT 服务（CVM 上），
但希望迁移到 CloudBase 原生大模型以降低运维成本和提升速度。

**关键约束**：
- 不能一刀切替换 FastGPT（有存量用户和自定义知识库）
- 需要平滑切换，新通道出问题时有降级保证
- 不想全局初始化 CloudBase SDK（与已有云函数结构冲突）

## 架构

```
请求 → rag-dispatcher.js（总路由）
         │
         ├─ P1 cloudbase-ai ─→ hunyuan-chat.js
         │                      ├─ generateReply()     文本/流式
         │                      └─ generateVisionReply() 图片分析
         │                           │
         │                           └─ require('@cloudbase/node-sdk')
         │                              ai.streamText({ provider: "cloudbase", model: "hy3" })
         │
         └─ P2 fastgpt ─→ 直接 HTTP ─→ FastGPT API（自托管 CVM）
```

## 核心文件

| 文件 | 职责 |
|------|------|
| `ai-config.js` | 通道配置中心：解析 `AI_CHANNELS` 环境变量 + 60s 内存缓存 |
| `hunyuan-chat.js` | CloudBase AI SDK 调用：文本生成 / 流式输出 / 图片分析 |
| `rag-dispatcher.js` | 总路由：按 `type` (image/chat) 分发，按 `priority` 降级 |

## 关键实现要点

### 1. 不全局 init，在 handler 内局部引入

```js
// hunyuan-chat.js — 关键：在模块内独立 require
const cloudbase = require('@cloudbase/node-sdk');

async function generateReply(channel, messages) {
  const app = cloudbase.init({ env: process.env.CLOUDBASE_ENV_ID });
  const ai = app.ai();
  const res = await ai.streamText({
    provider: channel.provider || 'cloudbase',
    model: channel.model,
    messages,
  });
  // ...
}
```

**为什么不用全局 init**：
- 云函数已经有自己的 CloudBase 初始化（数据库连接等）
- AI 通道是独立的、可插拔的，不需要与数据库耦合
- 局部引入更干净，按需创建，不影响其他模块

### 2. 多通道路由：按 priority 降级

```js
// rag-dispatcher.js
const channels = getEnabledChannels(); // 从 AI_CHANNELS 读取，按 priority 排序
for (const channel of channels) {
  try {
    if (channel.type === 'cloudbase-ai') {
      result = await generateReply(channel, messages);
    } else if (channel.type === 'fastgpt') {
      result = await callFastGPT(channel, messages);
    }
    if (result) return result; // 成功即返回
  } catch (err) {
    continue; // 失败尝试下一通道
  }
}
```

### 3. 视觉模型独立映射

```js
// hunyuan-chat.js
const VISION_MODEL_MAP = {
  'qwen3.5-flash': { provider: 'cloudbase', modelId: 'qwen3.5-flash' },
  'hunyuan-vision': { provider: 'hunyuan-custom', modelId: 'hunyuan-vision' },
};

function resolveVisionModel(visionModelName) {
  return VISION_MODEL_MAP[visionModelName] || resolveModel(visionModelName);
}
```

图片请求自动使用 `channel.visionModel`，与文本模型解耦。

### 4. 配置热更新

```json
// AI_CHANNELS 环境变量
[{
  "name": "hunyuan",
  "type": "cloudbase-ai",
  "enabled": true,
  "priority": 1,
  "model": "hy3",
  "visionModel": "qwen3.5-flash",
  "temperature": 0.7,
  "maxTokens": 1500,
  "timeout": 60000
}]
```

修改后部署云函数即生效，`ai-config.js` 有 60s 缓存自动过期。

## 降级策略

| 场景 | 行为 |
|------|------|
| P1 CloudBase AI 正常 | 使用 P1，FastGPT 不调用 |
| P1 超时/报错 | 自动 fallback 到 P2 FastGPT |
| P1+P2 都失败 | 返回错误，不编造答案 |
| 视觉模型不在映射表 | 降级为文本描述 |

## 依赖

```json
// cloudbase/functions/api/package.json
{
  "dependencies": {
    "@cloudbase/node-sdk": "^3.16.0"
  }
}
```

**注意**：`@cloudbase/node-sdk` 只安装在云函数目录，不在项目根 `package.json`。

## 检查清单

部署前逐项确认：

```
[ ] AI_CHANNELS 环境变量已设（或在 .env.local 中）
[ ] CloudBase 控制台已启用对应模型（hy3 / qwen3.5-flash）
[ ] 云函数 timeout 足够（建议 >= 120s for vision）
[ ] 云函数 memorySize >= 512MB
[ ] package.json 中有 @cloudbase/node-sdk >= 3.16.0
[ ] 测试文本对话正常（P1 通道）
[ ] 测试图片分析正常（VISION_MODEL_MAP 包含所用模型）
[ ] 测试降级：关闭 P1 后 P2 能否接管
[ ] 真机验证小程序的 wx.cloud.init 不受影响（两个独立 init）
```

## 反模式

- ❌ 把 `cloudbase.init()` 放在全局作用域 → 应该按需在 handler 内创建
- ❌ 把小程序的 `wx.cloud.init()` 和云函数 AI init 混用 → 完全独立
- ❌ 视觉模型直接 hardcode 模型名 → 应该用 `VISION_MODEL_MAP` + `channel.visionModel`
- ❌ P1 失败时吞掉错误 → 应该 throw 让路由层触发 P2 降级

## 来源

- 小胰宝·营养管家 `cloudbase/functions/api/handlers/hunyuan-chat.js`
- 小胰宝·营养管家 `cloudbase/functions/api/handlers/rag-dispatcher.js`
- 小胰宝·营养管家 `cloudbase/functions/api/ai-config.js`
- 验证日期：2026-08-02，`test-ai-upgrade.js` 全通过
