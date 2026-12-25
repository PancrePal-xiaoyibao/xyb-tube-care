/**
 * 食物热量搜索 — 优先本地 food_composition 表 → RollToolsApi 兜底
 * GET /api/patients/:id/food-search?keyword=面包&page=1
 *
 * 优先级：本地 food_composition 表（基于中国食物成分表 239 条）→ RollToolsApi 外部服务
 */
const db = require('../db');

const FOOD_API_BASE = 'https://www.mxnzp.com/api/food_heat/food';
const APP_ID = process.env.MXNZP_APP_ID || 'mkoqirsnqorwxfpv';
const APP_SECRET = process.env.MXNZP_APP_SECRET || 'tMmNve3xP2ClEQ9R5t2uLfyoJno0QVyy';

const PAGE_SIZE = 20;

module.exports = async function foodSearch(ctx) {
  const query = ctx.query || {};
  const { keyword, page = 1 } = query;
  const patientId = ctx.params.patientId;

  if (!keyword || !keyword.trim()) {
    throw { status: 400, message: '请提供食物名称关键词' };
  }

  const kw = keyword.trim();
  const pageNum = Math.max(parseInt(page) || 1, 1);

  // ===== 阶段 1：优先搜索本地 food_composition 表 =====
  try {
    const localResult = await searchLocal(kw, pageNum);
    if (localResult && localResult.list.length > 0) {
      console.log(`[food-search] ✅ 本地表命中: "${kw}" → ${localResult.total} 条, page=${pageNum}`);
      return { ...localResult, source: 'local', keyword: kw };
    }
    console.log(`[food-search] 🔄 本地表未命中 "${kw}", 降级 RollToolsApi...`);
  } catch (err) {
    console.error('[food-search] ⚠️ 本地查询失败:', err.message, '→ 降级 RollToolsApi');
  }

  // ===== 阶段 2：RollToolsApi 兜底 =====
  try {
    const fetchUrl = `${FOOD_API_BASE}/search?keyword=${encodeURIComponent(kw)}&page=${pageNum}&app_id=${APP_ID}&app_secret=${APP_SECRET}`;
    console.log('[food-search] Fetching RollTools:', fetchUrl.slice(0, 80));

    const response = await fetchJson(fetchUrl);

    if (!response || response.code !== 1) {
      console.error('[food-search] RollTools API error:', JSON.stringify(response).slice(0, 300));
      return { list: [], total: 0, source: 'external', hint: response?.msg || '暂无匹配结果', keyword: kw };
    }

    const list = (response.data.list || []).map(item => ({
      foodId: item.foodId || item.id || '',
      name: item.name || '',
      calory: parseFloat(item.calory) || 0,
      caloryUnit: 'kcal/100g',
      healthLevel: item.healthLevel || 0,
      healthLabel: HEALTH_LEVEL_MAP[item.healthLevel] || '未知',
      cover: item.cover || '',
    }));

    return {
      list,
      total: response.data.total || list.length,
      page: pageNum,
      source: 'external',
      keyword: kw,
    };
  } catch (err) {
    console.error('[food-search] RollTools 兜底失败:', err.message);
    throw { status: 502, message: '食物搜索服务暂时不可用，请稍后重试' };
  }
};

/** 健康等级映射 */
const HEALTH_LEVEL_MAP = {
  1: '绿灯食物（推荐）',
  2: '黄灯食物（适量）',
  3: '红灯食物（限制）',
};

/**
 * 搜索本地 food_composition 表（FULLTEXT 匹配）
 * @returns {{ list, total } | null}
 */
async function searchLocal(keyword, page) {
  const offset = (page - 1) * PAGE_SIZE;

  // FULLTEXT 搜索
  let countSql, searchSql, params;
  if (keyword.length === 1) {
    // 单字用 LIKE（FULLTEXT 最小词长通常是 3-4）
    countSql = `SELECT COUNT(*) AS total FROM food_composition WHERE food_name LIKE ?`;
    searchSql = `SELECT id, category, food_name, energy_kcal, protein_g, fat_g,
                        phosphorus_mg, calcium_mg, magnesium_mg, iron_mg,
                        potassium_mg, sodium_mg, water_g, notes
                 FROM food_composition WHERE food_name LIKE ?
                 ORDER BY food_name LIMIT ${PAGE_SIZE} OFFSET ${offset}`;
    params = [`%${keyword}%`];
  } else {
    // FULLTEXT 布尔模式（自然语言匹配）
    countSql = `SELECT COUNT(*) AS total FROM food_composition WHERE MATCH(food_name) AGAINST(? IN BOOLEAN MODE)`;
    searchSql = `SELECT id, category, food_name, energy_kcal, protein_g, fat_g,
                        phosphorus_mg, calcium_mg, magnesium_mg, iron_mg,
                        potassium_mg, sodium_mg, water_g, notes
                 FROM food_composition WHERE MATCH(food_name) AGAINST(? IN BOOLEAN MODE)
                 ORDER BY food_name LIMIT ${PAGE_SIZE} OFFSET ${offset}`;
    params = [`${keyword}*`];
  }

  const [countResult] = await db.query(countSql, params);
  const total = countResult?.total || 0;
  if (total === 0) return { list: [], total: 0 };

  const rows = await db.query(searchSql, params);
  const list = rows.map(row => ({
    foodId: `local-${row.id}`,
    name: row.food_name,
    category: row.category,
    calory: parseFloat(row.energy_kcal) || 0,
    caloryUnit: 'kcal/100g',
    protein: parseFloat(row.protein_g) || 0,
    fat: parseFloat(row.fat_g) || 0,
    // 本地表无 healthLevel（中国食物成分表不评红绿灯）
    healthLevel: 0,
    healthLabel: '',
    cover: '',
    source: '中国食物成分表',
  }));

  return { list, total };
}

/** 封装 fetch（CloudBase 环境可能不原生支持 fetch，使用 https 模块） */
async function fetchJson(url) {
  const https = require('https');
  return new Promise((resolve, reject) => {
    https.get(url, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch (e) {
          reject(new Error('Invalid JSON response'));
        }
      });
    }).on('error', reject);
  });
}
