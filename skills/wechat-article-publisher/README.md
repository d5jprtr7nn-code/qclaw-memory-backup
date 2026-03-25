# 微信公众号文章发布技能 (wechat-article-publisher)

> 微信公众号绿色卡片风格文章发布完整工具包

## 功能特性

- ✅ **全内联样式 HTML**：微信兼容，不乱码
- ✅ **绿色卡片排版风格**：封面卡片 + 作者栏 + 章节大数字 + 内容卡片
- ✅ **AI 封面图生成**：两种风格（深色系 / 分割设计），900×500px
- ✅ **一键发布草稿箱**：通过微信公众号 API 发布
- ✅ **原创 / 赞赏 / 个人观点**：一个参数开启
- ✅ **多账号支持**：通过配置文件管理多个公众号

## 快速开始

### 1. 安装依赖

```bash
pip3 install Pillow
# 需要 bun 运行环境
curl -fsSL https://bun.sh/install | bash
```

### 2. 配置公众号账号

在 `~/wechat-accounts.json` 中添加账号信息：

```json
{
  "accounts": {
    "myaccount": {
      "name": "我的公众号",
      "appId": "wxxxxxxxxxxx",
      "appSecret": "xxxxxxxxxxxxxxxx"
    }
  }
}
```

### 3. 生成封面图

```bash
python3 scripts/make_cover.py \
  --title "那些30岁还没想清楚的人" \
  --subtitle "后来都怎样了" \
  --style dark \
  --output /tmp/cover.png
```

### 4. 发布文章

```bash
bun scripts/publish.ts article.html \
  --title "那些30岁还没想清楚的人，后来都怎样了" \
  --author "清风" \
  --account myaccount \
  --cover /tmp/cover.png \
  --original --reward --opinion
```

## 参数说明

### make_cover.py

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--title` | 文章主标题（必填） | - |
| `--subtitle` | 副标题或摘要 | 空 |
| `--author` | 作者名 | 清风 |
| `--style` | 封面风格：`dark`（深色系）或 `split`（分割设计） | dark |
| `--output` | 输出路径 | /tmp/cover.png |

### publish.ts

| 参数 | 说明 |
|------|------|
| `--title` | 文章标题 |
| `--author` | 作者名 |
| `--account` | 账号 key（对应 wechat-accounts.json） |
| `--cover` | 封面图路径 |
| `--original` | 开启原创声明 |
| `--reward` | 开启赞赏功能 |
| `--opinion` | 开启"个人观点，仅供参考"声明 |
| `--dry-run` | 仅预览，不发布 |

## 排版风格说明

本技能采用**绿色卡片风格**，核心设计语言：

- 主色：`#27ae60`（深绿）/ `#2ecc71`（亮绿）
- 章节标题：左侧大号绿色斜体数字 + 竖线分割
- 内容卡片：浅绿背景 + 绿色虚线分割 + 圆角徽章
- 结尾卡片：深色背景 + 绿色金句高亮
- 所有样式使用内联 `style=""` 属性（微信兼容）

## 文件结构

```
wechat-article-publisher/
├── SKILL.md                    # 技能描述（AI 读取）
├── README.md                   # 本文档
└── scripts/
    ├── make_cover.py           # 封面图生成器
    ├── publish.ts              # 发布脚本（主入口）
    ├── md-to-wechat.ts         # Markdown → 微信 HTML 转换
    └── wechat-extend-config.ts # 账号配置加载器
```

## License

MIT
