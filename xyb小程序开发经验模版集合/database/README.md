# 数据库资产 — 食物数据表

用于营养小程序项目的共享数据库资源。两个核心数据表均来自《中国食物成分表》（2002/2004/2009 版）。

> **使用说明**：每条食物数据为"每 100g 可食部"含量。数据经 OCR + 人工校正，特定条目有备注。

---

## 目录结构

```
database/
├── README.md                    # 本文件
├── food-composition/            # 食物营养成份表
│   ├── README.md                # 表说明、字段定义
│   ├── schema.sql               # DDL 建表（MySQL/CloudBase PG）
│   ├── seed.sql                 # 239 条全量 INSERT 数据
│   └── data.csv                 # CSV 格式（239 条）
├── food-gi/                     # 食物 GI（血糖生成指数）表
│   ├── README.md                # 表说明、字段定义
│   ├── schema.sql               # DDL 建表（MySQL/CloudBase PG）
│   ├── seed.sql                 # 247 条全量 INSERT 数据
│   ├── data.csv                 # CSV 格式（247 条）
│   └── data.json                # JSON 格式（含 meta）
└── cloudbase-handlers/          # 云函数处理器参考
    ├── README.md                # 设计思路：两阶段分流策略
    ├── food-search.js           # 搜索（本地表优先 → RollToolsApi 兜底）
    ├── food-detail.js           # 详情（本地表+GI → RollToolsApi 兜底）
    └── food-composition.js      # 本地成分表 CRUD API
```

---

## 两个数据表概览

| 表名 | 记录数 | 大类数 | 主要字段 |
|------|--------|--------|----------|
| `food_composition` | 239 条 | 8 大类 | 食物名、能量、蛋白质、脂肪、磷、钾钠钙镁铁、水分 |
| `food_gi` | 247 条 | 8 大类 | 食物名、GI 值、GI 等级（low/medium/high） |

### 食物成分类目

| 类目 | 条数 |
|------|------|
| 谷薯类 | 28 |
| 蔬菜类 | 52 |
| 菌类 | 8 |
| 水果类 | 32 |
| 豆制品 | 15 |
| 肉蛋奶类 | 50 |
| 坚果类 | 16 |
| 加工食品及饮料类 | 38 |

### 食物 GI 类目

| 类目 | 条数 |
|------|------|
| 谷类及制品 | 93 |
| 糕点饼干 | 30 |
| 豆类及制品 | 36 |
| 水果类 | 34 |
| 混合膳食 | 25 |
| 薯类及淀粉制品 | 19 |
| 坚果及种子 | 6 |
| 蔬菜类 | 4 |

---

## 使用说明

### 建表 & 导数据

```bash
# MySQL / CloudBase PG
mysql -u <user> -p <database> < food-composition/schema.sql
mysql -u <user> -p <database> < food-gi/schema.sql
mysql -u <user> -p <database> < food-composition/seed.sql
mysql -u <user> -p <database> < food-gi/seed.sql

# PostgreSQL (CloudBase PG)
psql <connection-string> -f food-composition/schema.sql
psql <connection-string> -f food-composition/seed.sql
psql <connection-string> -f food-gi/schema.sql
psql <connection-string> -f food-gi/seed.sql
```

### 查询示例

```sql
-- 按食物名模糊搜索
SELECT * FROM food_composition WHERE food_name LIKE '%牛奶%';

-- 按 GI 等级筛选
SELECT food_name, gi FROM food_gi WHERE gi_level = 'low' ORDER BY gi;

-- 按类目统计
SELECT category, COUNT(*) AS cnt FROM food_composition GROUP BY category ORDER BY cnt DESC;

-- 联合查询（食物名 + GI）
SELECT fc.food_name, fc.energy_kcal, fc.protein_g, fg.gi, fg.gi_level
FROM food_composition fc
LEFT JOIN food_gi fg ON fc.food_name = fg.food_name
WHERE fc.food_name LIKE '%苹果%';
```

### 两阶段查询策略

```
用户搜索 → 本地 food_composition 表（FULLTEXT）→ 命中返回
           → miss → RollToolsApi 外部服务兜底
```

详见 `cloudbase-handlers/README.md`。

---

## 数据来源 & 版本

- **来源**：《中国食物成分表》2002/2004/2009 版
- **提取方式**：图片 OCR + VLLM 转录 + 人工校正
- **创建日期**：2026-08-01
- **校验**：用户 8 锚点 100% 通过；营养三要素加和 230/230 通过

## 许可

专有数据，仅供项目内部使用。不得公开发布或再分发。
