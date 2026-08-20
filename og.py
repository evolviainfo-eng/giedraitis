#!/usr/bin/env python3
# OG images: 1200x630 mini-posters from real frames + wordmark
import os
from PIL import Image, ImageEnhance

os.makedirs("assets/og", exist_ok=True)
WM = Image.open("assets/img/brand/wordmark-paper.png").convert("RGBA")

def build(src, out, focus_y=0.5, darken=0.82):
    im = Image.open(src).convert("RGB")
    W, H = im.size
    target = 1200 / 630
    if W / H > target:
        nw = int(H * target); x = (W - nw) // 2
        im = im.crop((x, 0, x + nw, H))
    else:
        nh = int(W / target); y = int((H - nh) * focus_y)
        im = im.crop((0, y, W, y + nh))
    im = im.resize((1200, 630), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(darken)
    wm = WM.resize((420, int(420 * WM.height / WM.width)), Image.LANCZOS)
    im = im.convert("RGBA")
    im.alpha_composite(wm, (60, 630 - 60 - wm.height))
    im.convert("RGB").save(out, "JPEG", quality=88)
    print("og:", out)

build("assets/img/sel/vienybes--DZp-riKiAmK-01.jpg", "assets/og/og-home.jpg", focus_y=0.45, darken=0.88)
build("assets/img/sel/daina--DQSIIH8CCRc-00.jpg", "assets/og/og-projects.jpg", focus_y=0.35, darken=0.92)
build("assets/img/sel/studija--DP4PXELCCHZ-02.jpg", "assets/og/og-studio.jpg", focus_y=0.3, darken=0.9)
