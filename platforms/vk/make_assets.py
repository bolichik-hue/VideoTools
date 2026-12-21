"""Собирает обложку и аватар VK-сообщества Bolik online для Video Tools.

Запуск из папки platforms/vk:
    python make_assets.py
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # ...\publisher
LOGO_SMALL = ROOT.parent / "bolik.online" / "upload_fixed" / "assets" / "logo_small.png"

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REGULAR = r"C:\Windows\Fonts\segoeui.ttf"
FONT_SEMIBOLD = r"C:\Windows\Fonts\seguisb.ttf"

NAVY_TOP = (7, 21, 46)
NAVY_BOTTOM = (24, 64, 148)
LIME = (166, 226, 46)
WHITE = (255, 255, 255)
TEXT = (222, 231, 248)
MUTED = (150, 176, 222)


def gradient(size, top, bottom):
    w, h = size
    img = Image.new("RGB", size, top)
    px = img.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        for x in range(w):
            px[x, y] = (r, g, b)
    return img


def add_glow(img, center, radius, color, strength=0.35):
    """Мягкое радиальное свечение поверх градиента."""
    overlay = Image.new("RGB", img.size, (0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    cx, cy = center
    steps = 60
    for i in range(steps, 0, -1):
        t = i / steps
        r = int(radius * t)
        alpha = strength * (1 - t) ** 2
        c = tuple(int(ch * alpha) for ch in color)
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c)
    return Image.blend(img, Image.blend(img, overlay, 1.0), 1.0) if False else Image.composite(
        Image.blend(img, overlay, 1.0), img, Image.new("L", img.size, 0)
    )


def draw_glow(img, center, radius, color, strength=0.55):
    base = img.convert("RGBA")
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(glow)
    cx, cy = center
    steps = 50
    for i in range(steps, 0, -1):
        t = i / steps
        r = int(radius * t)
        alpha = int(255 * strength * (1 - t) ** 2)
        draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*color, alpha))
    return Image.alpha_composite(base, glow).convert("RGB")


def load_font(path, size):
    return ImageFont.truetype(path, size)


def draw_spaced(draw, xy, text, font, fill, spacing=2):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + spacing


def round_paste(base, image, box, radius):
    """Вставляет RGBA-изображение в прямоугольник с закруглением."""
    x, y, w, h = box
    resized = image.convert("RGBA").resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    alpha = resized.getchannel("A")
    combined = Image.composite(alpha, mask, Image.new("L", (w, h), 0)) if False else alpha
    base.paste(resized, (x, y), resized)


def make_logo(size):
    return Image.open(LOGO_SMALL).convert("RGBA").resize((size, size), Image.LANCZOS)


def make_cover():
    w, h = 1590, 400
    img = gradient((w, h), NAVY_TOP, NAVY_BOTTOM)
    img = draw_glow(img, (1220, 40), 520, (60, 120, 255), strength=0.55)
    img = draw_glow(img, (260, 360), 420, (166, 226, 46), strength=0.10)
    draw = ImageDraw.Draw(img)

    # тонкая рамка/линия слева для акцента
    draw.rectangle((0, 0, 8, h), fill=LIME)

    # Логотип
    logo = make_logo(210)
    img.paste(logo, (245, 95), logo)

    # Тексты
    x = 500
    draw_spaced(draw, (x, 62), "BOLIK.ONLINE", load_font(FONT_BOLD, 22), LIME, spacing=4)
    draw.text((x, 88), "Bolik online", font=load_font(FONT_BOLD, 82), fill=WHITE)
    draw.text((x, 196), "Программы для Windows: видео, аудио, графика,",
              font=load_font(FONT_REGULAR, 27), fill=TEXT)
    draw.text((x, 234), "разработка, AI, утилиты и драйверы",
              font=load_font(FONT_REGULAR, 27), fill=TEXT)
    draw.text((x, 306), "bolik.online",
              font=load_font(FONT_SEMIBOLD, 26), fill=LIME)

    img.save(HERE / "cover.png")
    img.save(HERE / "cover.jpg", quality=95, subsampling=0)
    print("cover:", img.size)


def make_avatar():
    s = 400
    img = gradient((s, s), NAVY_TOP, NAVY_BOTTOM)
    img = draw_glow(img, (300, 80), 300, (60, 120, 255), strength=0.55)
    img = draw_glow(img, (100, 340), 260, (166, 226, 46), strength=0.10)
    logo = make_logo(300)
    img.paste(logo, (50, 50), logo)
    img.save(HERE / "avatar.png")
    print("avatar:", img.size)


if __name__ == "__main__":
    make_cover()
    make_avatar()
