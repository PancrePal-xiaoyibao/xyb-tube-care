/**
 * 食物营养详情 — 优先本地 food_composition + food_gi 表 → RollToolsApi 兜底
 * GET /api/patients/:id/food-detail?foodId=xxx
 *
 * foodId 格式：
 *   - "local-{id}" → 查本地 food_composition + food_gi 表
 *   - 其他 → RollToolsApi 外部服务
 *
 * 返回完整营养数据：热量、蛋白质、脂肪、碳水、GI/GL、维生素、矿物质
 */
const db = require('../db');
const APP_ID = process.env.MXNZP_APP_ID || 'mkoqirsnqorwxfpv';
const APP_SECRET = process.env.MXNZP_APP_SECRET || 'tMmNve3xP2ClEQ9R5t2uLfyoJno0QVyy';

module.exports = async function foodDetail(ctx) {
  const query = ctx.query || {};
  const { foodId } = query;
  const patientId = ctx.params.patientId;

  if (!foodId) {
    throw { status: 400, message: '请提供食物 ID' };
  }

  // ===== 阶段 1：本地 foodId（格式 "local-{id}"）→ 查本地表 =====
  const localIdMatch = foodId.match(/^local-(\d+)$/);
  if (localIdMatch) {
    try {
      const localResult = await getLocalDetail(parseInt(localIdMatch[1]));
      if (localResult) {
        console.log(`[food-detail] ✅ 本地表命中: id=${localIdMatch[1]} → "${localResult.name}"`);
        return { ...localResult, source: 'local' };
      }
      console.log(`[food-detail] 🔄 本地 id=${localIdMatch[1]} 未找到, 降级 RollToolsApi...`);
    } catch (err) {
      console.error('[food-detail] ⚠️ 本地查询失败:', err.message, '→ 降级 RollToolsApi');
    }
  }

  // ===== 阶段 2：RollToolsApi 兜底 =====
  try {
    const fetchUrl = `https://www.mxnzp.com/api/food_heat/food/details?foodId=${encodeURIComponent(foodId)}&app_id=${APP_ID}&app_secret=${APP_SECRET}`;
    console.log('[food-detail] Fetching RollTools:', fetchUrl.slice(0, 80));

    const response = await fetchJson(fetchUrl);

    if (!response || response.code !== 1) {
      console.error('[food-detail] RollTools API error:', JSON.stringify(response).slice(0, 300));
      throw { status: 404, message: response?.msg || '未找到该食物详情' };
    }

    const d = response.data || {};
    const glycemic = d.glycemicInfoData || {};

    return {
      foodId: d.foodId || foodId,
      name: d.name || '',
      source: 'external',
      // 基础营养（每 100g）
      calory: parseFloat(d.calory) || 0,
      caloryUnit: 'kcal/100g',
      protein: parseFloat(d.protein) || 0,
      fat: parseFloat(d.fat) || 0,
      carbohydrate: parseFloat(d.carbohydrate) || 0,
      dietaryFiber: parseFloat(d.dietaryFiber) || 0,
      // 维生素
      vitaminA: parseFloat(d.vitaminA) || 0,
      vitaminC: parseFloat(d.vitaminC) || 0,
      vitaminE: parseFloat(d.vitaminE) || 0,
      // 矿物质
      calcium: parseFloat(d.calcium) || 0,
      iron: parseFloat(d.iron) || 0,
      sodium: parseFloat(d.sodium) || 0,
      // 血糖相关（GI/GL）
      glycemicIndex: {
        giValue: glycemic.gi?.value || '',
        giLabel: glycemic.gi?.label || '',
        glValue: glycemic.gl?.value || '',
        glLabel: glycemic.gl?.label || '',
      },
      // 健康建议
      healthLevel: d.healthLevel || 0,
      healthLabel: d.healthTips?.label || '',
      healthTips: d.healthTips?.tips || '',
      healthSuggest: d.healthSuggest || '',
      cover: d.cover || '',
    };
  } catch (err) {
    console.error('[food-detail] RollTools 兜底失败:', err.message);
    throw { status: 502, message: '食物详情服务暂时不可用，请稍后重试' };
  }
};

/**
 * 从本地 food_composition + food_gi 表查询食物详情
 * @param {number} id - food_composition 表主键
 */
async function getLocalDetail(id) {
  const rows = await db.query(
    `SELECT id, category, food_name, energy_kcal, protein_g, fat_g,
            phosphorus_mg, calcium_mg, magnesium_mg, iron_mg,
            potassium_mg, sodium_mg, water_g, notes, data_source
     FROM food_composition WHERE id = ?`,
    [id]
  );
  if (!rows || rows.length === 0) return null;

  const row = rows[0];

  // 同步查食物 GI 表
  let giData = null;
  try {
    const giRows = await db.query(
      `SELECT gi, gi_level, notes FROM food_gi WHERE food_name = ? LIMIT 1`,
      [row.food_name]
    );
    if (giRows && giRows.length > 0) {
      giData = giRows[0];
    }
  } catch (e) {
    // GI 表不存在或查询失败不影响主流程
    console.warn('[food-detail] GI 表查询失败:', e.message);
  }

  return {
    foodId: `local-${row.id}`,
    name: row.food_name,
    category: row.category,
    // 基础营养（每 100g）
    calory: parseFloat(row.energy_kcal) || 0,
    caloryUnit: 'kcal/100g',
    protein: parseFloat(row.protein_g) || 0,
    fat: parseFloat(row.fat_g) || 0,
    carbohydrate: 0, // 本地表不存碳水（可通过公式反算）
    dietaryFiber: 0,
    // 矿物质
    phosphorus: parseFloat(row.phosphorus_mg) || 0,
    calcium: parseFloat(row.calcium_mg) || 0,
    magnesium: parseFloat(row.magnesium_mg) || 0,
    iron: parseFloat(row.iron_mg) || 0,
    potassium: parseFloat(row.potassium_mg) || 0,
    sodium: parseFloat(row.sodium_mg) || 0,
    water: parseFloat(row.water_g) || 0,
    // 血糖相关（GI）—— 来自 food_gi 表
    glycemicIndex: giData ? {
      giValue: String(giData.gi),
      giLabel: giData.gi_level === 'low' ? '低 GI (<55)' : giData.gi_level === 'medium' ? '中 GI (55-70)' : giData.gi_level === 'high' ? '高 GI (>70)' : '',
      giLevel: giData.gi_level,
      glValue: '',
      glLabel: '',
    } : { giValue: '', giLabel: '', giLevel: '', glValue: '', glLabel: '' },
    // 维生素（本地表不存）
    vitaminA: 0, vitaminC: 0, vitaminE: 0,
    // 元数据
    healthLevel: 0,
    healthLabel: '',
    healthTips: '',
    healthSuggest: '',
    cover: '',
    notes: row.notes || '',
    dataSource: row.data_source || '中国食物成分表',
  };
}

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
