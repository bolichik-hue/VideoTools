"""Фирменный стиль Bolik online: палитра, шрифты, логотип, общие примитивы.

Используется скриптами make_platforms.py и make_content.py.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SITE_ASSETS = ROOT.parent / "bolik.online" / "upload_fixed" / "assets"
LOGO_MARK = SITE_ASSETS / "logo_small.png"
LOGO_FULL = SITE_ASSETS / "logo.png"
SOFTWARE_DIR = SITE_ASSETS / "software"
SCREENSHOTS = ROOT / "screenshots"

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_SEMIBOLD = r"C:\Windows\Fonts\seguisb.ttf"
FONT_REGULAR = r"C:\Windows\Fonts\segoeui.ttf"

# Палитра (совпадает с обложкой VK-сообщества)
NAVY_TOP = (7, 21, 46)
NAVY_BOTTOM = (24, 64, 148)
LIME = (166, 226, 46)
WHITE = (255, 255, 255)
TEXT = (222, 231, 248)
MUTED = (150, 176, 222)

# Палитра для развлекательного контента (мультфильмы)
TOON_TOP = (42, 16, 92)
TOON_BOTTOM = (34, 92, 214)
TOON_ACCENT = (255, 197, 61)

BRAND = "Bolik online"
DOMAIN = "bolik.online"
KICKER = "BOLIK.ONLINE"
TAGLINE = "Программы, статьи и мультфильмы"
DESCRIPTION = "Программы для Windows: видео, аудио, графика, разработка, AI, утилиты и драйверы"


def font(path, size):
    return ImageFont.truetype(path, size)


def vertical_gradient(size, top, bottom):
    w, h = size
    col = Image.new("RGB", (1, h))
    px = col.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return col.resize((w, h), Image.BILINEAR)


def draw_glow(img, center, radius, color, strength=0.55):
    """Мягкое радиальное свечение поверх изображения."""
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


def background(size, top=NAVY_TOP, bottom=NAVY_BOTTOM, glows=None):
    img = vertical_gradient(size, top, bottom)
    if glows is None:
        w, h = size
        glows = [
            ((int(w * 0.77), int(h * 0.10)), max(w, h) // 3, (60, 120, 255), 0.55),
            ((int(w * 0.16), int(h * 0.90)), max(w, h) // 4, LIME, 0.10),
        ]
    for center, radius, color, strength in glows:
        img = draw_glow(img, center, radius, color, strength)
    return img


def load_logo(size):
    return Image.open(LOGO_MARK).convert("RGBA").resize((size, size), Image.LANCZOS)


def draw_spaced(draw, xy, text, fnt, fill, spacing=2):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing
    return x


def spaced_width(draw, text, fnt, spacing=2):
    return sum(draw.textlength(ch, font=fnt) + spacing for ch in text) - spacing


def wrap_text(draw, text, fnt, max_width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def fit_text(draw, text, path, max_width, max_height, start, minimum=18, line_gap=1.12):
    """Подбирает размер шрифта, чтобы текст уместился в max_width x max_height."""
    size = start
    while size > minimum:
        fnt = font(path, size)
        lines = wrap_text(draw, text, fnt, max_width)
        lh = int(size * line_gap)
        if all(draw.textlength(line, font=fnt) <= max_width for line in lines) and lh * len(lines) <= max_height:
            return fnt, lines, lh
        size -= 2
    fnt = font(path, minimum)
    lines = wrap_text(draw, text, fnt, max_width)
    return fnt, lines, int(minimum * line_gap)


def draw_lines(draw, xy, lines, fnt, fill, line_height, anchor="la"):
    x, y = xy
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill, anchor=anchor)
        y += line_height
    return y


def rounded_image(image, size, radius):
    """Возвращает RGBA-изображение size x size с закруглёнными углами."""
    resized = image.convert("RGBA").resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    alpha = resized.getchannel("A")
    from PIL import ImageChops
    resized.putalpha(ImageChops.multiply(alpha, mask))
    return resized


def save(img, path, jpg_quality=95):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() in (".jpg", ".jpeg"):
        img.convert("RGB").save(path, quality=jpg_quality, subsampling=0)
    else:
        img.save(path)
    return path


def avatar_master(size=1024):
    """Мастер-аватар бренда (квадрат, рассчитан на круглую обрезку)."""
    img = background((size, size))
    logo_size = int(size * 0.75)
    logo = load_logo(logo_size)
    off = (size - logo_size) // 2
    img.paste(logo, (off, off), logo)
    return img
