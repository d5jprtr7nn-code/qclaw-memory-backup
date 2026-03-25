---
name: wechat-article-publisher
description: 微信公众号文章一键发布技能。支持：AI生成封面图、HTML全内联样式排版、开启原创/赞赏/个人观点声明、直接发布到草稿箱。Use when user mentions "发公众号", "写文章发布", "公众号推文", "wechat article", "post to wechat"。
version: 1.0.0
author: qingfeng
metadata:
  openclaw:
    requires:
      anyBins:
        - bun
        - python3
      pythonPackages:
        - Pillow
---

# 微信公众号文章发布技能

## 🎯 适用场景

- 用户要发布文章到微信公众号
- 用户要写推文 / 公众号文章
- 用户要生成封面图 + 发布草稿箱
- 用户要开启原创 / 赞赏 / 个人观点声明

---

## 📁 脚本目录

**确定本 SKILL.md 所在目录为 `{baseDir}`**，所有脚本从这里引用：

| 脚本 | 用途 |
|------|------|
| `{baseDir}/scripts/make_cover.py` | 生成文章封面图（900×500px） |
| `{baseDir}/scripts/publish.ts` | 发布文章到公众号草稿箱 |

---

## 🚀 完整工作流程

### 第一步：准备文章 HTML

文章必须使用**全内联样式**（微信剥离 `<style>` 标签）。

**规范：**
- 所有样式写在 `style=""` 属性里，不使用 `<style>` 标签
- 主色调：绿色 `#27ae60` / `#2ecc71`
- 字体：`-apple-system,'PingFang SC','Microsoft YaHei',sans-serif`
- 最大宽度：`680px`，居中显示
- 正文字号：`16px`，行高 `1.9`，段落缩进 `2em`

**标准结构：**

```html
<body style="margin:0;padding:0;background:#f5f5f5;font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;">
<div style="max-width:680px;margin:0 auto;background:#fff;">

  <!-- 封面卡片 -->
  <div style="background:#fff;border:1px solid #e8e8e8;border-radius:12px 12px 0 0;padding:24px;">
    <!-- INSIGHT 标签 + 日期 -->
    <!-- 标题区域 -->
    <!-- 缩略图 emoji 或图片 -->
  </div>

  <!-- 作者栏（绿底） -->
  <div style="background:#27ae60;padding:12px 24px;border-radius:0 0 12px 12px;margin-bottom:28px;">
    <!-- 作者名 + 标签 -->
  </div>

  <!-- 章节导航（可选） -->

  <!-- 正文区域 -->
  <div style="padding:0 20px;font-size:16px;line-height:1.9;color:#333;">
    <!-- p 标签正文，text-indent:2em -->
    <!-- 章节标题：大绿数字 + 竖线分割 -->
    <!-- 内容卡片：绿色边框卡片 -->
    <!-- 引用块：左边绿色竖条 -->
    <!-- 结尾卡片：黑底绿字 -->
  </div>

  <!-- 互动区（评论引导） -->
</div>
</body>
```

---

### 第二步：生成封面图

```bash
python3 {baseDir}/scripts/make_cover.py \
  --title "文章主标题" \
  --subtitle "副标题或摘要" \
  --author "清风" \
  --style dark \
  --output /tmp/cover.png
```

**参数说明：**
- `--style dark`：深绿暗色系（适合深度文章）
- `--style split`：左白右黑分割设计（适合财经/生活类）
- `--output`：封面图输出路径

---

### 第三步：发布到草稿箱

```bash
bun {baseDir}/scripts/publish.ts article.html \
  --title "文章标题" \
  --author "清风" \
  --account <账号key> \
  --cover /tmp/cover.png \
  --original \
  --reward \
  --opinion
```

**参数说明：**

| 参数 | 说明 |
|------|------|
| `--title` | 文章标题 |
| `--author` | 作者名（默认：清风） |
| `--account` | 公众号配置 key（见 wechat-accounts.json） |
| `--cover` | 封面图路径 |
| `--original` | 开启原创声明 |
| `--reward` | 开启赞赏功能 |
| `--opinion` | 开启"个人观点，仅供参考"声明 |
| `--dry-run` | 仅生成预览，不发布 |

---

## ⚙️ 账号配置

账号信息存储在 `~/wechat-accounts.json`（或项目根目录）：

```json
{
  "accounts": {
    "nihenwenduan": {
      "name": "你很温暖",
      "appId": "YOUR_APP_ID",
      "appSecret": "YOUR_APP_SECRET"
    }
  }
}
```

---

## 📐 排版规范（绿色卡片风格）

### 章节标题
```html
<div style="display:flex;align-items:flex-start;gap:16px;margin:40px 0 24px;">
  <div style="flex-shrink:0;text-align:center;min-width:52px;">
    <div style="font-size:44px;font-weight:900;color:#27ae60;line-height:1;font-style:italic;">01</div>
    <span style="font-size:11px;color:#bbb;letter-spacing:2px;display:block;margin-top:2px;">PART</span>
  </div>
  <div style="width:1.5px;background:#ddd;align-self:stretch;flex-shrink:0;"></div>
  <div style="padding-top:4px;">
    <div style="font-size:20px;font-weight:800;color:#1a1a1a;margin-bottom:6px;">标题</div>
    <div style="font-size:13px;color:#aaa;letter-spacing:1px;">ENGLISH SUBTITLE</div>
  </div>
</div>
```

### 内容卡片（绿色边框）
```html
<div style="background:#f8fffe;border:1px solid #d5f5e3;border-radius:10px;padding:18px 20px;margin:20px 0;">
  <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;padding-bottom:12px;border-bottom:1px dashed #d5f5e3;">
    <div style="font-size:16px;font-weight:700;color:#1a1a1a;">💡 卡片标题</div>
    <div style="background:#27ae60;color:#fff;font-size:13px;font-weight:700;padding:4px 12px;border-radius:20px;">标签</div>
  </div>
  <p style="text-indent:0;font-size:15px;color:#555;line-height:1.7;margin:0;">内容文字</p>
</div>
```

### 结尾黑卡
```html
<div style="background:#1a1a1a;border-radius:10px;padding:24px;margin:36px 0 24px;color:#fff;text-align:center;">
  <div style="font-size:17px;font-weight:700;line-height:1.8;margin-bottom:12px;">
    金句文字<br>
    <span style="color:#2ecc71;">绿色强调文字</span>
  </div>
  <div style="font-size:13px;color:rgba(255,255,255,0.6);">补充说明</div>
</div>
```

---

## ✅ 发布检查清单

发布前确认：

- [ ] HTML 使用全内联样式（无 `<style>` 标签）
- [ ] 封面图已生成（900×500px）
- [ ] 标题已确认
- [ ] 作者名：清风
- [ ] 账号配置正确
- [ ] 已在本地预览（`--dry-run`）
- [ ] 原创 / 赞赏 / 个人观点按需开启

---

## 🔧 常见问题

**Q：发布后公众号显示乱码？**
> 原因：使用了 `<style>` 标签，微信后台会剥离。解决：所有样式改为 `style=""` 内联属性。

**Q：封面图字体显示方块？**
> 原因：系统中文字体路径不对。脚本会自动检测 STHeiti / PingFang 字体。

**Q：API 返回 48001 错误？**
> 原因：AppID/AppSecret 配置有误，或账号未开通相应接口权限。

---

_由清风创建 · 微信公众号绿色卡片风格完整发布流程_
