# 小胰宝·带管护理君 — 数据库 Schema 设计

> **版本**: v1.0
> **日期**: 2026-07-28
> **数据库**: CloudBase PG (PostgreSQL)
> **Schema 命名空间**: `tube_care`

---

## 目录

1. [ER 概览](#1-er-概览)
2. [核心表定义](#2-核心表定义)
3. [索引策略](#3-索引策略)
4. [RLS 安全策略](#4-rls-安全策略)
5. [迁移脚本](#5-迁移脚本)

---

## 1. ER 概览

```
patients ──1:N──> tube_info
patients ──1:N──> daily_records
daily_records ──1:N──> daily_record_tubes
daily_record_tubes ──N:1──> tube_info
patients ──1:N──> amylase_records
patients ──1:N──> tube_site_photos
patients ──N:N──> users (via nurse_patient_relations)
patients ──N:N──> users (via care_bindings)
patients ──1:N──> contact_logs
patients ──1:N──> dashboard_snapshots
users ──1:N──> user_favorites
kb_articles ──N:N──> kb_categories
users ──1:N──> user_consents
```

---

## 2. 核心表定义

### 2.1 `patients` — 患者基本信息

```sql
CREATE TABLE tube_care.patients (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id         TEXT NOT NULL,                         -- 微信 openid
  name            TEXT NOT NULL,                         -- 患者姓名（医护端脱敏展示）
  gender          TEXT,                                  -- 男/女
  birth_date      DATE,
  diagnosis       TEXT,                                  -- 诊断（如"胰腺导管腺癌"）
  attending_doctor TEXT,                                 -- 主诊教授
  surgery_date    DATE NOT NULL,                         -- 手术日期
  surgery_type    TEXT,                                  -- 手术类型: 胰十二指肠切除术/胰体尾切除术/全胰切除术
  hospital        TEXT,                                  -- 手术医院
  discharge_date  DATE,                                  -- 出院日期
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

COMMENT ON TABLE tube_care.patients IS '患者基本信息';
```

### 2.2 `tube_info` — 引流管信息

```sql
CREATE TABLE tube_care.tube_info (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id      UUID NOT NULL REFERENCES tube_care.patients(id),
  tube_type       TEXT NOT NULL,                         -- 引流管类型: 腹腔引流管/胰肠引流管/胆肠引流管
  tube_position   TEXT,                                  -- 引流管位置描述
  placement_date  DATE NOT NULL,                         -- 置管日期
  expected_removal_date DATE,                            -- 预计拔管日期
  tube_status     TEXT NOT NULL DEFAULT 'active',        -- active/removed
  removal_date    DATE,                                  -- 实际拔管日期
  notes           TEXT,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

COMMENT ON TABLE tube_care.tube_info IS '引流管信息';
```

### 2.3 `daily_records` — 每日记录主表（通用指标）

> **设计依据**: 参照医院"肝胆胰脾外科带管出院患者管道引流日志"真实表格。
> 一个患者可能带 1~3 根引流管，每根管指标独立记录在子表 `daily_record_tubes` 中。

```sql
CREATE TABLE tube_care.daily_records (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id      UUID NOT NULL REFERENCES tube_care.patients(id),
  record_date     DATE NOT NULL,                         -- 记录日期

  -- 通用每日指标
  temperature     NUMERIC(3,1),                          -- 体温(℃)，每日一次

  -- 淀粉酶（可后补）
  amylase_value   INTEGER,                               -- 引流液淀粉酶(U/L)
  amylase_date    DATE,                                  -- 淀粉酶检测日期

  -- 管口状况（多选存储为数组）
  site_condition  TEXT[],                                -- [normal, redness, exudate, pain, purulent]

  -- 主观感受
  abdominal_pain  TEXT,                                  -- none/mild/moderate/severe
  diet_status     TEXT,                                  -- normal/reduced/significantly_reduced
  bowel_status    TEXT,                                  -- normal/constipation/diarrhea/not_yet

  -- 备注
  notes           TEXT,

  -- 记录元数据
  recorder_role   TEXT NOT NULL DEFAULT 'patient',       -- patient/family
  data_confidence TEXT NOT NULL DEFAULT 'verified',      -- verified/needs_confirmation
  data_quality_note TEXT,                                -- 数据质量备注

  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT now(),

  -- 同一天同一患者仅一条记录
  UNIQUE (patient_id, record_date)
);

CREATE INDEX idx_daily_records_patient_date ON tube_care.daily_records (patient_id, record_date DESC);

COMMENT ON TABLE tube_care.daily_records IS '每日记录主表（通用指标）';
```

### 2.4 `daily_record_tubes` — 每管每日引流数据（子表）

```sql
CREATE TABLE tube_care.daily_record_tubes (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  daily_record_id UUID NOT NULL REFERENCES tube_care.daily_records(id) ON DELETE CASCADE,
  tube_id         UUID NOT NULL REFERENCES tube_care.tube_info(id),
  drainage_volume INTEGER NOT NULL,                      -- 该管24h引流量(ml)
  fluid_color     TEXT,                                  -- clear/light_yellow/light_red/dark_red/turbid_yellow/turbid_green
  is_clear        BOOLEAN,                               -- 是否清澈（对应医院表格"是否清澈"）
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),

  -- 同一天同一管仅一条记录
  UNIQUE (daily_record_id, tube_id)
);

CREATE INDEX idx_daily_record_tubes_daily ON tube_care.daily_record_tubes (daily_record_id);

COMMENT ON TABLE tube_care.daily_record_tubes IS '每管每日引流数据（子表）';
```

### 2.5 `amylase_records` — 引流液淀粉酶检测记录

```sql
CREATE TABLE tube_care.amylase_records (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id      UUID NOT NULL REFERENCES tube_care.patients(id),
  daily_record_id UUID REFERENCES tube_care.daily_records(id), -- 关联当日记录
  test_date       DATE NOT NULL,                         -- 检测日期
  amylase_value   INTEGER NOT NULL,                      -- 淀粉酶值(U/L)
  normal_range    TEXT,                                  -- 参考范围，如"<125"
  lab_name        TEXT,                                  -- 检验机构
  report_photo_url TEXT,                                 -- 化验单照片
  notes           TEXT,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_amylase_patient_date ON tube_care.amylase_records (patient_id, test_date DESC);

COMMENT ON TABLE tube_care.amylase_records IS '引流液淀粉酶检测记录';
```

### 2.6 `tube_site_photos` — 管口照片

```sql
CREATE TABLE tube_care.tube_site_photos (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id      UUID NOT NULL REFERENCES tube_care.patients(id),
  daily_record_id UUID REFERENCES tube_care.daily_records(id),
  photo_url       TEXT NOT NULL,                         -- 云存储文件ID
  photo_date      DATE NOT NULL,
  notes           TEXT,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_site_photos_patient_date ON tube_care.tube_site_photos (patient_id, photo_date DESC);

COMMENT ON TABLE tube_care.tube_site_photos IS '管口照片';
```

### 2.7 `dashboard_snapshots` — 首页看板快照（读模型）

```sql
CREATE TABLE tube_care.dashboard_snapshots (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id      UUID NOT NULL REFERENCES tube_care.patients(id),
  snapshot_data   JSONB NOT NULL,                        -- 快照数据结构
  snapshot_date   DATE NOT NULL,
  computed_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  version         INTEGER NOT NULL DEFAULT 1,
  UNIQUE (patient_id, snapshot_date)
);

CREATE INDEX idx_snapshot_patient_date ON tube_care.dashboard_snapshots (patient_id, snapshot_date DESC);

COMMENT ON TABLE tube_care.dashboard_snapshots IS '首页看板快照（读模型）';

-- 快照数据结构 (snapshot_data JSONB)
-- {
--   "latest_record": {
--     "record_date": "2026-07-28",
--     "drainage_volume": 25,
--     "fluid_color": "clear",
--     "fluid_color_display": "清亮"
--   },
--   "recent_volumes": [30, 28, 25],
--   "recent_trend": "decreasing",
--   "removal_assessment": {
--     "level": "green",          -- green/yellow/red/insufficient_data
--     "level_display": "条件接近",
--     "criteria": [
--       {"key": "drainage_volume", "met": true, "days_met": 3, "required_days": 3},
--       {"key": "fluid_color", "met": true},
--       {"key": "fluid_nature", "met": true},
--       {"key": "amylase", "met": false, "checked": false},
--       {"key": "infection", "met": true},
--       {"key": "temperature", "met": true},
--       {"key": "tube_site", "met": true},
--       {"key": "abdominal_pain", "met": true}
--     ]
--   },
--   "recorded_today": true,
--   "recorded_yesterday": true,
--   "day_count": 15
-- }
```

### 2.8 `nurse_patient_relations` — 医护-患者关联

```sql
CREATE TABLE tube_care.nurse_patient_relations (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  nurse_user_id   TEXT NOT NULL,                         -- 医护微信openid
  patient_id      UUID NOT NULL REFERENCES tube_care.patients(id),
  relation_type   TEXT NOT NULL DEFAULT 'primary',       -- primary/supervising
  is_active       BOOLEAN NOT NULL DEFAULT true,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (nurse_user_id, patient_id)
);

CREATE INDEX idx_relation_nurse ON tube_care.nurse_patient_relations (nurse_user_id);
CREATE INDEX idx_relation_patient ON tube_care.nurse_patient_relations (patient_id);

COMMENT ON TABLE tube_care.nurse_patient_relations IS '医护-患者关联';
```

### 2.9 `contact_logs` — 医护联系记录

```sql
CREATE TABLE tube_care.contact_logs (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id      UUID NOT NULL REFERENCES tube_care.patients(id),
  nurse_user_id   TEXT NOT NULL,
  contact_type    TEXT NOT NULL,                         -- phone/wechat/followup
  contact_date    TIMESTAMPTZ NOT NULL,
  summary         TEXT,
  outcome         TEXT,                                  -- consulted/scheduled_visit/advised
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_contact_logs_patient ON tube_care.contact_logs (patient_id, contact_date DESC);

COMMENT ON TABLE tube_care.contact_logs IS '医护联系记录';
```

### 2.10 `kb_articles` — 科普文章

```sql
CREATE TABLE tube_care.kb_articles (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title           TEXT NOT NULL,
  summary         TEXT,
  content         TEXT NOT NULL,                         -- Markdown格式
  category_id     UUID REFERENCES tube_care.kb_categories(id),
  cover_url       TEXT,                                  -- 封面图
  status          TEXT NOT NULL DEFAULT 'draft',         -- draft/reviewed/published
  reviewer_name   TEXT,                                  -- 审核人
  references_text TEXT,                                  -- 参考文献
  view_count      INTEGER NOT NULL DEFAULT 0,
  favorite_count  INTEGER NOT NULL DEFAULT 0,
  tags            TEXT[],
  published_at    TIMESTAMPTZ,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_kb_category_status ON tube_care.kb_articles (category_id, status);
CREATE INDEX idx_kb_published ON tube_care.kb_articles (published_at DESC) WHERE status = 'published';

COMMENT ON TABLE tube_care.kb_articles IS '科普文章';
```

### 2.11 `kb_categories` — 文章分类

```sql
CREATE TABLE tube_care.kb_categories (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name            TEXT NOT NULL,
  slug            TEXT NOT NULL UNIQUE,
  description     TEXT,
  sort_order      INTEGER NOT NULL DEFAULT 0,
  icon            TEXT,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

COMMENT ON TABLE tube_care.kb_categories IS '文章分类';

-- 初始分类数据
-- INSERT INTO tube_care.kb_categories (name, slug, sort_order) VALUES
--   ('引流管护理', 'tube-care', 1),
--   ('管口护理', 'tube-site-care', 2),
--   ('饮食指导', 'diet-guide', 3),
--   ('活动指导', 'activity-guide', 4),
--   ('异常情况识别', 'warning-signs', 5),
--   ('拔管须知', 'removal-guide', 6),
--   ('复诊指南', 'followup-guide', 7);
```

### 2.12 `user_favorites` — 用户收藏

```sql
CREATE TABLE tube_care.user_favorites (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id         TEXT NOT NULL,
  article_id      UUID NOT NULL REFERENCES tube_care.kb_articles(id),
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (user_id, article_id)
);

CREATE INDEX idx_favorites_user ON tube_care.user_favorites (user_id);

COMMENT ON TABLE tube_care.user_favorites IS '用户收藏';
```

### 2.13 `care_bindings` — 照护绑定关系

```sql
CREATE TABLE tube_care.care_bindings (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id      UUID NOT NULL REFERENCES tube_care.patients(id),
  caregiver_user_id TEXT NOT NULL,                      -- 家属微信openid
  binding_code    TEXT NOT NULL,                         -- 绑定码（短码，方便患者分享）
  status          TEXT NOT NULL DEFAULT 'active',        -- active/revoked
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  revoked_at      TIMESTAMPTZ,
  UNIQUE (patient_id, caregiver_user_id)
);

CREATE INDEX idx_caregiver ON tube_care.care_bindings (caregiver_user_id);

COMMENT ON TABLE tube_care.care_bindings IS '照护绑定关系';
```

### 2.14 `user_consents` — 用户同意记录

```sql
CREATE TABLE tube_care.user_consents (
  id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id         TEXT NOT NULL,
  consent_type    TEXT NOT NULL,                         -- privacy_policy/data_collection
  consent_version TEXT NOT NULL,                         -- 同意书版本号
  consented_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (user_id, consent_type)
);

COMMENT ON TABLE tube_care.user_consents IS '用户同意记录';
```

---

## 3. 索引策略

| 表 | 索引 | 用途 |
|---|------|------|
| `daily_records` | `(patient_id, record_date DESC)` | 患者历史记录查询 |
| `daily_records` | `(patient_id, data_confidence)` | 数据质量筛选 |
| `daily_record_tubes` | `(daily_record_id)` | 按日查询各管数据 |
| `amylase_records` | `(patient_id, test_date DESC)` | 淀粉酶历史 |
| `tube_site_photos` | `(patient_id, photo_date DESC)` | 管口照片查询 |
| `dashboard_snapshots` | `(patient_id, snapshot_date DESC)` | 首页快照 |
| `nurse_patient_relations` | `(nurse_user_id)` | 医护患者列表 |
| `kb_articles` | `(published_at DESC) WHERE status = 'published'` | 已发布文章排序 |
| `user_favorites` | `(user_id)` | 我的收藏 |

### 边界查询强制

- 所有 `patient_id` 查询必须带 `user_id` 鉴权（通过 RLS 或 API 层）
- `daily_records` 按 `record_date` 范围查询，建议默认限制 90 天
- 首页快照最多取最近 1 条

---

## 4. RLS 安全策略

### 4.1 患者数据表 RLS

患者本人只能访问 `patients.user_id` 与当前 `auth.uid()`(openid) 匹配的数据。

```sql
-- 开启 RLS
ALTER TABLE tube_care.patients ENABLE ROW LEVEL SECURITY;
ALTER TABLE tube_care.daily_records ENABLE ROW LEVEL SECURITY;
ALTER TABLE tube_care.tube_info ENABLE ROW LEVEL SECURITY;
ALTER TABLE tube_care.amylase_records ENABLE ROW LEVEL SECURITY;
ALTER TABLE tube_care.tube_site_photos ENABLE ROW LEVEL SECURITY;

-- 患者策略：仅访问自己的数据
CREATE POLICY patient_self_access ON tube_care.patients
  FOR ALL
  USING (user_id = current_setting('request.jwt.claims', true)::json->>'sub');

CREATE POLICY record_self_access ON tube_care.daily_records
  FOR ALL
  USING (patient_id IN (
    SELECT id FROM tube_care.patients
    WHERE user_id = current_setting('request.jwt.claims', true)::json->>'sub'
  ));

-- 照护者策略：访问被绑定患者的数据
CREATE POLICY caregiver_access ON tube_care.daily_records
  FOR SELECT
  USING (patient_id IN (
    SELECT cb.patient_id FROM tube_care.care_bindings cb
    WHERE cb.caregiver_user_id = current_setting('request.jwt.claims', true)::json->>'sub'
    AND cb.status = 'active'
  ));

-- 医护策略：访问关联患者的数据
CREATE POLICY nurse_access ON tube_care.daily_records
  FOR SELECT
  USING (patient_id IN (
    SELECT npr.patient_id FROM tube_care.nurse_patient_relations npr
    WHERE npr.nurse_user_id = current_setting('request.jwt.claims', true)::json->>'sub'
    AND npr.is_active = true
  ));
```

---

## 5. 迁移脚本

迁移文件放在 `cloudfunctions/db-migrate/migrations/` 目录下，按时间戳编号：

```
cloudfunctions/db-migrate/migrations/
├── 001_create_schema_tube_care.sql
├── 002_create_patients.sql
├── 003_create_tube_info.sql
├── 004_create_daily_records.sql
├── 005_create_daily_record_tubes.sql
├── 006_create_amylase_records.sql
├── 007_create_tube_site_photos.sql
├── 008_create_dashboard_snapshots.sql
├── 009_create_nurse_patient_relations.sql
├── 010_create_contact_logs.sql
├── 011_create_kb_tables.sql
├── 012_create_care_bindings.sql
├── 013_create_user_consents.sql
├── 014_seed_kb_categories.sql
└── 015_enable_rls.sql
```

### 迁移管理云函数

```typescript
// cloudfunctions/db-migrate/index.ts
// 按序执行 migrations 目录下的 .sql 文件
// 已执行的迁移记录在 tube_care._migrations 表中
```
