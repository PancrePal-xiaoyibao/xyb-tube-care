-- ============================================
-- 食物 GI（血糖生成指数）表 - 建表
-- 数据来源：中国食物成分表 2002/2004/2009 版（图片 OCR + 人工校正）
-- 日期：2026-08-01
-- ============================================

CREATE TABLE IF NOT EXISTS `food_gi` (
  `id` INT AUTO_INCREMENT PRIMARY KEY COMMENT '主键',
  `_openid` VARCHAR(64) DEFAULT '' NOT NULL COMMENT 'CloudBase ACL 字段（自托管可删除）',
  `category` VARCHAR(50) NOT NULL COMMENT '食物大类',
  `food_name` VARCHAR(100) NOT NULL COMMENT '食物名称',
  `gi` DECIMAL(6,2) NOT NULL COMMENT '血糖生成指数',
  `gi_level` VARCHAR(10) DEFAULT NULL COMMENT '等级（low<55, mid 55-70, high>70）',
  `notes` VARCHAR(200) DEFAULT NULL COMMENT '备注',
  `data_source` VARCHAR(50) DEFAULT '中国食物成分表' COMMENT '数据来源',
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  KEY `idx_category` (`category`),
  KEY `idx_food_name` (`food_name`),
  KEY `idx_gi_level` (`gi_level`),
  FULLTEXT KEY `ft_food_gi` (`food_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='食物GI（血糖生成指数）字典';
