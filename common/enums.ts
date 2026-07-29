/**
 * 小胰宝·带管护理君 — 枚举值映射表
 *
 * 所有枚举字段统一存储英文 snake_case 字符，前端展示通过此映射表转换为中文。
 * 此为前后端共用唯一真相来源（Single Source of Truth）。
 */

// ============================================================
// 引流液颜色 (v2.0 — 颜色与性状分离)
// 医学参考: 正常胆汁=金黄/黄绿/深绿, 感染=浑浊脓性, 出血=淡红/暗红/鲜红, 梗阻=陶土白, 乳糜=乳糜漏
// ============================================================
export const FluidColor = {
  golden_yellow: "金黄色",
  yellow_green: "黄绿色",
  dark_green: "墨绿色",
  brown: "褐色",
  light_red: "淡红色",
  dark_red: "暗红色",
  bright_red: "鲜红色",
  turbid_pus: "浑浊脓性",
  clay_white: "陶土色",
  milky: "乳糜",
} as const;

export type FluidColorKey = keyof typeof FluidColor;

export const FluidColorColors: Record<FluidColorKey, string> = {
  golden_yellow: "#F0D060",
  yellow_green: "#C8D040",
  dark_green: "#5B8C3E",
  brown: "#8B6914",
  light_red: "#E8A0A0",
  dark_red: "#B23B2B",
  bright_red: "#E74C3C",
  turbid_pus: "#C8A83C",
  clay_white: "#D5CFC0",
  milky: "#F0E8D0",
};

// ============================================================
// 引流液清澈度（对应医院表格"是否清澈"）
// ============================================================
export const IsClear = {
  true: "清澈",
  false: "不澄清",
} as const;

// ============================================================
// 管口状况（多选）
// ============================================================
export const SiteCondition = {
  normal: "正常",
  redness: "红肿",
  exudate: "渗液",
  pain: "疼痛",
  purulent: "有脓",
} as const;

export type SiteConditionKey = keyof typeof SiteCondition;

// ============================================================
// 腹痛程度
// ============================================================
export const PainLevel = {
  none: "无",
  mild: "轻微",
  moderate: "中度",
  severe: "严重",
} as const;

export type PainLevelKey = keyof typeof PainLevel;

// ============================================================
// 进食情况
// ============================================================
export const DietStatus = {
  normal: "正常",
  reduced: "比平时少",
  significantly_reduced: "明显减少",
} as const;

export type DietStatusKey = keyof typeof DietStatus;

// ============================================================
// 排便情况
// ============================================================
export const BowelStatus = {
  normal: "正常",
  constipation: "便秘",
  diarrhea: "腹泻",
  not_yet: "未排便",
} as const;

export type BowelStatusKey = keyof typeof BowelStatus;

// ============================================================
// 拔管评估等级
// ============================================================
export const RemovalLevel = {
  green: "条件接近",
  yellow: "需观察",
  red: "不建议",
  insufficient_data: "数据不足",
} as const;

export type RemovalLevelKey = keyof typeof RemovalLevel;

export const RemovalLevelColors: Record<RemovalLevelKey, string> = {
  green: "#4CAF50",
  yellow: "#FFC107",
  red: "#F44336",
  insufficient_data: "#9E9E9E",
};

export const RemovalLevelIcons: Record<RemovalLevelKey, string> = {
  green: "🟢",
  yellow: "🟡",
  red: "🔴",
  insufficient_data: "⚪",
};

// ============================================================
// 数据置信度
// ============================================================
export const DataConfidence = {
  verified: "已核实",
  needs_confirmation: "待确认",
} as const;

export type DataConfidenceKey = keyof typeof DataConfidence;

// ============================================================
// 记录人角色
// ============================================================
export const RecorderRole = {
  patient: "本人",
  family: "家属",
} as const;

export type RecorderRoleKey = keyof typeof RecorderRole;

// ============================================================
// 引流管类型
// ============================================================
export const TubeType = {
  abdominal: "腹腔引流管",
  pancreaticojejunal: "胰肠引流管",
  cholangiojejunal: "胆肠引流管",
} as const;

export type TubeTypeKey = keyof typeof TubeType;

// ============================================================
// 引流管状态
// ============================================================
export const TubeStatus = {
  active: "在位",
  removed: "已拔管",
} as const;

export type TubeStatusKey = keyof typeof TubeStatus;

// ============================================================
// 联系类型
// ============================================================
export const ContactType = {
  phone: "电话",
  wechat: "微信",
  followup: "随访",
} as const;

export type ContactTypeKey = keyof typeof ContactType;

// ============================================================
// 联系结果
// ============================================================
export const ContactOutcome = {
  consulted: "已咨询",
  scheduled_visit: "已约复诊",
  advised: "已建议",
} as const;

export type ContactOutcomeKey = keyof typeof ContactOutcome;

// ============================================================
// 工具函数
// ============================================================

/** 获取枚举的中文展示 */
export function getDisplay<T extends Record<string, string>>(
  map: T,
  key: string | null | undefined
): string {
  if (!key) return "-";
  return (map as Record<string, string>)[key] ?? key;
}
