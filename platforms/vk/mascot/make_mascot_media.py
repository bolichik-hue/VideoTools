"""Обложка с маскотом, фото для сообщества и картинка для поста-знакомства.

Запуск из корня репозитория:
    python platforms/vk/mascot/make_mascot_media.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent          # .../platforms/vk/mascot
VK = HERE.parent                                # .../platforms/vk
PNG = HERE / "png"
PHOTOS = HERE / "photos"
PHOTOS.mkdir(parents=True, exist_ok=True)

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"
FONT_BAHN = r"C:\Windows\Fonts\bahnschrift.ttf"

YELLOW = (255, 226, 0)
WHITE = (255, 255, 255)
TEXT = (232, 232, 238)
MUTED = (150, 152, 168)
CHAR_TOP = (12, 12, 17)
CHAR_BOTTOM = (28, 28, 37)


def bahn(size, name="Bold Condensed"):
    f = ImageFont.truetype(FONT_BAHN, size)
    f.set_variation_by_name(name)
    return f


def gradient_bg(size, top=CHAR_TOP, bottom=CHAR_BOTTOM):
    w, h = size
    col = np.linspace(top, bottom, h).astype(np.uint8).reshape(h, 1, 3)
    arr = np.repeat(col, w, axis=1)
    return Image.fromarray(arr, "RGB")


def add_glow(img, center, radius, color, strength=0.3):
    """Мягкое радиальное свечение через numpy-маску."""
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt((xx - center[0]) ** 2 + (yy - center[1]) ** 2)
    m = np.clip(1 - d / radius, 0, 1) ** 2 * strength
    arr = np.asarray(img).astype(np.float32)
    for i in range(3):
        arr[..., i] = np.clip(arr[..., i] * (1 - m) + color[i] * m, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGB")


def load_pose(name):
    im = Image.open(PNG / name).convert("RGBA")
    return im


def fit(im, max_w, max_h):
    r = min(max_w / im.width, max_h / im.height)
    return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)


def drop_shadow(base, sprite, xy, blur=18, alpha=120, offset=(10, 14)):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    a = sprite.getchannel("A").point(lambda v: int(v * alpha / 255))
    black = Image.new("RGBA", sprite.size, (0, 0, 0, 255))
    black.putalpha(a)
    sh.paste(black, (xy[0] + offset[0], xy[1] + offset[1]), black)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh)


def pill(draw, x, y, text, fnt, pad_x=22, pad_y=10, fill=YELLOW, fg=(18, 18, 22), radius=None):
    tw = draw.textlength(text, font=fnt)
    bb = draw.textbbox((0, 0), text, font=fnt)
    th = bb[3] - bb[1]
    w = int(tw + pad_x * 2)
    h = int(th + pad_y * 2)
    radius = radius if radius is not None else h // 2
    draw.rounded_rectangle((x, y, x + w, y + h), radius=radius, fill=fill)
    draw.text((x + w / 2, y + h / 2), text, font=fnt, fill=fg, anchor="mm")
    return w, h


def spaced(draw, xy, text, fnt, fill, spacing=4):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing
    return x


# --- новая обложка с маскотом -----------------------------------------------

def content_crop(im, thresh=60, frac=0.01):
    """Обрезает прозрачные поля: оставляет только занятые колонки/строки."""
    a = np.asarray(im)[..., 3]
    cols = (a > thresh).mean(axis=0)
    rows = (a > thresh).mean(axis=1)
    xs = np.where(cols > frac)[0]
    ys = np.where(rows > frac)[0]
    if len(xs) == 0 or len(ys) == 0:
        return im
    return im.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))


def chip(draw, x, y, text, fnt, filled=True, pad_x=20, pad_y=10):
    """Плашка-«стикер» для направления."""
    tw = draw.textlength(text, font=fnt)
    bb = draw.textbbox((0, 0), text, font=fnt)
    th = bb[3] - bb[1]
    w = int(tw + pad_x * 2)
    h = int(th + pad_y * 2)
    r = h // 2
    if filled:
        draw.rounded_rectangle((x, y, x + w, y + h), radius=r, fill=YELLOW)
        draw.text((x + w / 2, y + h / 2), text, font=fnt, fill=(18, 18, 22), anchor="mm")
    else:
        draw.rounded_rectangle((x, y, x + w, y + h), radius=r, fill=(22, 22, 28), outline=YELLOW, width=2)
        draw.text((x + w / 2, y + h / 2), text, font=fnt, fill=YELLOW, anchor="mm")
    return w, h


def make_cover():
    # ВК хранит обложку с кропом 2.5:1 (1001x400 из загруженного файла):
    # 1590x636 = ровно 2.5:1, поэтому всё содержимое остаётся видимым.
    W, H = 1590, 636
    bg_path = VK / "ai" / "nano_cover_bg_25.jpg"
    if bg_path.exists():
        img = Image.open(bg_path).convert("RGB").resize((W, H), Image.LANCZOS)
        # затемняем левую часть под текст, чтобы граффити справа осталось ярким
        arr = np.asarray(img).astype(np.float32)
        xs = np.arange(W)
        m = np.clip(1 - (xs - 760) / 430.0, 0, 1) * 0.62
        dark = np.array([10, 10, 14], dtype=np.float32)
        arr = arr * (1 - m[None, :, None]) + dark[None, None, :] * m[None, :, None]
        img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    else:
        img = gradient_bg((W, H))
    img = add_glow(img, (1240, 340), 520, YELLOW, 0.20)
    base = img.convert("RGBA")
    d = ImageDraw.Draw(base)
    d.rectangle((0, 0, 12, H), fill=YELLOW)

    # маскот справа — обрезаем прозрачные поля и вписываем в высоту
    hero = content_crop(load_pose("mascot_main_hero.png"))
    hero = fit(hero, 760, 600)
    hx = W - hero.width - 20
    hy = H - hero.height - 8
    drop_shadow(base, hero, (hx, hy), blur=18, alpha=130)
    base.alpha_composite(hero, (hx, hy))
    d = ImageDraw.Draw(base)

    tx = 70
    kf = ImageFont.truetype(FONT_BOLD, 24)
    spaced(d, (tx, 56), "BOLIK.ONLINE", kf, YELLOW, 5)

    max_w = hx - tx - 28
    size = 168
    tf = bahn(size, "Bold Condensed")
    while size > 70 and d.textlength("BOLIK ONLINE", font=tf) > max_w:
        size -= 4
        tf = bahn(size, "Bold Condensed")
    t1, t2 = "BOLIK ", "ONLINE"
    ty = 100
    d.text((tx + 3, ty + 5), t1, font=tf, fill=(0, 0, 0))
    d.text((tx + 3 + d.textlength(t1, font=tf), ty + 5), t2, font=tf, fill=(0, 0, 0))
    d.text((tx, ty), t1, font=tf, fill=WHITE)
    d.text((tx + d.textlength(t1, font=tf), ty), t2, font=tf, fill=YELLOW)
    tw = d.textlength("BOLIK ONLINE", font=tf)
    bar_y = ty + int(size * 0.80)
    d.rectangle((tx, bar_y, tx + int(tw * 0.42), bar_y + 10), fill=YELLOW)

    cf = bahn(26, "SemiBold")
    row1 = ["САЙТЫ", "ЧАТ-БОТЫ", "ПРОГРАММЫ", "ИГРЫ"]
    row2 = ["МУЛЬТФИЛЬМЫ", "АФИШИ", "ЛИСТОВКИ", "ПЕЧАТЬ"]
    x = tx
    y = bar_y + 34
    for t in row1:
        w, h = chip(d, x, y, t, cf, filled=True)
        x += w + 12
    x = tx
    y += 58
    for t in row2:
        w, h = chip(d, x, y, t, cf, filled=False)
        x += w + 12

    pf = ImageFont.truetype(FONT_BOLD, 28)
    pill(d, tx, y + 66, "bolik.online", pf, pad_x=26, pad_y=12)
    cap = ImageFont.truetype(FONT_REG, 24)
    d.text((tx + 230, y + 76), "без рекламы и водяных знаков", font=cap, fill=MUTED)

    out = base.convert("RGB")
    out.save(VK / "cover_mascot.png")
    out.save(VK / "cover_mascot.jpg", quality=95, subsampling=0)
    print("cover:", out.size)
    return out


# --- фото для сообщества -----------------------------------------------------

def make_photo(pose, title, subtitle, out_name, headline_size=54):
    S = 1080
    img = gradient_bg((S, S))
    img = add_glow(img, (540, 430), 560, YELLOW, 0.26)
    base = img.convert("RGBA")
    d = ImageDraw.Draw(base)
    # декоративное жёлтое кольцо за персонажем
    d.ellipse((150, 90, 930, 870), outline=(255, 226, 0), width=10)
    d.ellipse((190, 130, 890, 830), outline=(255, 226, 0, 90), width=3)

    sp = load_pose(pose)
    sp = fit(sp, 760, 620)
    x = (S - sp.width) // 2
    y = int(430 - sp.height / 2)
    drop_shadow(base, sp, (x, y), blur=20, alpha=110)
    base.alpha_composite(sp, (x, y))

    d = ImageDraw.Draw(base)
    d.rectangle((90, 852, 230, 862), fill=YELLOW)
    hf = ImageFont.truetype(FONT_BOLD, headline_size)
    d.text((90, 880), title, font=hf, fill=WHITE)
    sub = ImageFont.truetype(FONT_REG, 30)
    d.text((90, 950), subtitle, font=sub, fill=MUTED)
    df = ImageFont.truetype(FONT_BOLD, 26)
    dw = d.textlength("bolik.online", font=df)
    d.text((S - 90 - dw, 955), "bolik.online", font=df, fill=YELLOW)

    out = base.convert("RGB")
    out.save(PHOTOS / out_name, quality=93, subsampling=0)
    print("photo:", out_name, out.size)
    return out


# --- пост-знакомство ---------------------------------------------------------

def centered_text(draw, text, fnt, cy, fill, shadow=True, S=1080):
    """Рисует строку по центру по X с вертикальным центром cy. Возвращает габариты чернил."""
    bb = draw.textbbox((0, 0), text, font=fnt)
    w = bb[2] - bb[0]
    h = bb[3] - bb[1]
    x = (S - w) / 2 - bb[0]
    y = cy - h / 2 - bb[1]
    if shadow:
        draw.text((x + 3, y + 4), text, font=fnt, fill=(0, 0, 0))
    draw.text((x, y), text, font=fnt, fill=fill)
    return {"x": int(x), "y": int(y), "w": int(w), "h": int(h), "bottom": int(y + bb[3])}


def make_post_intro():
    S = 1080
    img = gradient_bg((S, S))
    img = add_glow(img, (540, 390), 600, YELLOW, 0.30)
    base = img.convert("RGBA")
    d = ImageDraw.Draw(base)

    # жёлтое кольцо за маскотом (центр 540, 385; радиус 345)
    d.ellipse((195, 40, 885, 730), outline=YELLOW, width=10)
    d.ellipse((228, 73, 852, 697), outline=(255, 226, 0, 80), width=3)

    sp = content_crop(load_pose("mascot_main_hero.png"))
    sp = fit(sp, 600, 480)
    x = (S - sp.width) // 2
    y = 385 - sp.height // 2
    drop_shadow(base, sp, (x, y), blur=20, alpha=110)
    base.alpha_composite(sp, (x, y))
    d = ImageDraw.Draw(base)

    # заголовок: две строки по центру, с нормальным межстрочным интервалом
    hf = bahn(88, "Bold Condensed")
    b1 = centered_text(d, "ЗНАКОМЬТЕСЬ —", hf, 786, WHITE)
    b2 = centered_text(d, "НАШ МАСКОТ!", hf, 868, YELLOW)

    # подзаголовок
    sub_f = ImageFont.truetype(FONT_REG, 28)
    sub = "Он живёт в нашем логотипе и будет рассказывать о новостях"
    b3 = centered_text(d, sub, sub_f, 942, TEXT, shadow=False)

    # единственное упоминание сайта — нижняя пилюля
    pf = ImageFont.truetype(FONT_BOLD, 28)
    pw = int(d.textlength("bolik.online", font=pf)) + 56
    ph = 54
    pill_x = (S - pw) // 2
    pill_y = 986
    pill(d, pill_x, pill_y, "bolik.online", pf, pad_x=28, pad_y=11)

    print("post layout:", b1, b2, b3, "pill", pill_x, pill_y, pw, ph)

    out = base.convert("RGB")
    out.save(HERE / "post_intro_mascot.jpg", quality=93, subsampling=0)
    out.save(HERE / "post_intro_mascot.png")
    print("post:", out.size)
    return out


if __name__ == "__main__":
    make_cover()
    make_photo("mascot_main_hero.png", "Знакомьтесь — наш маскот!",
               "Болик онлайн · программы, игры, мультфильмы и печать", "photo_01_hero.jpg")
    make_photo("mascot_paintbrush.png", "Мультфильмы, афиши, листовки",
               "Рисуем и оформляем под ключ", "photo_02_paintbrush.jpg", 50)
    make_photo("mascot_laptop.png", "Сайты, программы, чат-боты",
               "Разработка для Windows и веба", "photo_03_laptop.jpg")
    make_photo("mascot_gamepad.png", "Разработка игр",
               "От идеи до готовой игры", "photo_04_gamepad.jpg")
    make_post_intro()
