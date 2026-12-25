# 食物 GI 表 (food_gi)

## 概述

- **表名**：`food_gi`
- **数据来源**：中国食物成分表 2002/2004/2009 版
- **提取方式**：图片 OCR + 人工校正
- **记录数**：247 条
- **等级划分**：low (<55) / medium (55-70) / high (>70)

## 表结构

| 字段 | 类型 | 说明 |
|------|------|------|
| `id` | INT PK | 主键 |
| `_openid` | VARCHAR(64) | CloudBase ACL |
| `category` | VARCHAR(50) | 食物大类 |
| `food_name` | VARCHAR(100) | 食物名称 |
| `gi` | DECIMAL(6,2) | 血糖生成指数 |
| `gi_level` | VARCHAR(10) | 等级（low/medium/high） |
| `notes` | VARCHAR(200) | 备注 |
| `data_source` | VARCHAR(50) | 数据来源 |
| `created_at` | TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | 更新时间 |

## GI 等级划分

| 等级 | GI 范围 | 说明 |
|------|---------|------|
| `low` | < 55 | 低 GI，推荐 |
| `medium` | 55 - 70 | 中 GI，适量 |
| `high` | > 70 | 高 GI，限制 |

## 索引

- `idx_category` — 按分类查询
- `idx_food_name` — 按名称精确匹配
- `idx_gi_level` — 按等级筛选
- `FULLTEXT ft_food_gi(food_name)` — 全文搜索

## 食物分类及数量

| 分类 | 数量 |
|------|------|
| 谷类及制品 | 93 |
| 豆类及制品 | 36 |
| 水果类 | 34 |
| 糕点饼干 | 30 |
| 混合膳食 | 25 |
| 薯类及淀粉制品 | 19 |
| 坚果及种子 | 6 |
| 蔬菜类 | 4 |

## 文件清单

| 文件 | 说明 |
|------|------|
| `schema.sql` | 建表 DDL |
| `seed.sql` | 全量种子数据（247 条 INSERT） |
| `data.csv` | CSV 格式（Excel 兼容） |
| `data.json` | JSON 格式（程序化处理） |

## 使用场景

- 血糖管理：根据食物 GI 推荐低 GI 食物
- 与 `food_composition` 表 JOIN 获取完整营养+GI 信息
- 糖尿病饮食方案制定

## 查询示例

```sql
-- 搜索低 GI 水果
SELECT food_name, gi FROM food_gi
WHERE category = '水果类' AND gi_level = 'low'
ORDER BY gi ASC;

-- 按等级统计各分类食物数量
SELECT category, gi_level, COUNT(*) AS cnt
FROM food_gi
GROUP BY category, gi_level
ORDER BY category, gi_level;

-- 与食物成分表关联获取完整数据
SELECT fc.food_name, fc.energy_kcal, fc.protein_g, fg.gi, fg.gi_level
FROM food_composition fc
LEFT JOIN food_gi fg ON fc.food_name = fg.food_name
WHERE fc.category = '谷薯类';
```
