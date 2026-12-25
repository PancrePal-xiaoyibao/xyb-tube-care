'use strict';

const db = require('../db');

/**
 * C-food-composition: 食物营养成份表查询
 *
 * 提供食物营养成分的离线查询能力，支持：
 * - 关键词搜索（FULLTEXT 匹配）
 * - 按分类浏览
 * - 单条详情查看
 * - 批量同步（小程序端离线缓存用）
 */

// ── 分类列表 ─────────────────────────────────────────
const CATEGORIES = [
  '谷薯类', '蔬菜类', '菌藻类·水果类', '豆类', '肉蛋奶类', '坚果类', '加工食品及饮料类'
];

/**
 * GET /food-composition/search?q=关键词&category=分类&limit=20&offset=0
 * 搜索食物
 */
async function search(req) {
  const q = (req.query.q || '').trim();
  const category = (req.query.category || '').trim();
  const limit = Math.min(Math.max(parseInt(req.query.limit) || 20, 1), 100);
  const offset = Math.max(parseInt(req.query.offset) || 0, 0);

  let sql, params;

  if (q) {
    // FULLTEXT 搜索模式
    sql = `SELECT id, category, food_name, energy_kcal, protein_g, phosphorus_mg,
                  fat_g, water_g, potassium_mg, sodium_mg, calcium_mg, magnesium_mg, iron_mg
           FROM food_composition
           WHERE MATCH(food_name) AGAINST(? IN BOOLEAN MODE)`;
    params = [q + '*'];

    if (category) {
      sql += ' AND category = ?';
      params.push(category);
    }
  } else if (category) {
    sql = `SELECT id, category, food_name, energy_kcal, protein_g, phosphorus_mg,
                  fat_g, water_g, potassium_mg, sodium_mg, calcium_mg, magnesium_mg, iron_mg
           FROM food_composition
           WHERE category = ?
           ORDER BY food_name`;
    params = [category];
  } else {
    // 无参数时返回所有分类列表
    return {
      categories: CATEGORIES,
      hint: '请提供 q 或 category 参数进行搜索',
    };
  }

  // 获取总数
  const countSql = sql.replace(/SELECT .+? FROM/, 'SELECT COUNT(*) AS total FROM');
  const [countResult] = await db.query(countSql, params);
  const total = countResult?.total || 0;

  // 分页
  sql += ` LIMIT ${limit} OFFSET ${offset}`;
  const rows = await db.query(sql, params);

  return {
    total,
    limit,
    offset,
    items: rows,
  };
}

/**
 * GET /food-composition/categories
 * 获取所有食物分类及每类食物数量
 */
async function getCategories() {
  const rows = await db.query(
    `SELECT category, COUNT(*) AS count
     FROM food_composition
     GROUP BY category
     ORDER BY category`
  );
  return { categories: rows };
}

/**
 * GET /food-composition/:id
 * 获取单个食物详情
 */
async function getDetail(id) {
  const rows = await db.query(
    `SELECT * FROM food_composition WHERE id = ?`,
    [id]
  );
  if (!rows || rows.length === 0) {
    throw { status: 404, message: '食物未找到' };
  }
  return rows[0];
}

/**
 * GET /food-composition/batch?ids=1,2,3
 * 批量查询（用于小程序本地缓存同步）
 */
async function batchGet(req) {
  const idsStr = (req.query.ids || '').trim();
  if (!idsStr) {
    throw { status: 400, message: '缺少 ids 参数' };
  }

  const ids = idsStr.split(',')
    .map(s => parseInt(s.trim()))
    .filter(n => !isNaN(n) && n > 0);

  if (ids.length === 0) {
    throw { status: 400, message: 'ids 参数格式错误' };
  }

  if (ids.length > 200) {
    throw { status: 400, message: '单次最多查询 200 条' };
  }

  const placeholders = ids.map(() => '?').join(',');
  const rows = await db.query(
    `SELECT id, category, food_name, energy_kcal, protein_g, phosphorus_mg,
            fat_g, water_g, potassium_mg, sodium_mg, calcium_mg, magnesium_mg, iron_mg
     FROM food_composition
     WHERE id IN (${placeholders})
     ORDER BY id`,
    ids
  );

  return { items: rows };
}

/**
 * GET /food-composition/sync?updated_after=timestamp
 * 增量同步（获取指定时间后更新的记录）
 */
async function sync(req) {
  const updatedAfter = (req.query.updated_after || '').trim();
  const limit = Math.min(Math.max(parseInt(req.query.limit) || 100, 1), 500);
  const offset = Math.max(parseInt(req.query.offset) || 0, 0);

  let sql = `SELECT id, category, food_name, energy_kcal, protein_g, phosphorus_mg,
                    fat_g, water_g, potassium_mg, sodium_mg, calcium_mg, magnesium_mg, iron_mg,
                    updated_at
             FROM food_composition`;
  const params = [];

  if (updatedAfter) {
    sql += ' WHERE updated_at > ?';
    params.push(updatedAfter);
  }

  sql += ' ORDER BY id LIMIT ? OFFSET ?';
  params.push(limit, offset);

  const rows = await db.query(sql, params);
  return { items: rows, hasMore: rows.length === limit };
}

module.exports = {
  search,
  getCategories,
  getDetail,
  batchGet,
  sync,
};
