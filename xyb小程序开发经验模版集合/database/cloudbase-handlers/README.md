# CloudBase 云函数 Handler（食物数据库相关）

## 概述

本目录包含与 `food_composition` / `food_gi` 两张表相关的云函数 handler 源代码。

## 文件说明

| 文件 | 对应路由 | 职责 |
|------|----------|------|
| `food-search.js` | `GET /api/patients/:id/food-search` | 食物搜索（本地表→外部API 二段式） |
| `food-detail.js` | `GET /api/patients/:id/food-detail` | 食物详情（本地表→外部API 二段式） |
| `food-composition.js` | `GET /food-composition/*` | 食物成分表 CRUD（搜索/分类/详情/批量/同步） |

## 搜索策略（二段式）

所有搜索和详情接口均采用 **本地表优先 → 外部 API 兜底** 策略：

```
用户请求 → 查本地 food_composition / food_gi 表
           ├─ 命中 → 返回 { source: 'local', ... }
           └─ 未命中 → 调用 RollToolsApi (mxnzp.com)
                        ├─ 命中 → 返回 { source: 'external', ... }
                        └─ 失败 → 返回 502
```

### food-search.js 关键设计

- **FULLTEXT 搜索**：多字符关键词使用 `MATCH(food_name) AGAINST('keyword*' IN BOOLEAN MODE)`
- **单字兜底**：单字符关键词降级为 `LIKE '%x%'`（避免 MySQL FULLTEXT 最小词长限制）
- **foodId 标识**：本地结果返回 `foodId: "local-{id}"` 格式

### food-detail.js 关键设计

- **foodId 路由**：`/^local-(\d+)$/` 匹配 → 查本地 food_composition + food_gi 表
- **GI 关联**：通过 `food_name` 字段 JOIN `food_gi` 表获取血糖生成指数
- **容错**：GI 表查询失败不影响主流程

### food-composition.js 能力矩阵

| 方法 | 路由 | 说明 |
|------|------|------|
| `search()` | `/search?q=&category=` | 关键词 + 分类搜索 |
| `getCategories()` | `/categories` | 获取分类及计数 |
| `getDetail()` | `/:id` | 单条详情 |
| `batchGet()` | `/batch?ids=1,2,3` | 批量查询（最多200条） |
| `sync()` | `/sync?updated_after=` | 增量同步（小程序离线缓存用） |

## 依赖

- `../db` — 数据库连接模块（CloudBase MySQL）
- `mxnzp.com` — RollTools 食物热量 API（外部兜底）

## 环境变量

| 变量 | 说明 |
|------|------|
| `MXNZP_APP_ID` | RollTools API App ID |
| `MXNZP_APP_SECRET` | RollTools API App Secret |
