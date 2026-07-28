# 小胰宝·带管护理君 — 设计 Token 清单

## 色彩系统

| Token | CSS变量 | 色值 | 用途 |
|-------|---------|------|------|
| `--brand-base` | `var(--brand-base)` | `#0052D9` | 主按钮、Tab选中、链接 |
| `--brand-light` | `var(--brand-light)` | `#E8F0FE` | 浅色背景（选中态） |
| `--brand-soft` | `var(--brand-soft)` | `#F5F8FF` | 更浅背景（来源块） |
| `--success` | `var(--success)` | `#4CAF50` | 绿色标记（条件接近） |
| `--warning` | `var(--warning)` | `#FFC107` | 黄色标记（需观察） |
| `--danger` | `var(--danger)` | `#F44336` | 红色标记（不建议） |
| `--neutral` | `var(--neutral)` | `#9E9E9E` | 灰色标记（数据不足） |
| `--bg-page` | `var(--bg-page)` | `#F5F5F5` | 页面背景 |
| `--bg-card` | `var(--bg-card)` | `#FFFFFF` | 卡片背景 |
| `--text-primary` | `var(--text-primary)` | `#1A1A1A` | 主文字 |
| `--text-secondary` | `var(--text-secondary)` | `#666666` | 次要文字 |
| `--text-hint` | `var(--text-hint)` | `#999999` | 提示文字 |
| `--border` | `var(--border)` | `#E5E5E5` | 分割线 |

## 字体系统

| Token | CSS变量 | 大小 | 用途 |
|-------|---------|------|------|
| `--text-xl` | `var(--text-xl)` | `36rpx` | 大数字（引流量） |
| `--text-lg` | `var(--text-lg)` | `32rpx` | 页面标题 |
| `--text-md` | `var(--text-md)` | `28rpx` | 正文、卡片内容 |
| `--text-sm` | `var(--text-sm)` | `24rpx` | 辅助信息、标签 |
| `--text-xs` | `var(--text-xs)` | `20rpx` | 极小文字 |

## 间距系统

| Token | CSS变量 | 值 | 用途 |
|-------|---------|-----|------|
| `--space-xs` | `var(--space-xs)` | `8rpx` | 极紧凑 |
| `--space-sm` | `var(--space-sm)` | `16rpx` | 紧凑 |
| `--space-md` | `var(--space-md)` | `24rpx` | 常规 |
| `--space-lg` | `var(--space-lg)` | `32rpx` | 宽松 |
| `--space-xl` | `var(--space-xl)` | `48rpx` | 极宽松 |
| `--space-page` | `var(--space-page)` | `32rpx` | 页面水平内边距 |

## 圆角

| Token | CSS变量 | 值 | 用途 |
|-------|---------|-----|------|
| `--radius-sm` | `var(--radius-sm)` | `8rpx` | 按钮、输入框 |
| `--radius-md` | `var(--radius-md)` | `12rpx` | 小卡片 |
| `--radius-lg` | `var(--radius-lg)` | `16rpx` | 常规卡片 |
| `--radius-xl` | `var(--radius-xl)` | `24rpx` | 大卡片 |

## 字体 Stack

```css
font-family: -apple-system, BlinkMacSystemFont, "PingFang SC",
  "Helvetica Neue", "Microsoft YaHei", sans-serif;
```
