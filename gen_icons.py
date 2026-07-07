from PIL import Image, ImageDraw, ImageFont
import os

def make_icon(size, path):
    img = Image.new('RGBA', (size, size), (15, 110, 86, 255))
    draw = ImageDraw.Draw(img)
    # 흰 원
    m = size // 8
    draw.ellipse([m, m, size-m, size-m], fill=(255,255,255,40))
    # 십자 (하트 대신 심플하게)
    cx, cy = size//2, size//2
    w = size//10
    l = size//3
    draw.rectangle([cx-w, cy-l, cx+w, cy+l], fill=(255,255,255,220))
    draw.rectangle([cx-l, cy-w, cx+l, cy+w], fill=(255,255,255,220))
    img.save(path, 'PNG')
    print(f"Generated {path}")

make_icon(192, 'icon-192.png')
make_icon(512, 'icon-512.png')
