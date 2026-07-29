# 开发规范文档 — 可复用组件与交互模式

> 版本: v1.0 | 日期: 2026-07-29 | 基于 miniprogram-demo.html 与 admin-demo.html 实践提炼

---

## 一、底部导航栏（Tab Bar）

### 1.1 结构规范

```html
<view class="tab-bar">
  <view class="tab-item {{activeTab === 'home' ? 'active' : ''}}" bind:tap="switchTab" data-tab="home">
    <image class="tab-icon" src="/icons/home-line.svg" />
    <text class="tab-label">首页</text>
  </view>
  <!-- ... -->
</view>
```

### 1.2 图标规范

- **风格**：Microsoft Fluent 风格，单一颜色，线条风格（stroke-based）
- **格式**：SVG 内联 或 SVG 文件，使用 `stroke="currentColor" stroke-width="1.75"`
- **尺寸**：24×24px（底部栏），统一 viewBox="0 0 24 24"
- **颜色继承**：图标颜色通过 `currentColor` 继承父元素文字颜色，active 态改变父元素 `color` 即可

### 1.3 常用图标 SVG 模板

| 功能 | 图标 |
|------|------|
| 首页 | `<path d="M3 9.5L12 3l9 6.5V20a1 1 0 01-1 1H4a1 1 0 01-1-1V9.5z"/>` |
| 历史 | `<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>` |
| 添加 | `<circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="16"/><line x1="8" y1="12" x2="16" y2="12"/>` |
| 趋势 | `<polyline points="3 17 9 11 13 15 21 7"/><polyline points="17 7 21 7 21 11"/>` |
| 我的 | `<circle cx="12" cy="8" r="4"/><path d="M4 20c0-4 3.6-7 8-7s8 3 8 7"/>` |

### 1.4 CSS 关键样式

```css
.tab-bar {
  display: flex;
  justify-content: space-around;
  align-items: center;
  height: 50px;
  background: var(--surface);
  border-top: 1px solid var(--border);
  padding-bottom: env(safe-area-inset-bottom);
}
.tab-item { display: flex; flex-direction: column; align-items: center; gap: 2px; }
.tab-item .tab-icon { width: 24px; height: 24px; }
.tab-item.active .tab-icon { color: var(--brand); }
```

---

## 二、图片上传组件

### 2.1 功能规范

- 支持多图上传（建议 1-4 张）
- 支持拍照（`capture="environment"`）和相册选择
- 上传后显示缩略图预览，可单张删除
- 图片以 base64 存储在表单数据中

### 2.2 结构模板

```html
<!-- 上传区域 -->
<view class="photo-upload-area">
  <view class="photo-preview-wrap" wx:for="{{photos}}" wx:key="index">
    <image class="photo-preview" src="{{item}}" mode="aspectFill" />
    <view class="photo-remove" bind:tap="removePhoto" data-index="{{index}}">×</view>
  </view>
  <view class="photo-upload-btn" bind:tap="choosePhoto" wx:if="{{photos.length < 4}}">
    <text>+</text>
    <text>上传照片</text>
  </view>
</view>
```

### 2.3 JS 逻辑模板

```typescript
// 选图
choosePhoto() {
  wx.chooseMedia({
    count: 4 - this.data.photos.length,
    mediaType: ['image'],
    sourceType: ['album', 'camera'],
    success: (res) => {
      const newPhotos = res.tempFiles.map(f => f.tempFilePath);
      this.setData({ photos: [...this.data.photos, ...newPhotos] });
    }
  });
},

// 删除
removePhoto(e: WechatMiniprogram.TouchEvent) {
  const index = e.currentTarget.dataset.index;
  const photos = [...this.data.photos];
  photos.splice(index, 1);
  this.setData({ photos });
},

// 重置
resetPhotos() {
  this.setData({ photos: [] });
}
```

### 2.4 CSS 关键样式

```css
.photo-upload-area { display: flex; flex-wrap: wrap; gap: 12rpx; }
.photo-preview-wrap { position: relative; width: 160rpx; height: 160rpx; border-radius: 12rpx; overflow: hidden; }
.photo-preview { width: 100%; height: 100%; }
.photo-remove {
  position: absolute; top: 0; right: 0;
  width: 40rpx; height: 40rpx;
  background: rgba(0,0,0,0.5); color: #fff;
  border-radius: 0 12rpx 0 12rpx;
  display: flex; align-items: center; justify-content: center;
  font-size: 28rpx;
}
.photo-upload-btn {
  width: 160rpx; height: 160rpx; border: 2rpx dashed var(--border);
  border-radius: 12rpx;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  color: var(--ink-tertiary); font-size: 24rpx; gap: 8rpx;
}
```

### 2.5 提交流程

- 记录表单提交时，将 `photos` 数组序列化为 base64 一并提交
- 表单重置（新增/编辑）时调用 `resetPhotos()`
- 服务端接收后上传至 CloudBase 云存储，返回 fileID 存入数据库

---

## 三、弹窗组件规范

### 3.1 弹窗分类

| 类型 | 适用场景 | 动画 |
|------|---------|------|
| **底部弹出 (Bottom Sheet)** | 隐私协议、操作菜单、筛选面板 | 从底部滑入 (`translateY`) |
| **居中对话框 (Modal Card)** | 确认操作、删除警告、提示信息 | 缩放弹出 (`scale`) |

### 3.2 底部弹出 (Bottom Sheet) 模板

```html
<!-- 遮罩层 -->
<view class="modal-overlay {{show ? 'show' : ''}}" bind:tap="hideModal">
  <!-- 底部面板 -->
  <view class="modal-sheet {{show ? 'show' : ''}}" catch:tap="">
    <!-- 拖拽手柄 -->
    <view class="sheet-handle"></view>
    <!-- 标题 -->
    <view class="sheet-title">标题</view>
    <!-- 可滚动内容区 -->
    <scroll-view class="sheet-body" scroll-y>
      <!-- 内容 -->
    </scroll-view>
    <!-- 底部按钮区 -->
    <view class="sheet-actions">
      <button class="btn-cancel" bind:tap="onCancel">取消</button>
      <button class="btn-confirm" bind:tap="onConfirm" disabled="{{!agreed}}">确认</button>
    </view>
  </view>
</view>
```

**CSS 关键样式**：

```css
.modal-overlay {
  position: fixed; inset: 0; z-index: 500;
  background: rgba(0,0,0,0.45);
  opacity: 0; pointer-events: none;
  transition: opacity 0.25s;
}
.modal-overlay.show { opacity: 1; pointer-events: auto; }

.modal-sheet {
  position: absolute; bottom: 0; left: 0; right: 0;
  background: #fff;
  border-radius: 24rpx 24rpx 0 0;
  max-height: 70vh;
  display: flex; flex-direction: column;
  transform: translateY(100%);
  transition: transform 0.3s cubic-bezier(0.32, 0.72, 0, 1);
}
.modal-sheet.show { transform: translateY(0); }

.sheet-handle {
  width: 36px; height: 5px; background: #D2D2D7;
  border-radius: 3px; margin: 12px auto 16px;
}
.sheet-title { font-size: 17px; font-weight: 600; text-align: center; padding: 0 24px 12px; }
.sheet-body { flex: 1; padding: 0 24px; font-size: 14px; line-height: 1.8; color: var(--ink-secondary); }
.sheet-actions { display: flex; gap: 12px; padding: 16px 24px; padding-bottom: calc(16px + env(safe-area-inset-bottom)); }
```

### 3.3 居中对话框 (Modal Card) 模板

```html
<view class="modal-overlay {{show ? 'show' : ''}}" bind:tap="hideModal">
  <view class="modal-card {{show ? 'show' : ''}}" catch:tap="">
    <view class="modal-icon danger">⚠️</view>
    <view class="modal-title">{{modalTitle}}</view>
    <view class="modal-desc">{{modalDesc}}</view>
    <view class="modal-actions">
      <button class="btn-cancel" bind:tap="onCancel">取消</button>
      <button class="btn-danger" bind:tap="onConfirm">确认删除</button>
    </view>
  </view>
</view>
```

**CSS 关键样式**：

```css
.modal-card {
  background: #fff; border-radius: 16px;
  padding: 28px 24px 20px;
  width: 320px; max-width: 85vw;
  transform: scale(0.92);
  transition: transform 0.2s cubic-bezier(0.32, 0.72, 0, 1);
}
.modal-overlay.show .modal-card { transform: scale(1); }

.modal-icon {
  width: 48px; height: 48px; border-radius: 12px;
  margin: 0 auto 16px;
  display: flex; align-items: center; justify-content: center;
  font-size: 22px;
}
.modal-icon.danger { background: rgba(211,47,47,0.08); color: var(--danger); }

.modal-title { font-size: 17px; font-weight: 700; text-align: center; margin-bottom: 8px; }
.modal-desc { font-size: 13px; color: var(--muted); text-align: center; line-height: 1.6; margin-bottom: 20px; }
.modal-actions { display: flex; gap: 10px; }
.modal-actions button {
  flex: 1; padding: 10px; border-radius: 10px;
  font-size: 14px; font-weight: 600; border: none;
}
```

### 3.4 弹窗 JS 通用模式

```typescript
// 状态管理
data: {
  modalShow: false,
  agreed: false,  // 底部弹窗复选框
}

// 显示/隐藏
showModal() { this.setData({ modalShow: true }); },
hideModal() { this.setData({ modalShow: false }); },

// 复选框联动（整行可点）
toggleAgree() { this.setData({ agreed: !this.data.agreed }); },

// 确认/取消
onConfirm() {
  if (!this.data.agreed) return;
  // 业务逻辑
  this.hideModal();
},
onCancel() { this.hideModal(); }
```

---

## 四、一键授权流程

### 4.1 流程设计

```
用户点击「一键授权」
  → 调用 wx.getUserProfile / wx.getPhoneNumber
  → 获取头像、昵称、手机号
  → 写入用户档案
  → 标记 authStatus = 'authorized'
  → 页面 UI 更新为已授权态
```

### 4.2 UI 组件模板

```html
<!-- 未授权态 -->
<view class="auth-card" wx:if="{{!authorized}}">
  <view class="auth-icon">🔒</view>
  <view class="auth-title">微信一键授权</view>
  <view class="auth-desc">授权后可记录和管理您的护理数据</view>
  <button class="auth-btn" bind:tap="quickAuth">一键授权</button>
</view>

<!-- 已授权态 -->
<view class="auth-card authorized" wx:else>
  <view class="auth-icon">✅</view>
  <view class="auth-title">已授权</view>
  <view class="auth-desc">{{userName}} · {{phoneNumber}}</view>
</view>
```

### 4.3 JS 逻辑

```typescript
quickAuth() {
  wx.showLoading({ title: '授权中...' });
  // 模拟微信授权流程
  wx.getUserProfile({
    desc: '用于完善患者资料',
    success: (res) => {
      const userInfo = res.userInfo;
      this.setData({
        authorized: true,
        userName: userInfo.nickName,
        avatarUrl: userInfo.avatarUrl,
      });
      // 可选：记录授权日志
      this.recordAuth('wechat');
    },
    fail: () => {
      wx.showToast({ title: '授权已取消', icon: 'none' });
    },
    complete: () => wx.hideLoading()
  });
}
```

### 4.4 授权记录数据结构

```typescript
interface IAuthRecord {
  type: 'privacy' | 'wechat' | 'phone';  // 授权类型
  label: string;                           // 展示名称
  status: 'granted' | 'revoked';           // 状态
  time: string;                            // ISO 时间
  detail: string;                          // 详情描述
}
```

**典型记录**：
```json
[
  { "type": "privacy", "label": "数据隐私授权", "status": "granted", "time": "2026-07-25 10:15", "detail": "同意《用户协议》和《隐私政策》" },
  { "type": "wechat",  "label": "微信一键授权", "status": "granted", "time": "2026-07-25 10:18", "detail": "获取微信头像、昵称、手机号" },
  { "type": "phone",   "label": "手机号绑定",   "status": "granted", "time": "2026-07-25 10:18", "detail": "绑定手机 138****5678" }
]
```

---

## 五、数据隐私授权弹窗

### 5.1 规范要点

- 使用**底部弹出 (Bottom Sheet)** 样式
- 内容区必须包含可滚动的隐私政策全文
- 必须包含复选框「我已阅读并同意」+ 整行可点击
- 确认按钮在未勾选时置灰不可点击
- 用户点击「暂不同意」仅关闭弹窗，不记录授权
- 用户点击「同意并授权」后记录 `privacyConsented = true`，后续不再弹出

### 5.2 隐私政策内容模块

1. **信息收集说明**：收集哪些数据、用途
2. **数据使用说明**：数据如何被使用
3. **数据安全保护**：加密、存储、访问控制
4. **用户权利**：查看、修改、删除、导出数据
5. **免责声明**：本工具为辅助工具，不替代医生诊断

### 5.3 完整模板

```html
<view class="modal-overlay {{showPrivacy ? 'show' : ''}}" bind:tap="hidePrivacyModal">
  <view class="modal-sheet {{showPrivacy ? 'show' : ''}}" catch:tap="">
    <view class="sheet-handle"></view>
    <view class="sheet-title">数据隐私授权</view>
    <scroll-view class="sheet-body" scroll-y>
      <view class="policy-section">
        <view class="policy-heading">一、信息收集说明</view>
        <view class="policy-text">...</view>
      </view>
      <view class="policy-section">
        <view class="policy-heading">二、数据使用说明</view>
        <view class="policy-text">...</view>
      </view>
      <!-- ... -->
    </scroll-view>
    <!-- 复选框 -->
    <view class="agree-row" bind:tap="toggleAgree">
      <view class="checkbox {{agreed ? 'checked' : ''}}">
        <text wx:if="{{agreed}}">✓</text>
      </view>
      <text>我已阅读并同意《用户协议》和《隐私政策》</text>
    </view>
    <!-- 按钮 -->
    <view class="sheet-actions">
      <button class="btn-cancel" bind:tap="rejectPrivacy">暂不同意</button>
      <button class="btn-confirm" bind:tap="acceptPrivacy" disabled="{{!agreed}}">同意并授权</button>
    </view>
  </view>
</view>
```

### 5.4 复选框样式

```css
.agree-row {
  display: flex; align-items: center; gap: 10px;
  padding: 12px 24px; cursor: pointer;
  font-size: 13px; color: var(--ink-secondary);
}
.checkbox {
  width: 20px; height: 20px; border-radius: 4px;
  border: 2px solid var(--border-strong);
  display: flex; align-items: center; justify-content: center;
  font-size: 12px; color: #fff; flex-shrink: 0;
}
.checkbox.checked {
  background: var(--brand); border-color: var(--brand);
}
```

---

## 六、删除数据确认弹窗

### 6.1 设计原则

- 使用**居中对话框**，避免误触
- 明确列出将要删除的内容及数量
- 强调「此操作不可撤销」
- 提供「取消」和「确认删除」两个按钮
- 确认删除按钮使用危险色（红色）
- 删除后展示成功提示，自动返回列表页

### 6.2 模板

```html
<view class="modal-overlay {{showDelete ? 'show' : ''}}" bind:tap="hideDeleteModal">
  <view class="modal-card" catch:tap="">
    <view class="modal-icon danger">⚠️</view>
    <view class="modal-title">确认删除患者数据</view>
    <view class="modal-desc">
      确定要删除患者 <strong>{{deleteTarget.name}}</strong> 的全部数据吗？
      · 每日记录 {{deleteTarget.recordCount}} 条
      · 授权记录 {{deleteTarget.authCount}} 条
      · 管口照片及附件
      · 随访任务记录
      <text style="color: var(--danger);">此操作不可撤销。</text>
    </view>
    <view class="modal-actions">
      <button class="btn-cancel" bind:tap="hideDeleteModal">取消</button>
      <button class="btn-danger" bind:tap="executeDelete">确认删除</button>
    </view>
  </view>
</view>
```

### 6.3 JS 逻辑

```typescript
confirmDelete(patient: IPatient) {
  this.setData({
    showDelete: true,
    deleteTarget: {
      name: patient.name,
      recordCount: patient.records.length,
      authCount: patient.authRecords?.length || 0,
    },
    pendingDeleteId: patient.id,
  });
},

async executeDelete() {
  if (!this.data.pendingDeleteId) return;
  try {
    await api.deletePatientData(this.data.pendingDeleteId);
    wx.showToast({ title: '数据已删除', icon: 'success' });
    this.hideDeleteModal();
    // 刷新列表 + 清空详情
    this.loadPatientList();
    this.clearDetail();
  } catch (e) {
    wx.showToast({ title: '删除失败，请重试', icon: 'error' });
  }
}
```

---

## 七、授权记录展示表格

### 7.1 用途

在用户详情/医护端患者详情中展示授权记录，包括隐私授权、微信授权、手机号绑定等。

### 7.2 模板

```html
<view class="section">
  <view class="section-title">🔐 授权记录</view>
  <view wx:if="{{authRecords.length === 0}}" class="empty-tip">暂无授权记录</view>
  <view wx:else class="auth-records-table">
    <view class="art-header">
      <text class="art-col type">授权类型</text>
      <text class="art-col status">状态</text>
      <text class="art-col time">时间</text>
      <text class="art-col detail">详情</text>
    </view>
    <view class="art-row" wx:for="{{authRecords}}" wx:key="index">
      <view class="art-col type">
        <view class="auth-type-tag {{item.type}}">{{item.label}}</view>
      </view>
      <view class="art-col status">
        <text class="status-{{item.status}}">{{item.status === 'granted' ? '✅ 已授权' : '❌ 已撤销'}}</text>
      </view>
      <view class="art-col time">{{item.time}}</view>
      <view class="art-col detail">{{item.detail}}</view>
    </view>
  </view>
</view>
```

### 7.3 类型标签样式

| type | 背景色 | 文字色 |
|------|--------|--------|
| `wechat` | rgba(46,125,50,0.08) | var(--accent) |
| `privacy` | rgba(33,150,243,0.08) | #2196F3 |
| `phone` | rgba(255,152,0,0.08) | #FF9800 |

---

## 八、通用交互模式总结

### 8.1 Toast 提示

```typescript
// 成功
wx.showToast({ title: '操作成功', icon: 'success' });
// 失败
wx.showToast({ title: '操作失败，请重试', icon: 'error' });
// 纯文字
wx.showToast({ title: '请先同意隐私政策', icon: 'none' });
```

### 8.2 Loading 状态

```typescript
wx.showLoading({ title: '加载中...' });
// ... 异步操作 ...
wx.hideLoading();
```

### 8.3 按钮状态联动

```html
<!-- 确认按钮依赖复选框 -->
<button disabled="{{!agreed}}" class="{{agreed ? 'btn-primary' : 'btn-disabled'}}" bind:tap="onConfirm">
  同意并授权
</button>
```

### 8.4 空状态展示

```html
<view wx:if="{{list.length === 0}}" class="empty-state">
  <view class="empty-icon">📋</view>
  <view class="empty-text">暂无数据</view>
</view>
```

### 8.5 数据重置时机

| 场景 | 需要重置的状态 |
|------|---------------|
| 打开新增表单 | `photos`, `formData`, `agreed` |
| 切换患者详情 | 详情面板内容 |
| 弹窗关闭 | `pendingDeleteId`, `modalShow` |
| 页面 onShow | 列表数据重新拉取 |

---

## 九、命名约定

### 9.1 CSS 类名

- 组件前缀：`modal-`, `sheet-`, `auth-`, `photo-`, `tab-`
- 状态后缀：`-overlay`, `-card`, `-sheet`, `-actions`
- 修饰符：`.active`, `.show`, `.checked`, `.disabled`

### 9.2 事件命名

- 弹窗：`showXxxModal`, `hideXxxModal`, `acceptXxx`, `rejectXxx`
- 表单：`triggerPhotoUpload`, `handlePhotoSelect`, `removePhoto`, `resetPhotos`
- 删除：`confirmDelete`, `executeDelete`, `hideDeleteModal`
- 授权：`quickAuth`, `toggleAgree`, `acceptPrivacy`, `rejectPrivacy`

### 9.3 数据字段

- `photos: string[]` — 照片 base64 数组
- `privacyConsented: boolean` — 隐私是否已同意
- `authorized: boolean` — 微信是否已授权
- `agreed: boolean` — 当前弹窗复选框状态
- `pendingDeleteId: string` — 待删除项 ID
- `authRecords: IAuthRecord[]` — 授权记录列表

---

## 十、与项目现有规范的衔接

本规范是对 `AGENTS.md` 中编码规范的补充，专注于前端交互组件模式。与现有规范的兼容点：

- **枚举映射**：授权类型、弹窗状态等枚举统一在 `common/enums.ts` 维护
- **颜色 Token**：所有颜色使用 CSS 变量，禁止硬编码
- **安全区域**：底部弹窗必须适配 `safe-area-inset-bottom`
- **事件绑定**：统一使用 `bind:tap` 格式
- **语言风格**：弹窗文案遵循「大白话优先」「不惊吓」「不承诺」原则
