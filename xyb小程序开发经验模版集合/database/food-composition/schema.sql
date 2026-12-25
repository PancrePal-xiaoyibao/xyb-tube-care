-- ============================================
-- 食物营养成份表 - 建表脚本
-- 数据来源：中国食物成分表 2002/2004/2009 版
-- 日期：2026-08-01
-- ============================================

CREATE TABLE IF NOT EXISTS `food_composition` (
  `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '主键',
  `_openid` VARCHAR(64) DEFAULT '' NOT NULL COMMENT 'CloudBase ACL 字段（自托管可删除）',
  `category` VARCHAR(50) NOT NULL COMMENT '食物大类',
  `food_name` VARCHAR(100) NOT NULL COMMENT '食物名称(每100g可食部)',
  `energy_kcal` DECIMAL(10,1) DEFAULT NULL COMMENT '能量(kcal/100g)',
  `protein_g` DECIMAL(8,2) DEFAULT NULL COMMENT '蛋白质(g/100g)',
  `phosphorus_mg` DECIMAL(10,1) DEFAULT NULL COMMENT '磷(mg/100g)',
  `fat_g` DECIMAL(8,2) DEFAULT NULL COMMENT '脂肪(g/100g)',
  `water_g` DECIMAL(8,2) DEFAULT NULL COMMENT '水分(g/100g)',
  `potassium_mg` DECIMAL(10,1) DEFAULT NULL COMMENT '钾(mg/100g)',
  `sodium_mg` DECIMAL(10,1) DEFAULT NULL COMMENT '钠(mg/100g)',
  `calcium_mg` DECIMAL(10,1) DEFAULT NULL COMMENT '钙(mg/100g)',
  `magnesium_mg` DECIMAL(8,1) DEFAULT NULL COMMENT '镁(mg/100g)',
  `iron_mg` DECIMAL(8,2) DEFAULT NULL COMMENT '铁(mg/100g)',
  `notes` VARCHAR(200) DEFAULT NULL COMMENT '备注',
  `data_source` VARCHAR(50) DEFAULT '中国食物成分表' COMMENT '数据来源',
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  KEY `idx_category` (`category`),
  KEY `idx_food_name` (`food_name`),
  FULLTEXT KEY `ft_food` (`food_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='食物营养成份表（中国食物成分表）';
