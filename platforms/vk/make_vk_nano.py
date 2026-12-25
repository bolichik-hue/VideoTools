"""VK-оформление в современном стиле: фон от Nano Banana + фирменный логотип.

Исходники:
    platforms/vk/ai/nano_cover_bg.jpg   — фон обложки (4:1), сгенерирован Nano Banana
    platforms/vk/ai/nano_avatar_bg.jpg  — фон аватара (1:1), сгенерирован Nano Banana
    ..\\bolik.online\\upload_fixed\\assets\\logo.png — фирменный логотип (знак + bolik.online)

Запуск из папки publisher:
    python platforms\\vk\\make_vk_nano.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ASSETS = ROOT.parent / "bolik.online" / "upload_fixed" / "assets"
LOGO_FULL = ASSETS / "logo.png"
COMMON = ROOT / "platforms" / "common"

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REGULAR = r"C:\Windows\Fonts\segoeui.ttf"
FONT_BAHN = r"C:\Windows\Fonts\bahnschrift.ttf"

CHARCOAL = (30, 30, 34)
YELLOW = (255, 226, 0)
WHITE = (255, 255, 255)


def bahn(size, name="Bold Condensed"):
    f = ImageFont.truetype(FONT_BAHN, size)
    f.set_variation_by_name(name)
    return f


def recolor_logo_mark():
    """Перекрашивает знак из logo.png в цветной фирменный: графит + жёлтый + чёрный."""
    im = Image.open(LOGO_FULL).convert("RGBA")
    mark = im.crop((44, 80, 484, 412))  # знак «B» без надписи
    px = mark.load()
    w, h = mark.size
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    opx = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 6:
                continue
            lum = (r * 299 + g * 587 + b * 114) // 1000
            if g > r + 20 and g > b + 40:  # лаймовые акценты -> жёлтый
                k = max(0.45, min(1.1, g / 226.0))
                col = (min(255, int(255 * k)), min(255, int(226 * k)), 0)
            elif lum < 95:  # тёмные детали (глаза, клякса) -> чёрный
                col = (10, 10, 12)
            else:  # светлый корпус -> графит с лёгким градиентом
                t = y / max(h - 1, 1)
                base = 44 - int(16 * t)
                k = max(0.6, min(1.0, lum / 224.0))
                col = (int(base * k), int(base * k), int((base + 3) * k))
            opx[x, y] = (*col, a)
    out.save(COMMON / "logo_mark_color.png")
    return out


def sticker(mark, mark_w, text_size, pad, radius, text_gap=18, bg=WHITE, text_fill=CHARCOAL):
    """Белая скруглённая наклейка: цветной знак + надпись bolik.online."""
    mark_h = round(mark.height * mark_w / mark.width)
    m = mark.resize((mark_w, mark_h), Image.LANCZOS)
    f = ImageFont.truetype(FONT_BOLD, text_size)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tw = tmp.textlength("bolik.online", font=f)
    bw = int(max(mark_w, tw) + pad * 2)
    bh = int(pad + mark_h + text_gap + text_size * 1.05 + pad)
    card = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=radius, fill=bg)
    card.alpha_composite(m, ((bw - mark_w) // 2, pad))
    d.text((bw // 2, pad + mark_h + text_gap + text_size * 0.5), "bolik.online",
           font=f, fill=text_fill, anchor="mm")
    return card


def paste_rotated(base, card, center, angle=-4):
    rot = card.rotate(angle, resample=Image.BICUBIC, expand=True)
    x = int(center[0] - rot.width / 2)
    y = int(center[1] - rot.height / 2)
    # тень
    shadow = Image.new("RGBA", base.size, (0, 0, 0, 0))
    alpha = rot.getchannel("A")
    black = Image.new("RGBA", rot.size, (0, 0, 0, 200))
    black.putalpha(alpha.point(lambda v: int(v * 0.55)))
    shadow.paste(black, (x + 8, y + 12), black)
    shadow = shadow.filter(ImageFilter.GaussianBlur(10))
    base.alpha_composite(shadow)
    base.alpha_composite(rot, (x, y))


def cover(mark):
    W, H = 1590, 400
    bg = Image.open(HERE / "ai" / "nano_cover_bg.jpg").convert("RGB")
    bg = bg.resize((W, H), Image.LANCZOS)
    base = bg.convert("RGBA")

    # затемнение левой части под текст (плавный скрим)
    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sp = scrim.load()
    for x in range(W):
        if x < 620:
            a = 232
        elif x < 1050:
            a = int(232 * (1 - (x - 620) / 430))
        else:
            a = 0
        if a:
            for y in range(H):
                sp[x, y] = (9, 9, 12, a)
    base.alpha_composite(scrim)

    # наклейка с логотипом слева
    card = sticker(mark, mark_w=205, text_size=38, pad=26, radius=40)
    paste_rotated(base, card, (176, H // 2), angle=-4)

    d = ImageDraw.Draw(base)
    tx = 330
    # кикер
    kf = ImageFont.truetype(FONT_BOLD, 22)
    x = tx
    for ch in "BOLIK.ONLINE":
        d.text((x, 52), ch, font=kf, fill=YELLOW)
        x += d.textlength(ch, font=kf) + 4

    # заголовок BOLIK ONLINE
    tf = bahn(104, "Bold Condensed")
    bold_t = "BOLIK "
    bold_o = "ONLINE"
    d.text((tx + 3, 87 + 4), bold_t, font=tf, fill=(0, 0, 0))
    d.text((tx + 3 + d.textlength(bold_t, font=tf), 87 + 4), bold_o, font=tf, fill=(0, 0, 0))
    d.text((tx, 87), bold_t, font=tf, fill=WHITE)
    x2 = tx + d.textlength(bold_t, font=tf)
    d.text((x2, 87), bold_o, font=tf, fill=YELLOW)
    title_w = d.textlength("BOLIK ONLINE", font=tf)
    # жёлтая полоса-акцент под заголовком
    d.rectangle((tx, 200, tx + int(title_w * 0.42), 208), fill=YELLOW)

    # подзаголовок
    sf = bahn(31, "SemiBold")
    d.text((tx, 224), "программы · статьи · мультфильмы", font=sf, fill=(238, 238, 240))

    # сайт-пилюля
    pf = ImageFont.truetype(FONT_BOLD, 24)
    ptw = int(d.textlength("bolik.online", font=pf))
    pill = (tx, 300, tx + ptw + 46, 350)
    d.rounded_rectangle(pill, radius=25, fill=YELLOW)
    d.text((tx + 23, 325), "bolik.online", font=pf, fill=(20, 20, 24), anchor="lm")

    out = base.convert("RGB")
    out.save(HERE / "cover_nano.png")
    out.save(HERE / "cover_nano.jpg", quality=95, subsampling=0)
    return out


def avatar(mark):
    S = 1024
    bg = Image.open(HERE / "ai" / "nano_avatar_bg.jpg").convert("RGB").resize((S, S), Image.LANCZOS)
    base = bg.convert("RGBA")
    card = sticker(mark, mark_w=390, text_size=74, pad=52, radius=96, text_gap=26)
    paste_rotated(base, card, (S // 2, S // 2), angle=-4)
    out = base.convert("RGB")
    out.resize((400, 400), Image.LANCZOS).save(HERE / "avatar_nano.png")
    out.save(HERE / "ai" / "avatar_nano_master.png")
    # превью круглой обрезки VK
    small = out.resize((400, 400), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (400, 400), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 399, 399), fill=255)
    circle = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    circle.paste(small, (0, 0), mask)
    circle.save(HERE / "ai" / "avatar_nano_circle_preview.png")
    return out


if __name__ == "__main__":
    mark = recolor_logo_mark()
    c = cover(mark)
    a = avatar(mark)
    print("logo_mark_color.png:", mark.size)
    print("cover_nano.png:", c.size)
    print("avatar_nano.png:", (400, 400))
