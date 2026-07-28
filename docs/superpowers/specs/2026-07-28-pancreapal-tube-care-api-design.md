# 小胰宝·带管护理君 — API 接口设计

> **版本**: v1.0
> **日期**: 2026-07-28
> **规范**: OpenAPI 3.0
> **契约文件**: `openapi/openapi.yaml`

---

## 目录

1. [API 架构](#1-api-架构)
2. [通用规范](#2-通用规范)
3. [患者端 API](#3-患者端-api)
4. [医护端 API](#4-医护端-api)
5. [科普文章 API](#5-科普文章-api)
6. [AI 对话 API](#6-ai-对话-api)
7. [通用 API](#7-通用-api)
8. [错误码规范](#8-错误码规范)
9. [枚举值映射](#9-枚举值映射)

---

## 1. API 架构

### 1.1 服务架构

```
小程序 → CloudBase 云函数/Cloud Run → PostgreSQL
                   ↓
              FastGPT (AI 对话)
```

### 1.2 API 分组

| 分组 | 前缀 | 说明 |
|------|------|------|
| 患者记录 | `/api/v1/patient/` | 患者日常数据 CRUD |
| 医护端 | `/api/v1/nurse/` | 医护患者管理与随访 |
| 科普文章 | `/api/v1/kb/` | 文章列表/详情/搜索 |
| AI 对话 | `/api/v1/ai/` | AI 助手对话（代理 FastGPT） |
| 通用 | `/api/v1/common/` | 用户认证/照护绑定/同意义书 |

### 1.3 响应格式

```json
{
  "code": 0,
  "message": "ok",
  "data": { ... }
}
```

```json
{
  "code": 40001,
  "message": "今日已存在记录，如需修改请编辑已有记录。",
  "data": null
}
```

---

## 2. 通用规范

### 2.1 认证

所有 API 请求 Header 携带：

```
Authorization: Bearer <cloudbase_token>
```

### 2.2 分页

```json
// Request
GET /api/v1/xxx?page=1&page_size=20

// Response
{
  "code": 0,
  "data": {
    "items": [...],
    "pagination": {
      "page": 1,
      "page_size": 20,
      "total": 156,
      "total_pages": 8
    }
  }
}
```

### 2.3 日期格式

所有日期字段使用 ISO 8601 格式: `"2026-07-28"`

---

## 3. 患者端 API

### 3.1 患者档案

#### `POST /api/v1/patient/profile`
创建/更新患者档案（首次使用时）。

**Request:**
```json
{
  "name": "张**",
  "gender": "男",
  "birth_date": "1960-05-15",
  "surgery_date": "2026-07-10",
  "surgery_type": "胰十二指肠切除术",
  "hospital": "**肿瘤医院",
  "discharge_date": "2026-07-20",
  "tube_type": "腹腔引流管",
  "tube_position": "左上腹",
  "placement_date": "2026-07-10"
}
```

**Response:**
```json
{
  "code": 0,
  "data": {
    "patient_id": "uuid...",
    "tube_id": "uuid..."
  }
}
```

#### `GET /api/v1/patient/profile`
获取患者档案。

---

### 3.2 每日记录

#### `POST /api/v1/patient/records`
创建每日记录。

**Request:**
```json
{
  "record_date": "2026-07-28",
  "drainage_volume": 25,
  "fluid_color": "clear",
  "fluid_nature": "serous",
  "amylase_value": null,
  "temp_morning": 36.5,
  "temp_evening": 36.7,
  "site_condition": ["normal"],
  "abdominal_pain": "none",
  "diet_status": "normal",
  "bowel_status": "normal",
  "notes": ""
}
```

**Response:**
```json
{
  "code": 0,
  "data": {
    "id": "uuid...",
    "record_date": "2026-07-28",
    "drainage_volume": 25,
    "dashboard_update_queued": true
  }
}
```

**业务规则:**
- 同一 `(patient_id, record_date)` 唯一，重复创建返回 40001
- `recorder_role` 由服务端根据当前用户角色自动填充
- 家属代记时 `data_confidence` 自动设为 `needs_confirmation`
- 超出 7 天的历史记录禁止创建/编辑
- 保存成功后入队重算首页快照

#### `PUT /api/v1/patient/records/:id`
编辑每日记录（仅当天和昨天可编辑）。

**Request:** 同创建。

**权限:** 患者本人或已绑定的照护者。

#### `GET /api/v1/patient/records`
获取记录列表。

**Query:**
```
?start_date=2026-07-01&end_date=2026-07-28&page=1&page_size=30
```

#### `GET /api/v1/patient/records/:id`
获取单条记录详情。

---

### 3.3 首页看板

#### `GET /api/v1/patient/dashboard`
获取首页看板数据（读快照）。

**Response:**
```json
{
  "code": 0,
  "data": {
    "has_profile": true,
    "latest_record": {
      "record_date": "2026-07-28",
      "drainage_volume": 25,
      "fluid_color": "clear",
      "fluid_color_display": "清亮",
      "fluid_nature": "serous",
      "fluid_nature_display": "清稀",
      "temp_morning": 36.5,
      "site_condition": ["normal"],
      "site_condition_display": "正常"
    },
    "recent_volumes": [30, 28, 25],
    "recent_trend": "decreasing",
    "removal_assessment": {
      "level": "green",
      "level_display": "条件接近",
      "criteria": [
        {"key": "drainage_volume", "label": "引流量", "met": true, "detail": "已连续3天 < 30ml"},
        {"key": "fluid_color", "label": "引流颜色", "met": true, "detail": "清亮"},
        {"key": "amylase", "label": "淀粉酶", "met": false, "detail": "未检测"},
        {"key": "infection", "label": "感染征象", "met": true, "detail": "无"},
        {"key": "temperature", "label": "体温", "met": true, "detail": "正常"},
        {"key": "tube_site", "label": "管口状况", "met": true, "detail": "正常"},
        {"key": "abdominal_pain", "label": "腹痛", "met": true, "detail": "无"}
      ]
    },
    "record_status": {
      "recorded_today": true,
      "recorded_yesterday": true,
      "streak_days": 12,
      "total_days": 18
    }
  }
}
```

**交互规则:**
- 小程序启动/前台时拉快照，不作主动刷新
- 快照计算在服务端，使用 60s 防抖
- 异常信号（引流量骤变）时立即重算

---

### 3.4 趋势数据

#### `GET /api/v1/patient/trend`
获取引流量趋势数据。

**Query:**
```
?days=7  // 7/14/30
```

**Response:**
```json
{
  "code": 0,
  "data": {
    "days": 7,
    "volumes": [
      {"date": "2026-07-22", "volume": 42, "color": "light_yellow"},
      {"date": "2026-07-23", "volume": 38, "color": "clear"},
      ...
      {"date": "2026-07-28", "volume": 25, "color": "clear"}
    ],
    "avg_volume": 31.5,
    "min_volume": 25,
    "max_volume": 42,
    "trend_direction": "decreasing"
  }
}
```

---

### 3.5 管口照片

#### `POST /api/v1/patient/photos`
上传管口照片。

**Request:** `multipart/form-data`
- `photo`: 图片文件
- `daily_record_id`: 关联记录ID（可选）
- `photo_date`: 拍摄日期

#### `GET /api/v1/patient/photos`
获取照片列表。

---

## 4. 医护端 API

### 4.1 患者列表

#### `GET /api/v1/nurse/patients`
获取医护负责的患者列表。

**Query:**
```
?sort_by=removal_assessment&page=1&page_size=20
```

**Response:**
```json
{
  "code": 0,
  "data": {
    "items": [
      {
        "patient_id": "uuid...",
        "name_display": "张*",              // 脱敏
        "surgery_date": "2026-07-10",
        "days_with_tube": 18,
        "latest_record": {
          "record_date": "2026-07-28",
          "drainage_volume": 25,
          "fluid_color": "clear",
          "fluid_color_display": "清亮",
          "data_confidence": "verified"
        },
        "removal_assessment": {
          "level": "green",
          "level_display": "条件接近",
          "met_criteria": 6,
          "total_criteria": 7
        },
        "last_record_date": "2026-07-28",
        "days_since_last_record": 0,
        "contact_count": 3,
        "last_contact_date": "2026-07-25T14:30:00Z"
      }
    ],
    "pagination": { ... },
    "summary": {
      "total_patients": 15,
      "green_count": 3,
      "yellow_count": 8,
      "red_count": 2,
      "insufficient_data_count": 2
    }
  }
}
```

---

### 4.2 患者详情

#### `GET /api/v1/nurse/patients/:patientId`
获取单患者完整数据。

**Response 包含:**
- 患者基本信息 + 引流管信息
- 引流量趋势（7/14/30 天可选）
- 引流液颜色/性状时间线
- 淀粉酶检测历史
- 体温趋势
- 管口状况记录 + 照片
- 拔管条件逐项评估
- 联系记录历史
- 数据质量标记

---

### 4.3 联系记录

#### `POST /api/v1/nurse/patients/:patientId/contacts`
创建联系记录。

#### `GET /api/v1/nurse/patients/:patientId/contacts`
获取联系记录历史。

---

## 5. 科普文章 API

### 5.1 文章列表

#### `GET /api/v1/kb/articles`
获取科普文章列表。

**Query:**
```
?category_slug=tube-care&status=published&page=1&page_size=20
```

### 5.2 文章分类

#### `GET /api/v1/kb/categories`
获取文章分类列表。

### 5.3 文章详情

#### `GET /api/v1/kb/articles/:id`
获取文章详情（含关联问题列表）。

### 5.4 搜索文章

#### `GET /api/v1/kb/search`
搜索科普文章。

**Query:**
```
?q=管口发红&page=1&page_size=20
```

### 5.5 收藏

#### `POST /api/v1/kb/articles/:id/favorite`
收藏文章。

#### `DELETE /api/v1/kb/articles/:id/favorite`
取消收藏。

#### `GET /api/v1/kb/favorites`
我的收藏列表。

---

## 6. AI 对话 API

### 6.1 AI 对话

#### `POST /api/v1/ai/chat`
发送消息获取 AI 回答（SSE 流式）。

**Request:**
```json
{
  "message": "管口发红怎么处理？",
  "context": {
    "page": "首页看板",
    "assessment_level": "yellow"
  },
  "conversation_id": null
}
```

**Response (SSE):**
```
data: {"type": "text", "content": "管口轻度发红"}
data: {"type": "text", "content": "可能是正常愈合反应，"}

data: {"type": "source", "citations": [
  {
    "source_name": "引流管护理知识库",
    "snippet": "管口轻度发红是组织愈合的正常现象...",
    "updated_at": "2026-07-01"
  }
]}

data: {"type": "disclaimer", "content": "我不是医生，以上回答仅供参考。具体处理方案请咨询主治医生。"}

data: [DONE]
```

#### `GET /api/v1/ai/questions/suggestions`
获取上下文问题建议。

**Query:**
```
?page=dashboard&assessment_level=green
```

**Response:**
```json
{
  "code": 0,
  "data": {
    "questions": [
      "引流每天多少算正常？",
      "拔管前需要做哪些检查？",
      "拔管后会有什么感觉？"
    ]
  }
}
```

---

## 7. 通用 API

### 7.1 用户认证

#### `POST /api/v1/common/auth/login`
微信登录（调用 `wx.login` 获取 code）。

### 7.2 同意义书

#### `POST /api/v1/common/consent`
签署同意书。

#### `GET /api/v1/common/consent/status`
检查同意状态。

### 7.3 照护绑定

#### `POST /api/v1/common/care-binding/generate`
患者生成绑定码。

**Response:**
```json
{
  "code": 0,
  "data": {
    "binding_code": "A1B2C",
    "expires_in": 3600
  }
}
```

#### `POST /api/v1/common/care-binding/bind`
家属使用绑定码绑定。

**Request:**
```json
{
  "binding_code": "A1B2C"
}
```

#### `DELETE /api/v1/common/care-binding/:id`
解绑。

---

## 8. 错误码规范

| 错误码 | 说明 | 触发条件 |
|--------|------|---------|
| 0 | 成功 | — |
| 40001 | 重复记录 | 同一日期已有记录 |
| 40002 | 记录不可编辑 | 超过 48 小时的记录 |
| 40003 | 参数校验失败 | 必填字段缺失/类型错误 |
| 40004 | 绑定码无效或过期 | 照护绑定失败 |
| 40101 | 未登录 | token 缺失/无效 |
| 40102 | 同意书未签 | 需完成同意书后使用 |
| 40301 | 无权访问 | 非关联患者/非绑定照护者 |
| 40401 | 资源不存在 | 记录/患者/文章不存在 |
| 42901 | 请求过于频繁 | 接口限流 |
| 50001 | 服务端错误 | 未预期的内部错误 |

---

## 9. 枚举值映射

| 枚举字段 | API值 | 客户端展示 | 颜色辅助 |
|---------|-------|-----------|---------|
| `fluid_color.clear` | `"clear"` | 清亮 | `#E8F5E9` |
| `fluid_color.light_yellow` | `"light_yellow"` | 淡黄 | `#FFF9C4` |
| `fluid_color.light_red` | `"light_red"` | 淡红 | `#FFE0B2` |
| `fluid_color.dark_red` | `"dark_red"` | 暗红 | `#EF9A9A` |
| `fluid_color.turbid_yellow` | `"turbid_yellow"` | 浑浊黄 | `#FFCC80` |
| `fluid_color.turbid_green` | `"turbid_green"` | 浑浊绿 | `#C8E6C9` |
| `removal_level.green` | `"green"` | 条件接近 | `#4CAF50` |
| `removal_level.yellow` | `"yellow"` | 需观察 | `#FFC107` |
| `removal_level.red` | `"red"` | 不建议 | `#F44336` |
| `removal_level.insufficient_data` | `"insufficient_data"` | 数据不足 | `#9E9E9E` |

所有枚举值映射表统一维护在 `common/enums.ts` 中，前后端共用。
