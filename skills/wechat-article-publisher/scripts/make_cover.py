#!/usr/bin/env python3
"""
微信公众号文章封面图生成器
用法: python3 make_cover.py --title "标题" --subtitle "副标题" --author "清风" --style dark --output /tmp/cover.png
"""
import sys
import os
import argparse

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("请先安装 Pillow: pip3 install Pillow")
    sys.exit(1)


def find_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    """自动检测系统中文字体"""
    candidates = [
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/System/Library/Fonts/PingFang.ttc",
        "/Library/Fonts/Microsoft/Microsoft YaHei.ttf",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def find_en_font(size: int) -> ImageFont.FreeTypeFont:
    """自动检测英文字体"""
    candidates = [
        "/System/Library/Fonts/HelveticaNeue.ttc",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/SFNS.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def make_dark_cover(title: str, subtitle: str, author: str, output: str):
    """深绿暗色系封面 - 适合成长/人生/深度文章"""
    W, H = 900, 500
    img = Image.new('RGB', (W, H), '#0f1c14')
    draw = ImageDraw.Draw(img)

    # 背景点阵纹理
    for x in range(0, W, 28):
        for y in range(0, H, 28):
            draw.ellipse([x, y, x + 1, y + 1], fill='#172a1c')

    # 右侧大圆装饰
    draw.ellipse([560, -100, 1050, 390], fill='#152618')
    draw.ellipse([600, -60, 1010, 350], outline='#27ae60', width=2)

    # 顶部绿线
    draw.rectangle([0, 0, W, 5], fill='#27ae60')
    # 左竖条
    draw.rectangle([50, 60, 55, 420], fill='#27ae60')

    f_tag = find_en_font(16)
    f_en_sm = find_en_font(13)
    f_main = find_font(62)
    f_sub = find_font(32)
    f_small = find_font(20)

    # INSIGHT 标签
    draw.rounded_rectangle([72, 68, 188, 95], radius=3, fill='#27ae60')
    draw.text((84, 71), "INSIGHT", font=f_tag, fill='white')

    # 英文小字
    draw.text((72, 108), "ORIGINAL ARTICLE", font=f_en_sm, fill='#3d7a52')

    # 主标题
    draw.text((72, 142), title, font=f_main, fill='#ffffff')

    # 副标题
    if subtitle:
        draw.text((72, 222), subtitle, font=f_sub, fill='#2ecc71')

    # 横线 + 作者
    draw.rectangle([72, 310, 270, 313], fill='#27ae60')
    draw.text((72, 326), author, font=f_small, fill='#7a9a82')

    import datetime
    date_str = datetime.date.today().strftime("%Y.%m")
    draw.text((72, 358), date_str, font=f_en_sm, fill='#3a5a42')

    img.save(output, quality=95)
    print(f"封面图已生成: {output}")


def make_split_cover(title: str, subtitle: str, author: str, output: str):
    """左白右黑分割设计 - 适合财经/生活/消费类文章"""
    W, H = 900, 500
    img = Image.new('RGB', (W, H), '#ffffff')
    draw = ImageDraw.Draw(img)

    # 右侧深色块
    draw.rectangle([500, 0, W, H], fill='#0f1c14')
    # 顶条
    draw.rectangle([0, 0, 500, 5], fill='#27ae60')
    draw.rectangle([500, 0, W, 5], fill='#1e5c31')
    # 左竖条
    draw.rectangle([50, 60, 55, 420], fill='#27ae60')

    f_tag = find_en_font(16)
    f_en_sm = find_en_font(13)
    f_main = find_font(60)
    f_sub = find_font(24)
    f_small = find_font(20)
    f_deco = find_font(48)

    # INSIGHT 标签
    draw.rounded_rectangle([72, 68, 188, 95], radius=3, fill='#27ae60')
    draw.text((84, 71), "INSIGHT", font=f_tag, fill='white')

    # 英文
    draw.text((72, 108), "ORIGINAL ARTICLE", font=f_en_sm, fill='#aaaaaa')

    # 主标题（拆两行）
    lines = []
    if len(title) > 8:
        mid = len(title) // 2
        lines = [title[:mid], title[mid:]]
    else:
        lines = [title]

    y = 142
    for i, line in enumerate(lines):
        color = '#1a1a1a' if i == 0 else '#27ae60'
        draw.text((72, y), line, font=f_main, fill=color)
        y += 78

    # 副标题
    if subtitle:
        for part in [subtitle[:len(subtitle)//2+1], subtitle[len(subtitle)//2+1:]]:
            if part:
                draw.text((72, y + 10), part, font=f_sub, fill='#555555')
                y += 34

    # 横线 + 作者
    draw.rectangle([72, 420, 270, 423], fill='#27ae60')
    draw.text((72, 436), f"{author}   {__import__('datetime').date.today().strftime('%Y.%m')}", font=f_en_sm, fill='#999999')

    # 右侧装饰
    draw.text((530, 60), "原", font=find_font(160), fill='#162b1c')
    draw.text((548, 320), "清风出品", font=f_deco, fill='#2ecc71')

    img.save(output, quality=95)
    print(f"封面图已生成: {output}")


def main():
    parser = argparse.ArgumentParser(description='生成微信公众号文章封面图')
    parser.add_argument('--title', required=True, help='文章主标题')
    parser.add_argument('--subtitle', default='', help='副标题或摘要')
    parser.add_argument('--author', default='清风', help='作者名')
    parser.add_argument('--style', default='dark', choices=['dark', 'split'], help='封面风格: dark=深色系, split=分割设计')
    parser.add_argument('--output', default='/tmp/cover.png', help='输出图片路径')
    args = parser.parse_args()

    if args.style == 'dark':
        make_dark_cover(args.title, args.subtitle, args.author, args.output)
    else:
        make_split_cover(args.title, args.subtitle, args.author, args.output)


if __name__ == '__main__':
    main()
