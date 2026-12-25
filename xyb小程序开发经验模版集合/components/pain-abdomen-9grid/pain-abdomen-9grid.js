// pain-abdomen-9grid — 腹痛九宫格组件
// 基于 body-point-selector 通用组件，添加疼痛评分/频率/性质/描述
//
// 参考标准：
// - 腹部九区法 (9-Region Abdominal Division)
// - NRS 疼痛评分 (Numeric Rating Scale 0-10)
// - 患者端大白话文案（不展示医学可能病因）

const ABDOMEN_9_ZONES = [
  { id: 'right_upper',  label: '右上腹', x: 65, y: 25 },
  { id: 'epigastric',   label: '上腹部', x: 50, y: 22 },
  { id: 'left_upper',   label: '左上腹', x: 35, y: 25 },
  { id: 'right_mid',    label: '右中腹', x: 65, y: 50 },
  { id: 'umbilical',    label: '脐周',   x: 50, y: 48 },
  { id: 'left_mid',     label: '左中腹', x: 35, y: 50 },
  { id: 'right_lower',  label: '右下腹', x: 65, y: 72 },
  { id: 'suprapubic',   label: '下腹部', x: 50, y: 75 },
  { id: 'left_lower',   label: '左下腹', x: 35, y: 72 },
];

const PAIN_FREQUENCY_OPTIONS = [
  { value: 'continuous',      label: '持续疼痛' },
  { value: 'every_hour',      label: '每小时 1-2 次' },
  { value: 'every_few_hours', label: '每几小时 1 次' },
  { value: 'several_daily',   label: '每天几次' },
  { value: 'once_daily',      label: '每天 1 次' },
  { value: 'few_weekly',      label: '每周几次' },
  { value: 'occasional',      label: '偶尔' },
];

const PAIN_NATURE_OPTIONS = [
  { value: 'dull',     label: '钝痛' },
  { value: 'sharp',    label: '刺痛' },
  { value: 'cramping', label: '绞痛' },
  { value: 'burning',  label: '烧灼痛' },
  { value: 'pressing', label: '压迫痛' },
  { value: 'colicky',  label: '阵发性痛' },
];

const NRS_DESCRIPTIONS = [
  { min: 0, max: 0, label: '无痛', desc: '完全不痛' },
  { min: 1, max: 3, label: '轻度', desc: '有痛感但可忽略，不影响日常' },
  { min: 4, max: 6, label: '中度', desc: '疼痛明显，影响部分日常活动' },
  { min: 7, max: 9, label: '重度', desc: '疼痛剧烈，严重影响生活' },
  { min: 10, max: 10, label: '剧痛', desc: '无法忍受，需紧急处理' },
];

Component({
  properties: {
    // 腹部底图（可自定义替换）
    imageSrc: {
      type: String,
      value: '',
    },
    // 已选中区域 ID 列表
    selectedZoneIds: {
      type: Array,
      value: [],
    },
    // 疼痛详细数据: { [zoneId]: { frequency, nrs_score, pain_nature[], description } }
    painData: {
      type: Object,
      value: {},
      observer: '_onPainDataChange',
    },
  },

  data: {
    zones: ABDOMEN_9_ZONES,
    frequencyOptions: PAIN_FREQUENCY_OPTIONS,
    natureOptions: PAIN_NATURE_OPTIONS,
    nrsLabels: NRS_DESCRIPTIONS,
    // 当前展开编辑的区域（选中区域中展开详情的那一个）
    activeEditZoneId: '',
    // 当前编辑中的临时数据
    editFrequency: '',
    editNrsScore: 0,
    editNature: [],
    editDescription: '',
  },

  methods: {
    /* ========================================================
     * 来自 body-point-selector 的选中变更
     * ======================================================== */
    onZoneSelect(e) {
      const { zoneId, selectedIds } = e.detail;
      this.triggerEvent('zoneselect', { zoneId, selectedIds });

      // 如果新选中了区域，自动展开该区域的录入面板
      if (selectedIds.indexOf(zoneId) >= 0) {
        this._openPainEditor(zoneId);
      } else if (this.data.activeEditZoneId === zoneId) {
        // 取消选中时关闭编辑面板
        this.setData({ activeEditZoneId: '' });
      }
    },

    /* ========================================================
     * 疼痛编辑面板
     * ======================================================== */
    _openPainEditor(zoneId) {
      const existing = this.properties.painData && this.properties.painData[zoneId];
      this.setData({
        activeEditZoneId: zoneId,
        editFrequency: existing ? existing.frequency : '',
        editNrsScore: existing ? existing.nrs_score : 0,
        editNature: existing ? (existing.pain_nature || []) : [],
        editDescription: existing ? existing.description || '' : '',
      });
    },

    onFrequencyChange(e) {
      this.setData({ editFrequency: e.detail.value });
      this._emitPainUpdate();
    },

    onNrsChange(e) {
      this.setData({ editNrsScore: parseInt(e.detail.value, 10) || 0 });
      this._emitPainUpdate();
    },

    onNatureToggle(e) {
      const { value } = e.currentTarget.dataset;
      if (!value) return;
      let arr = [...this.data.editNature];
      const idx = arr.indexOf(value);
      if (idx >= 0) {
        arr.splice(idx, 1);
      } else {
        arr.push(value);
      }
      this.setData({ editNature: arr });
      this._emitPainUpdate();
    },

    onDescriptionBlur(e) {
      this.setData({ editDescription: e.detail.value || '' });
      this._emitPainUpdate();
    },

    /* 根据当前 NRS 分数获取等级文案 */
    getNrsLabel() {
      const nrs = this.data.editNrsScore;
      const found = NRS_DESCRIPTIONS.find(
        (d) => nrs >= d.min && nrs <= d.max
      );
      return found || { label: '', desc: '' };
    },

    _emitPainUpdate() {
      const zoneId = this.data.activeEditZoneId;
      if (!zoneId) return;
      this.triggerEvent('painupdate', {
        zoneId,
        painEntry: {
          frequency: this.data.editFrequency,
          nrs_score: this.data.editNrsScore,
          pain_nature: this.data.editNature,
          description: this.data.editDescription,
        },
      });
    },

    _onPainDataChange() {
      // 外部 painData 变更时，刷新当前编辑面板
      if (this.data.activeEditZoneId) {
        this._openPainEditor(this.data.activeEditZoneId);
      }
    },
  },
});
