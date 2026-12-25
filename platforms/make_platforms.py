"""Генерация фирменной графики площадок Bolik online.

Запуск из папки publisher:
    python platforms/make_platforms.py            # все площадки
    python platforms/make_platforms.py youtube    # только выбранные
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import brandlib as B

HERE = B.HERE
GENERATED = []


def out(rel_path, img):
    path = B.save(img, HERE / rel_path)
    GENERATED.append((rel_path, img.size))
    return path


def make_avatar(size, rel_path):
    master = B.avatar_master(1024)
    img = master.resize((size, size), Image.LANCZOS)
    return out(rel_path, img)


def compose_panel(img, box, logo_size, title_size, tagline_size, kicker_size, site_size, gap=44):
    """Горизонтальная композиция: логотип + подпись бренда, по центру box."""
    draw = ImageDraw.Draw(img)
    x0, y0, bw, bh = box
    kicker_font = B.font(B.FONT_SEMIBOLD, kicker_size)
    title_font = B.font(B.FONT_BOLD, title_size)
    tag_font = B.font(B.FONT_REGULAR, tagline_size)
    site_font = B.font(B.FONT_SEMIBOLD, site_size)
    spacing = max(2, kicker_size // 6)

    tw = int(max(
        B.spaced_width(draw, B.KICKER, kicker_font, spacing),
        draw.textlength(B.BRAND, font=title_font),
        draw.textlength(B.TAGLINE, font=tag_font),
        draw.textlength(B.DOMAIN, font=site_font),
    ))
    kh = int(kicker_size * 1.2)
    th = int(title_size * 1.22)
    gh = int(tagline_size * 1.3)
    sh = int(site_size * 1.3)
    gap1 = int(title_size * 0.10)
    gap2 = int(tagline_size * 0.35)
    gap3 = int(site_size * 0.40)
    block_h = kh + gap1 + th + gap2 + gh + gap3 + sh
    block_w = logo_size + gap + tw
    if block_w > bw:
        raise ValueError(f"Панель шире безопасной зоны: {block_w} > {bw}")

    start_x = x0 + (bw - block_w) // 2
    start_y = y0 + (bh - block_h) // 2
    logo = B.load_logo(logo_size)
    img.paste(logo, (start_x, start_y + (block_h - logo_size) // 2), logo)

    tx = start_x + logo_size + gap
    y = start_y
    B.draw_spaced(draw, (tx, y), B.KICKER, kicker_font, B.LIME, spacing)
    y += kh + gap1
    draw.text((tx, y), B.BRAND, font=title_font, fill=B.WHITE)
    y += th + gap2
    draw.text((tx, y), B.TAGLINE, font=tag_font, fill=B.TEXT)
    y += gh + gap3
    draw.text((tx, y), B.DOMAIN, font=site_font, fill=B.LIME)
    return img


def compose_stack(img, box, logo_size, title_size, kicker_size, tagline_size, site_size):
    """Вертикальная композиция по центру box (для квадратных/узких обложек)."""
    draw = ImageDraw.Draw(img)
    x0, y0, bw, bh = box
    kicker_font = B.font(B.FONT_SEMIBOLD, kicker_size)
    title_font = B.font(B.FONT_BOLD, title_size)
    tag_font = B.font(B.FONT_REGULAR, tagline_size)
    site_font = B.font(B.FONT_SEMIBOLD, site_size)
    spacing = max(2, kicker_size // 5)

    kh, th = int(kicker_size * 1.2), int(title_size * 1.22)
    gh, sh = int(tagline_size * 1.3), int(site_size * 1.3)
    block_h = logo_size + 26 + kh + 10 + th + 14 + gh + 12 + sh
    y = y0 + (bh - block_h) // 2
    logo = B.load_logo(logo_size)
    img.paste(logo, (x0 + (bw - logo_size) // 2, y), logo)
    y += logo_size + 26
    cx = x0 + bw // 2
    kw = int(B.spaced_width(draw, B.KICKER, kicker_font, spacing))
    B.draw_spaced(draw, (cx - kw // 2, y), B.KICKER, kicker_font, B.LIME, spacing)
    y += kh + 10
    draw.text((cx, y), B.BRAND, font=title_font, fill=B.WHITE, anchor="ma")
    y += th + 14
    draw.text((cx, y), B.TAGLINE, font=tag_font, fill=B.TEXT, anchor="ma")
    y += gh + 12
    draw.text((cx, y), B.DOMAIN, font=site_font, fill=B.LIME, anchor="ma")
    return img


def banner(size, panel):
    img = B.background(size)
    panel(img)
    return img


# --- площадки ---------------------------------------------------------------

def make_vk():
    make_avatar(400, "vk/avatar.png")
    w, h = 1590, 400
    safe_w = 1190
    safe = ((w - safe_w) // 2, 0, safe_w, h)
    img = banner((w, h), lambda im: compose_panel(
        im, safe, logo_size=190, title_size=80,
        tagline_size=30, kicker_size=20, site_size=28, gap=40))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 8, h), fill=B.LIME)
    out("vk/cover.png", img)
    B.save(img, HERE / "vk" / "cover.jpg")


def make_dzen():
    make_avatar(400, "dzen/avatar.png")
    img = banner((1920, 1080), lambda im: compose_panel(
        im, (160, 210, 1600, 660), logo_size=260, title_size=122,
        tagline_size=40, kicker_size=26, site_size=38, gap=52))
    out("dzen/cover.png", img)


def make_youtube():
    make_avatar(800, "youtube/avatar.png")
    w, h = 2560, 1440
    safe_w, safe_h = 1546, 423
    safe = ((w - safe_w) // 2, (h - safe_h) // 2, safe_w, safe_h)
    img = banner((w, h), lambda im: compose_panel(
        im, safe, logo_size=230, title_size=112,
        tagline_size=38, kicker_size=24, site_size=34, gap=46))
    out("youtube/banner.png", img)


def make_rutube():
    make_avatar(400, "rutube/avatar.png")
    img = banner((1920, 1080), lambda im: compose_panel(
        im, (160, 210, 1600, 660), logo_size=260, title_size=122,
        tagline_size=40, kicker_size=26, site_size=38, gap=52))
    out("rutube/banner.png", img)


def make_telegram():
    make_avatar(512, "telegram/avatar.png")


def make_habr():
    make_avatar(400, "habr/avatar.png")


def make_github():
    make_avatar(460, "github/avatar.png")
    img = banner((1280, 640), lambda im: compose_panel(
        im, (60, 60, 1160, 520), logo_size=210, title_size=92,
        tagline_size=34, kicker_size=22, site_size=30, gap=40))
    out("github/social-preview.png", img)


def make_itchio():
    img = banner((630, 500), lambda im: compose_stack(
        im, (40, 30, 550, 440), logo_size=150, title_size=54,
        kicker_size=17, tagline_size=22, site_size=22))
    out("itchio/cover.png", img)


def make_common():
    out("common/avatar_1024.png", B.avatar_master(1024))
    # Проверка круглой обрезки (как в VK/YouTube/Telegram)
    master = B.avatar_master(400).convert("RGBA")
    mask = Image.new("L", (400, 400), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 399, 399), fill=255)
    circle = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    circle.paste(master, (0, 0), mask)
    out("common/avatar_circle_preview.png", circle)


MAKERS = {
    "common": make_common,
    "vk": make_vk,
    "dzen": make_dzen,
    "youtube": make_youtube,
    "rutube": make_rutube,
    "telegram": make_telegram,
    "habr": make_habr,
    "github": make_github,
    "itchio": make_itchio,
}


def main(argv):
    names = argv or list(MAKERS)
    for name in names:
        if name not in MAKERS:
            print("Неизвестная площадка:", name, "| доступно:", ", ".join(MAKERS))
            return 1
        MAKERS[name]()
    for rel, size in GENERATED:
        print(f"{rel}: {size[0]}x{size[1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
