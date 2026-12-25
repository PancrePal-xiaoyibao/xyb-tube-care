# 拍照识别 + 分步向导模式（FastGPT RAG+VLLM 菜品食物识别）

> ⚠️ **仅适用于菜品/食物拍照识别**，不适用于配料表拍照（配料表请走百度OCR → FastGPT fallback）。

## 场景

用户希望快捷记录饮食，但手动输入食物名称和营养数据太繁琐。
通过拍照 + FastGPT RAG+VLLM AI 识别，自动提取菜品食物信息和营养数据，用户确认后直接保存。

## 核心模式

### 1. 分步向导（Step Wizard）

对于需要多步输入（拍照 → 识别 → 确认 → 保存）的复杂交互，
使用全屏分步向导而非层层嵌套的弹窗：

```
Step 1: 数据采集（拍照/选图）
Step 2: 结果编辑（AI 识别结果可增删改）
Step 3: 确认保存（选餐次 → 写入）
```

每步有独立的标题、描述和操作按钮，支持「上一步」和「下一步」导航。

### 2. AI 语义 → 结构化数据解析

后端调用大模型时必须：
- 使用专用 Prompt 要求 JSON 格式输出
- 实现**多重 fallback**：JSON 代码块解析 → 正则提取 → rawOnly 兜底
- 永远不假设 AI 返回完美 JSON

```js
// 策略1: ```json ... ```
const parsed = tryParseJSONBlock(rawReply);
// 策略2: 正则匹配自然语言中的 "红烧牛肉面：热量450kcal"
if (!parsed) parsed = tryRegexFallback(rawReply);
// 策略3: 原文返回，让前端展示
if (!parsed) return { rawOnly: true, summary: rawReply };
```

### 3. 用户确认 = 信任边界

AI 识别结果**必须**经用户确认后才能写入数据库：
- 每个食物条目可编辑名称/份量/营养素
- 可新增/删除条目
- 展示 confidence 标签（高/中/低）
- 展示 AI 备注原文，帮助用户判断可靠性

### 4. 云端图片流转

拍照识别需要图片传递到后端：
```
拍照 → wx.chooseImage → wx.cloud.uploadFile → wx.cloud.getTempFileURL 
→ 发送 URL 到云函数 → 云函数下载 → Base64 → FastGPT
```

注意：云函数不支持直接读取小程序临时文件，必须先上传到云存储。
`wx.cloud.getTempFileURL` 获取的临时 URL 有效期 2 小时，足够后端下载。

## 反面示例

❌ 快捷菜单内嵌套多层级表单（层级太深 + 底部空间不够）
❌ AI 识别结果直接写入（不做用户确认）
❌ 使用 FastGPT 文本 API 传图片（必须用 Vision API 的 image_url 格式）
❌ 直接把 FastGPT 自由文本展示给用户（应解析为结构化数据）

## 正面示例

✅ 独立全屏向导弹窗 + 步骤指示器
✅ AI 结果可编辑 + 用户确认后保存
✅ JSON 解析 + 正则 fallback + rawOnly 兜底 三层保障
✅ 步骤指示器提供进度感 + 认知负担低

## 关键代码位置

- 向导 UI: `apps/miniprogram/pages/index/index.wxml` (pw-overlay)
- 向导逻辑: `apps/miniprogram/pages/index/index.js` (pw* 方法)
- 后端识别: `cloudbase/functions/api/handlers/food-recognize.js`
- 设计文档: `docs/photo-food-recognize.md`
