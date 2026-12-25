// body-point-selector — 人体可视化选点通用组件
//
// 使用模式：
// 1. 外部传入 zones（区域定义）+ selectedIds（选中列表）
// 2. 组件渲染底图 + 热点
// 3. 点击触发 zoneselect 事件，父组件更新 selectedIds
//
// 抽取自: 小胰宝带管护理君 / miniprogram-demo.html / renderTubeGuide

Component({
  properties: {
    // 底图路径（必填）
    imageSrc: {
      type: String,
      value: '',
    },
    // 区域定义数组: [{ id, label, x, y, color?, meta? }]
    zones: {
      type: Array,
      value: [],
      observer: '_onZonesChange',
    },
    // 当前选中区域 ID 列表
    selectedIds: {
      type: Array,
      value: [],
      observer: '_onSelectionChange',
    },
    // 是否多选
    multiSelect: {
      type: Boolean,
      value: true,
    },
    // 热点大小（rpx）
    dotSize: {
      type: Number,
      value: 40,
    },
    // 选中态颜色
    activeColor: {
      type: String,
      value: '#176B52',
    },
    // 是否在图片下方显示标签列表
    showLabels: {
      type: Boolean,
      value: false,
    },
  },

  data: {
    _zoneStates: [], // 内部计算: [{ id, label, x, y, color, selected, disabled }]
  },

  lifetimes: {
    attached() {
      this._buildStates();
    },
  },

  methods: {
    /* ========================================================
     * 内部: zones + selectedIds → _zoneStates
     * ======================================================== */
    _buildStates() {
      const { zones, selectedIds, activeColor } = this.properties;
      const states = (zones || []).map((z) => {
        const isSelected =
          selectedIds && selectedIds.indexOf(z.id) >= 0;
        return {
          id: z.id,
          label: z.label || '',
          x: z.x != null ? z.x : 50,
          y: z.y != null ? z.y : 50,
          color: z.color || activeColor,
          meta: z.meta || {},
          selected: isSelected,
          disabled: z.disabled === true,
        };
      });
      this.setData({ _zoneStates: states });
    },

    _onZonesChange() {
      this._buildStates();
    },

    _onSelectionChange() {
      // 只需更新 selected 标记，不重建整个数组
      const { selectedIds } = this.properties;
      const updated = this.data._zoneStates.map((s) => ({
        ...s,
        selected: selectedIds && selectedIds.indexOf(s.id) >= 0,
      }));
      this.setData({ _zoneStates: updated });
    },

    /* ========================================================
     * 交互: 点击热点
     * ======================================================== */
    onZoneTap(e) {
      const { id } = e.currentTarget.dataset;
      if (!id) return;

      const zone = this.data._zoneStates.find((s) => s.id === id);
      if (zone && zone.disabled) return;

      const { selectedIds, multiSelect, zones } = this.properties;
      let nextIds;

      if (multiSelect) {
        nextIds = [...(selectedIds || [])];
        const idx = nextIds.indexOf(id);
        if (idx >= 0) {
          nextIds.splice(idx, 1);
        } else {
          nextIds.push(id);
        }
      } else {
        nextIds = selectedIds && selectedIds.indexOf(id) >= 0 ? [] : [id];
      }

      // 上报父组件 → 由父组件 setData 驱动再渲染
      this.triggerEvent('zoneselect', {
        zoneId: id,
        zone: zone || {},
        selectedIds: nextIds,
        zones,
      });
    },
  },
});
