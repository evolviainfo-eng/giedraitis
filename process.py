#!/usr/bin/env python3
# SR-aware image pipeline: pick master (SR ok / original), true-downscale to role widths, WebP.
import os, re, json, glob
from PIL import Image, ImageFilter, ImageEnhance

SEL = "assets/img/sel"
SR = "assets/img/sr"
OUT = "assets/img/w"
os.makedirs(OUT, exist_ok=True)

ROLES = {
    "hero":  [3840, 3200, 2560, 1600, 900],
    "herom": [1500, 1000, 750],
    "wide":  [2880, 2400, 1600, 900],
    "big":   [1960, 1200, 700],
    "half":  [1460, 900, 600],
    "small": [1100, 700],
    "thumb": [640, 420],
}

# id -> (source base name without ext, role, optional crop box in source coords (l,t,r,b) or aspect)
IMAGES = {
    # home
    "home-hero":      ("vienybes--DZp-riKiAmK-01", "hero", {"aspect": (16, 9), "focus_y": 0.45, "grade": (0.88, 1.03)}),
    "home-hero-m":    ("vienybes--DZp-riKiAmK-01", "herom", {"aspect": (4, 5), "focus_x": 0.45, "grade": (0.88, 1.03)}),
    "feat-vienybes":  ("vienybes--DZp-riKiAmK-01", "big", None),
    "feat-daina":     ("daina--DQSIIH8CCRc-00", "big", None),
    "feat-tylusis":   ("tylusis--DQ18Tj4iIyo-04", "big", None),
    "feat-siuskp":    ("siuskp--DPjo9byiLEA-03", "big", None),
    "feat-sauna":     ("sauna--DQuLNoNiP_5-03", "wide", None),
    "feat-huracan":   ("huracan--DYkKpfViJ5p-04", "big", None),
    "home-portrait":  ("studija--DP4PXELCCHZ-01", "half", None),
    # vienybes
    "vienybes-1": ("vienybes--DZp-riKiAmK-01", "wide", None),
    "vienybes-2": ("vienybes--DZp-riKiAmK-00", "big", None),
    "vienybes-3": ("vienybes--DZp-riKiAmK-04", "big", None),
    "vienybes-4": ("vienybes--DPwiaShCOQk-00", "half", None),
    "vienybes-5": ("vienybes--DPwiaShCOQk-03", "half", None),
    "vienybes-6": ("vienybes--DZp-riKiAmK-02", "wide", None),
    "vienybes-7": ("vienybes--DUGw3zLCJ76-04", "half", None),
    "vienybes-8": ("vienybes--DPwiaShCOQk-05", "half", None),
    # daina
    "daina-1": ("daina--DQSIIH8CCRc-00", "wide", None),
    "daina-2": ("daina--DQSIIH8CCRc-05", "half", None),
    "daina-3": ("daina--DQSIIH8CCRc-04", "half", None),
    "daina-4": ("daina--DQSIIH8CCRc-02", "big", None),
    "daina-5": ("daina--DQSIIH8CCRc-06", "half", None),
    "daina-6": ("daina--DQSIIH8CCRc-01", "half", None),
    "daina-7": ("daina--DUjCCRJCDH9-00", "half", None),
    "daina-8": ("daina--DRZiHC7DMGw-00", "half", None),
    # savanoriu
    "savanoriu-1": ("savanoriu--DSfBBuiiGK2-00", "wide", None),
    "savanoriu-2": ("savanoriu--DSfBBuiiGK2-04", "half", None),
    "savanoriu-3": ("savanoriu--DSfBBuiiGK2-03", "half", None),
    "savanoriu-4": ("savanoriu--DSfBBuiiGK2-01", "big", None),
    # siuskp
    "siuskp-1": ("siuskp--DPjo9byiLEA-05", "wide", None),
    "siuskp-2": ("siuskp--DPjo9byiLEA-04", "half", None),
    "siuskp-3": ("siuskp--DPjo9byiLEA-03", "half", None),
    "siuskp-4": ("siuskp--DUQ4uYDiG_h-00", "big", None),
    "siuskp-5": ("siuskp--DUQ4uYDiG_h-01", "half", None),
    "siuskp-6": ("siuskp--DPjo9byiLEA-00", "half", None),
    # bold
    "bold-1": ("bold--DbGmuUjiIlJ-01", "wide", None),
    "bold-2": ("bold--DbGmuUjiIlJ-03", "half", None),
    "bold-3": ("bold--DbGmuUjiIlJ-00", "half", None),
    "bold-4": ("bold--DbGmuUjiIlJ-02", "big", None),
    # sauna
    "sauna-1": ("sauna--DQuLNoNiP_5-03", "wide", None),
    "sauna-2": ("sauna--DQuLNoNiP_5-01", "half", None),
    "sauna-3": ("sauna--DQuLNoNiP_5-00", "half", None),
    "sauna-4": ("sauna--DQuLNoNiP_5-02", "big", None),
    # tylusis
    "tylusis-1": ("tylusis--DQ18Tj4iIyo-04", "wide", None),
    "tylusis-2": ("tylusis--DQ18Tj4iIyo-07", "half", None),
    "tylusis-3": ("tylusis--DQ18Tj4iIyo-06", "half", None),
    "tylusis-4": ("tylusis--DQ18Tj4iIyo-05", "big", None),
    "tylusis-5": ("tylusis--DQ18Tj4iIyo-03", "half", None),
    "tylusis-6": ("tylusis--DQ18Tj4iIyo-02", "half", None),
    # upes
    "upes-1": ("upes--DbdJgPtiFMy-04", "wide", None),
    "upes-2": ("upes--DbdJgPtiFMy-03", "half", None),
    "upes-3": ("upes--DbdJgPtiFMy-02", "half", None),
    "upes-4": ("upes--DbdJgPtiFMy-01", "big", None),
    "upes-5": ("upes--DbdJgPtiFMy-00", "half", None),
    # kopos
    "kopos-1": ("kopos--DV0udQcCEF8-02", "wide", None),
    "kopos-2": ("kopos--DV0udQcCEF8-03", "half", None),
    "kopos-3": ("kopos--DV0udQcCEF8-04", "half", None),
    "kopos-4": ("kopos--DV0udQcCEF8-05", "big", None),
    "kopos-5": ("kopos--DV0udQcCEF8-01", "half", None),
    # huracan
    "huracan-1": ("huracan--DYkKpfViJ5p-04", "wide", None),
    "huracan-2": ("huracan--DYkKpfViJ5p-03", "half", None),
    "huracan-3": ("huracan--DbTmWKUCHo2-00", "half", None),
    "huracan-4": ("huracan--DbTmWKUCHo2-01", "big", None),
    "huracan-5": ("huracan--DUJQJ-miGZ1-00", "half", None),
    "huracan-6": ("huracan--DbTmWKUCHo2-02", "half", None),
    # mancave
    "mancave-1": ("mancave--DT8QJbnCOLx-07", "wide", None),
    "mancave-2": ("mancave--DT8QJbnCOLx-05", "half", None),
    "mancave-3": ("mancave--DT8QJbnCOLx-06", "half", None),
    "mancave-4": ("mancave--DT8QJbnCOLx-04", "big", None),
    "mancave-5": ("mancave--DT8QJbnCOLx-03", "half", None),
    # hyge
    "hyge-1": ("hyge--DRIOrlSCOZh-07", "wide", None),
    "hyge-2": ("hyge--DRIOrlSCOZh-05", "half", None),
    "hyge-3": ("hyge--DRIOrlSCOZh-01", "half", None),
    "hyge-4": ("hyge--DRIOrlSCOZh-04", "big", None),
    "hyge-5": ("hyge--DRIOrlSCOZh-06", "half", None),
    "show-tylusis": ("tylusis--DQ18Tj4iIyo-07", "wide", None),
    # studija
    "stud-portrait": ("studija--DP4PXELCCHZ-03", "big", None),
    "stud-duo":      ("studija--DP4PXELCCHZ-03", "half", None),
    "stud-office":   ("studija--DRuiONLCJ6n-04", "wide", None),
    "stud-office2":  ("studija--DRuiONLCJ6n-06", "half", None),
    # reel posters (vertical video stills, crop to 4:5)
    "reel-1": ("reel--1", "small", {"aspect": (4, 5), "focus_y": 0.35}),
    "reel-2": ("reel--2", "small", {"aspect": (4, 5), "focus_y": 0.35}),
    "reel-3": ("reel--3", "small", {"aspect": (4, 5), "focus_y": 0.35}),
    # thumbs for archive
    "th-vienybes": ("vienybes--DZp-riKiAmK-01", "thumb", None),
    "th-daina":    ("daina--DQSIIH8CCRc-00", "thumb", None),
    "th-savanoriu":("savanoriu--DSfBBuiiGK2-01", "thumb", None),
    "th-siuskp":   ("siuskp--DPjo9byiLEA-05", "thumb", None),
    "th-bold":     ("bold--DbGmuUjiIlJ-01", "thumb", None),
    "th-sauna":    ("sauna--DQuLNoNiP_5-03", "thumb", None),
    "th-tylusis":  ("tylusis--DQ18Tj4iIyo-04", "thumb", None),
    "th-upes":     ("upes--DbdJgPtiFMy-04", "thumb", None),
    "th-kopos":    ("kopos--DV0udQcCEF8-02", "thumb", None),
    "th-huracan":  ("huracan--DYkKpfViJ5p-04", "thumb", None),
    "th-mancave":  ("mancave--DT8QJbnCOLx-07", "thumb", None),
    "th-hyge":     ("hyge--DRIOrlSCOZh-07", "thumb", None),
}

def sr_verdicts():
    ok = {}
    if os.path.exists("assets/data/sr.log"):
        for line in open("assets/data/sr.log", encoding="utf-8", errors="ignore"):
            m = re.match(r"^(\S+\.jpg)\s+.*(OK|REPAINT)", line)
            if m:
                ok[os.path.splitext(m.group(1))[0]] = ("OK" in line and "REPAINT" not in line)
    return ok

# Night frames where the gate's diff is pure denoising, verified visually side-by-side (no hallucination)
SR_WHITELIST = {"vienybes--DPwiaShCOQk-05", "sauna--DQuLNoNiP_5-03", "vienybes--DZp-riKiAmK-01", "vienybes--DZp-riKiAmK-02", "huracan--DYkKpfViJ5p-04"}

def master_for(base, verdicts):
    srp = os.path.join(SR, base + ".png")
    if os.path.exists(srp) and (verdicts.get(base, False) or base in SR_WHITELIST):
        return srp, True
    return os.path.join(SEL, base + ".jpg"), False

def crop_aspect(im, aspect, focus_y=0.5, focus_x=0.5):
    W, H = im.size
    tw, th = aspect
    target = tw / th
    cur = W / H
    if cur > target:  # too wide -> crop sides
        nw = int(H * target)
        x = int((W - nw) * focus_x)
        return im.crop((x, 0, x + nw, H))
    nh = int(W / target)
    y = int((H - nh) * focus_y)
    return im.crop((0, y, W, y + nh))

def main(only=None):
    verdicts = sr_verdicts()
    meta = {}
    if os.path.exists("assets/data/imgmeta.json"):
        meta = json.load(open("assets/data/imgmeta.json"))
    for iid, (base, role, opt) in IMAGES.items():
        if only and iid not in only:
            continue
        src, is_sr = master_for(base, verdicts)
        if not os.path.exists(src):
            print("MISSING", iid, src); continue
        im = Image.open(src).convert("RGB")
        if opt and "aspect" in opt:
            im = crop_aspect(im, opt["aspect"], opt.get("focus_y", 0.5), opt.get("focus_x", 0.5))
        if opt and "grade" in opt:
            b, c = opt["grade"]
            im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(b)).enhance(c)
        widths = [w for w in ROLES[role] if w <= im.width]
        nat = im.width - (im.width % 2)
        if nat < max(ROLES[role]) and (not widths or nat > max(widths) + 80):
            widths.append(nat)  # serve native res so the browser never upscales
        outs = []
        for w in widths:
            if w > im.width:
                continue
            h = round(im.height * w / im.width)
            r = im.resize((w, h), Image.LANCZOS)
            r = r.filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=3))
            q = 92 if role == "hero" else 86
            outp = os.path.join(OUT, f"{iid}-{w}.webp")
            r.save(outp, "WEBP", quality=q, method=6)
            outs.append(w)
        if not outs:  # source smaller than smallest role width: serve native size
            w = im.width - (im.width % 2)
            h = round(im.height * w / im.width)
            r = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=3))
            outp = os.path.join(OUT, f"{iid}-{w}.webp")
            r.save(outp, "WEBP", quality=86, method=6)
            outs.append(w)
        bw = max(outs)
        bh = round(im.height * bw / im.width)
        meta[iid] = {"widths": sorted(outs), "w": bw, "h": bh, "sr": is_sr}
        print(f"{iid:16s} {'SR ' if is_sr else 'nat'} {im.width}x{im.height} -> {outs}")
    json.dump(meta, open("assets/data/imgmeta.json", "w"), indent=0)
    print("meta entries:", len(meta))

if __name__ == "__main__":
    import sys
    main(set(sys.argv[1:]) or None)
