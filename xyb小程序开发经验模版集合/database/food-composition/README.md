# 食物营养成份表 (food_composition)

## 概述

- **表名**：`food_composition`
- **数据来源**：中国食物成分表 2002/2004/2009 版
- **提取方式**：VLLM 全量图片转录 + 人工校正
- **记录数**：239 条
- **校验**：用户 8 锚点 100% 通过；营养三要素加和 230/230 通过

## 表结构

| 字段 | 类型 | 说明 |
|------|------|------|
| `id` | INT PK | 主键 |
| `_openid` | VARCHAR(64) | CloudBase ACL |
| `category` | VARCHAR(50) | 食物大类 |
| `food_name` | VARCHAR(100) | 食物名称（每100g可食部） |
| `energy_kcal` | DECIMAL(10,1) | 能量 (kcal/100g) |
| `protein_g` | DECIMAL(8,2) | 蛋白质 (g/100g) |
| `phosphorus_mg` | DECIMAL(10,1) | 磷 (mg/100g) |
| `fat_g` | DECIMAL(8,2) | 脂肪 (g/100g) |
| `water_g` | DECIMAL(8,2) | 水分 (g/100g) |
| `potassium_mg` | DECIMAL(10,1) | 钾 (mg/100g) |
| `sodium_mg` | DECIMAL(10,1) | 钠 (mg/100g) |
| `calcium_mg` | DECIMAL(10,1) | 钙 (mg/100g) |
| `magnesium_mg` | DECIMAL(8,1) | 镁 (mg/100g) |
| `iron_mg` | DECIMAL(8,2) | 铁 (mg/100g) |
| `notes` | VARCHAR(200) | 备注 |
| `data_source` | VARCHAR(50) | 数据来源 |
| `created_at` | TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | 更新时间 |

## 索引

- `idx_category` — 按分类查询
- `idx_food_name` — 按名称精确匹配
- `FULLTEXT ft_food(food_name)` — 全文搜索

## 食物分类及数量

| 分类 | 数量 |
|------|------|
| 谷薯类 | 28 |
| 蔬菜类 | 52 |
| 菌类 | 8 |
| 水果类 | 32 |
| 豆制品 | 15 |
| 肉蛋奶类 | 50 |
| 坚果类 | 16 |
| 加工食品及饮料类 | 38 |

## 文件清单

| 文件 | 说明 |
|------|------|
| `schema.sql` | 建表 DDL |
| `seed.sql` | 全量种子数据（239 条 INSERT） |
| `data.csv` | CSV 格式（Excel 兼容） |

## 使用场景

- 食物搜索（支持 FULLTEXT 中文全文检索）
- 营养计算（热量、蛋白质、脂肪、矿物质）
- 饮食记录模块
- 与其他营养数据表关联查询

## 查询示例

```sql
-- 搜索含"面包"的食物
SELECT * FROM food_composition
WHERE MATCH(food_name) AGAINST('面包*' IN BOOLEAN MODE);

-- 按分类获取蛋白质排行的食物
SELECT food_name, protein_g FROM food_composition
WHERE category = '肉蛋奶类'
ORDER BY protein_g DESC LIMIT 10;

-- 获取高钙食物
SELECT food_name, calcium_mg FROM food_composition
WHERE calcium_mg > 100
ORDER BY calcium_mg DESC;
```
