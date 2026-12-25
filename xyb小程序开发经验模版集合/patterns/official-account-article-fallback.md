# 小程序公众号文章三段式打开策略

> **可复用模式** · 微信小程序打开公众号文章的最佳实践  
> **来源项目**：小胰宝·营养管家（PancreaPal Nutrition）  
> **版本**：v2.0（最终版，含 web-view 跳板）  
> **关键词**：公众号文章、openOfficialAccountArticle、web-view、三段式、降级、兼容性

---

## 适用场景

- 小程序内需要展示微信公众号文章列表
- 文章类型混编（公众号文章 + 自写 Markdown 文章）
- 需要兼容不同基础库版本、不同主体类型的文章打开方案
- 不希望将公众号文章改成普通详情页渲染（保留微信原生阅读体验）

## 问题背景

微信小程序打开公众号文章有以下方案，各有严格限制：

| 方案 | 要求 | 说明 |
|------|------|------|
| `wx.openOfficialAccountArticle` | 小程序与公众号**同主体**关联 | 最佳体验，但非所有环境/基础库都可用 |
| `<web-view>` 跳板页 | 小程序业务域名白名单 | 企业主体可用；个人主体无此配置入口 |
| 复制链接 + 浏览器打开 | 无限制 | 兜底方案，体验最差但 100% 可用 |

## 核心原则

1. **公众号文章必须保留微信原生打开能力**，不得将公众号文章直接改成普通 Markdown 详情页
2. 公众号文章只保存和传递原文 URL，不在小程序内伪造或复制公众号正文
3. 降级路径是 `/pages/webview/index`，**不是** `pages/knowledge-detail/index`
4. 普通 Markdown 文章与公众号文章的打开路径必须保持区分

---

## 推荐方案：三段式打开策略

```
用户点击文章
  ├─ type === 'official-account' ?
  │   ├─ 第一段: wx.openOfficialAccountArticle(url)  ← 优先原生打开
  │   │   └─ 成功 → 微信原生公众号文章页
  │   ├─ 第二段: !wx.openOfficialAccountArticle 不存在? → web-view 跳板
  │   │   └─ /pages/webview/index?url=...&title=...
  │   └─ 第三段: openOfficialAccountArticle fail → web-view 降级
  │       └─ 不留在空白页，不走普通详情页
  └─ type === 'markdown' ?
      └─ /pages/knowledge-detail/index  ← 本地 Markdown 渲染
```

---

## 完整实现代码

### 1. 知识页入口（`pages/knowledge/index.js`）

```javascript
openArticle(e) {
  const id = e.currentTarget.dataset.id;
  const article = this.data.articles.find(a => a.id === id);
  if (!article) return;

  // 公众号文章 → 优先微信原生打开
  if (article.type === 'official-account' && article.url) {
    this.openOfficialAccountArticle(article);
    return;
  }

  // Markdown 文章 → 普通详情页渲染
  getApp().globalData._knowledgeArticle = article;
  wx.navigateTo({ url: `/pages/knowledge-detail/index?id=${id}` });
},

openOfficialAccountArticle(article) {
  // 不支持 wx.openOfficialAccountArticle → 降级 web-view
  if (!wx.openOfficialAccountArticle) {
    this.openArticleWebview(article);
    return;
  }

  wx.openOfficialAccountArticle({
    url: article.url,
    success: () => console.log('公众号文章打开成功', article.title),
    fail: (err) => {
      console.error('打开公众号文章失败，改用 web-view', err);
      this.openArticleWebview(article);
    },
  });
},

openArticleWebview(article) {
  wx.navigateTo({
    url: `/pages/webview/index?url=${encodeURIComponent(article.url)}&title=${encodeURIComponent(article.title)}`,
  });
},
```

### 2. WebView 跳板页（`pages/webview/index.js`）

```javascript
Page({
  data: {
    url: '',
    title: '正在打开文章',
    loading: true,
    error: false,
  },

  onLoad(options) {
    const url = decodeURIComponent(options.url || '');
    const title = decodeURIComponent(options.title || '正在打开文章');

    if (!url) {
      this.setData({ loading: false, error: true, title: '链接无效' });
      return;
    }

    this.setData({ url, title });

    // 3 秒后 loading 消失
    setTimeout(() => {
      if (!this.data.error) {
        this.setData({ loading: false });
      }
    }, 3000);
  },

  onWebviewError(e) {
    console.error('跳板页加载失败', e.detail);
    this.setData({ loading: false, error: true });
  },

  /** 兜底：复制链接 */
  onCopyLink() {
    wx.setClipboardData({
      data: this.data.url,
      success: () => {
        wx.showToast({ title: '链接已复制，请到浏览器粘贴打开', icon: 'none', duration: 2500 });
      },
    });
  },
});
```

### 3. WebView 跳板页模板（`pages/webview/index.wxml`）

```xml
<block wx:if="{{!error}}">
  <web-view src="{{url}}" binderror="onWebviewError">
    <view class="loading-mask" wx:if="{{loading}}">
      <view class="loading-box">
        <view class="loading-spinner"></view>
        <view class="loading-text">正在打开文章…</view>
      </view>
    </view>
  </web-view>
</block>

<block wx:else>
  <view class="error-page">
    <view class="error-icon">📄</view>
    <view class="error-title">打开失败</view>
    <view class="error-desc">请点击下方按钮复制链接，到浏览器中打开</view>
    <view class="error-btn" bindtap="onCopyLink">复制文章链接</view>
  </view>
</block>
```

WebView 跳板页职责：
- 使用 `<web-view src="{{url}}">` 在微信内置浏览器中打开公众号原文链接
- 加载失败时展示错误兜底页，提供「复制链接」按钮
- 通过 URL 参数 `url` 和 `title` 传递文章信息

---

## 文章数据源

公众号文章通过云函数 `articles.js` 管理，文章类型区分：

```javascript
// cloudbase/functions/api/handlers/articles.js

const ARTICLES = [
  {
    id: 'article-1',
    type: 'official-account',  // 公众号文章
    url: 'https://mp.weixin.qq.com/s/xxxxxx',
    title: '胰腺术后饮食指南',
    desc: '术后不同阶段的饮食建议与注意事项',
    tags: ['饮食', '术后'],
    difficulty: 2,
  },
  {
    id: 'article-2',
    type: 'markdown',  // Markdown 文章
    content: '# 如何记录饮食\n\n...',
    title: '饮食记录方法',
    desc: '学会正确记录每日摄入',
    tags: ['工具'],
    difficulty: 1,
  },
];
```

### 新增公众号文章流程

**无需修改小程序端代码**，只需在云函数 `articles.js` 中：
1. 新增文章对象，设置 `type: 'official-account'`
2. 填入有效 `url`（微信公众号文章链接）
3. 填入标题、摘要、标签、难度等元数据
4. 重新部署云函数即可生效

所有公众号文章统一走三段式打开策略。

---

## 三条路径验证清单

修改知识文章点击逻辑时，必须同时验证以下三条路径：

```
[ ] 路径 A: 原生打开成功 → wx.openOfficialAccountArticle success
[ ] 路径 B: 环境不支持 → !wx.openOfficialAccountArticle → 降级 web-view
[ ] 路径 C: 原生调用失败 → wx.openOfficialAccountArticle fail → 降级 web-view
[ ] 路径 D: web-view 加载失败 → error 兜底页 → 复制链接
```

---

## 关键教训

1. `wx.openOfficialAccountArticle` 并非所有开发环境、基础库或文章链接都可用，必须保留 web-view 作为兼容性兜底
2. 降级路径是 `/pages/webview/index`，不是 `pages/knowledge-detail/index`；否则丢失公众号原文打开能力
3. 公众号文章只保存和传递原文 URL，不在小程序内伪造或复制公众号正文
4. 打开失败时应给出真实错误态并走 web-view 兜底，不静默失败
5. 个人主体小程序后台**不存在**「业务域名」配置项，web-view 在企业/组织主体下才可用

---

## 平台差异速查

| 主体类型 | `openOfficialAccountArticle` | `web-view` | 文章打开体验 |
|----------|:---:|:---:|------|
| 个人 | 需同主体认证 | ❌ | 只走路径 B/C → 复制链接兜底 |
| 企业 | ✅ | ✅ | 路径 A/B/C 全覆盖 |
| 组织 | ✅ | ✅ | 路径 A/B/C 全覆盖 |

---

> 小胰宝·营养管家 实战验证，knowledge 页 12 篇文章（10 篇公众号 + 2 篇 Markdown）全部走三段式。
