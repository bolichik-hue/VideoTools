"""Генерация контентных обложек Bolik online: программы, статьи, мультфильмы.

Примеры использования (из папки publisher):
    python platforms/make_content.py --examples
    python platforms/make_content.py program --title "Video Tools" --icon ../bolik.online/upload_fixed/assets/software/videotools.png --subtitle "..." --url soft.bolik.online/index.php?slug=videotools --bullets "MP4 · MKV · MOV" --size 1280x720 --out templates/my_program.png
    python platforms/make_content.py article --title "..." --kicker "СТАТЬЯ · HABR" --size 1200x630 --out templates/my_article.png
    python platforms/make_content.py cartoon --title "..." --series "Серия 1" --age "0+" --size 1080x1920 --out templates/my_cartoon.png
"""
import argparse
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import brandlib as B

HERE = B.HERE


def parse_size(text):
    m = re.match(r"^(\d+)x(\d+)$", text.strip().lower())
    if not m:
        raise argparse.ArgumentTypeError("Размер должен быть в формате ШИРИНАxВЫСОТА, например 1280x720")
    return int(m.group(1)), int(m.group(2))


def accent_bar(draw, w, h, width=8):
    draw.rectangle((0, 0, width, h), fill=B.LIME)


# --- программа --------------------------------------------------------------

def render_program(size, title, subtitle="", url="", bullets="", icon=None, badge="Windows 10/11 · бесплатно"):
    w, h = size
    s = w / 1280.0
    img = B.background((w, h))
    draw = ImageDraw.Draw(img)
    accent_bar(draw, w, h, max(6, int(8 * s)))

    pad = int(70 * s)
    eyebrow_font = B.font(B.FONT_SEMIBOLD, max(14, int(20 * s)))
    k = "BOLIK.ONLINE · ПРОГРАММА"
    B.draw_spaced(draw, (pad, int(54 * s)), k, eyebrow_font, B.LIME, max(2, int(4 * s)))

    # иконка программы
    icon_size = int(236 * s)
    ix, iy = pad, int((h - icon_size) // 2 + 18 * s)
    if icon:
        icon_img = Image.open(icon).convert("RGBA").resize((icon_size, icon_size), Image.LANCZOS)
        img.paste(icon_img, (ix, iy), icon_img)

    tx = pad + icon_size + int(46 * s)
    tw = w - tx - pad
    bottom_reserve = int(96 * s)
    title_top = int(118 * s)
    max_title_h = int((h - title_top - bottom_reserve) * (0.44 if subtitle else 0.70))
    title_font, title_lines, lh = B.fit_text(draw, title, B.FONT_BOLD, tw, max_title_h, int(84 * s), minimum=int(34 * s), line_gap=1.06)
    y = title_top + max(0, int((h - title_top - bottom_reserve - lh * len(title_lines)) * 0.16))
    y = B.draw_lines(draw, (tx, y), title_lines, title_font, B.WHITE, lh)
    y += int(10 * s)

    if subtitle:
        sub_font, sub_lines, slh = B.fit_text(draw, subtitle, B.FONT_REGULAR, tw, int(150 * s), int(32 * s), minimum=int(20 * s), line_gap=1.22)
        y = B.draw_lines(draw, (tx, y), sub_lines, sub_font, B.TEXT, slh)
        y += int(14 * s)

    if bullets:
        bul_font, bul_lines, blh = B.fit_text(draw, bullets, B.FONT_SEMIBOLD, tw, int(108 * s), int(25 * s), minimum=int(16 * s), line_gap=1.25)
        y = B.draw_lines(draw, (tx, y), bul_lines, bul_font, B.LIME, blh)

    # нижняя строка
    by = h - int(64 * s)
    if url:
        draw.text((pad, by), url, font=B.font(B.FONT_SEMIBOLD, max(14, int(27 * s))), fill=B.LIME)
    if badge:
        draw.text((w - pad, by), badge, font=B.font(B.FONT_REGULAR, max(12, int(22 * s))), fill=B.MUTED, anchor="ra")
    return img


# --- статья -----------------------------------------------------------------

def render_article(size, title, kicker="СТАТЬЯ", subtitle="", url=None):
    w, h = size
    s = w / 1200.0
    img = B.background((w, h))
    draw = ImageDraw.Draw(img)
    accent_bar(draw, w, h, max(6, int(8 * s)))
    pad = int(64 * s)

    # шапка: логотип + имя бренда
    logo_size = int(56 * s)
    logo = B.load_logo(logo_size)
    img.paste(logo, (pad, int(46 * s)), logo)
    head_font = B.font(B.FONT_SEMIBOLD, max(13, int(19 * s)))
    B.draw_spaced(draw, (pad + logo_size + int(16 * s), int(62 * s)), B.KICKER, head_font, B.LIME, max(2, int(4 * s)))
    if kicker:
        kf = B.font(B.FONT_SEMIBOLD, max(13, int(18 * s)))
        kw = B.spaced_width(draw, kicker, kf, max(2, int(3 * s)))
        B.draw_spaced(draw, (w - pad - int(kw), int(62 * s)), kicker, kf, B.MUTED, max(2, int(3 * s)))

    title_top = int(142 * s)
    bottom = int(112 * s)
    title_font, lines, lh = B.fit_text(draw, title, B.FONT_BOLD, w - 2 * pad, h - title_top - bottom, int(70 * s), minimum=int(32 * s), line_gap=1.08)
    y = B.draw_lines(draw, (pad, title_top), lines, title_font, B.WHITE, lh)
    y += int(12 * s)

    if subtitle:
        sub_font, sub_lines, slh = B.fit_text(draw, subtitle, B.FONT_REGULAR, w - 2 * pad, int(110 * s), int(28 * s), minimum=int(18 * s), line_gap=1.22)
        B.draw_lines(draw, (pad, y), sub_lines, sub_font, B.TEXT, slh)

    # нижняя строка
    line_y = h - int(84 * s)
    draw.rectangle((pad, line_y, pad + int(64 * s), line_y + int(5 * s)), fill=B.LIME)
    draw.text((pad, line_y + int(18 * s)), url or B.DOMAIN, font=B.font(B.FONT_SEMIBOLD, max(14, int(25 * s))), fill=B.LIME)
    return img


# --- мультфильм -------------------------------------------------------------

def _toon_background(size):
    w, h = size
    img = B.vertical_gradient(size, B.TOON_TOP, B.TOON_BOTTOM)
    img = B.draw_glow(img, (int(w * 0.80), int(h * 0.16)), max(w, h) // 3, (86, 180, 255), 0.55)
    img = B.draw_glow(img, (int(w * 0.14), int(h * 0.88)), max(w, h) // 4, B.LIME, 0.14)
    img = B.draw_glow(img, (int(w * 0.50), int(h * 0.52)), max(w, h) // 6, B.TOON_ACCENT, 0.10)
    draw = ImageDraw.Draw(img)
    # декоративные полупрозрачные круги
    overlay = Image.new("RGBA", size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for cx, cy, r, col in [
        (int(w * 0.90), int(h * 0.84), int(min(w, h) * 0.28), (255, 197, 61)),
        (int(w * 0.06), int(h * 0.12), int(min(w, h) * 0.22), (166, 226, 46)),
        (int(w * 0.72), int(h * 0.06), int(min(w, h) * 0.10), (255, 255, 255)),
        (int(w * 0.10), int(h * 0.70), int(min(w, h) * 0.07), (255, 255, 255)),
    ]:
        od.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(*col, 90), width=max(3, min(w, h) // 180))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    return img


def _pill(draw, xy, text, fnt, bg, fg, pad_x=18, pad_y=8, radius=None):
    x, y = xy
    tw = draw.textlength(text, font=fnt)
    bbox = draw.textbbox((0, 0), text, font=fnt)
    th = bbox[3] - bbox[1]
    w = int(tw + pad_x * 2)
    h = int(th + pad_y * 2)
    radius = radius if radius is not None else h // 2
    draw.rounded_rectangle((x, y, x + w, y + h), radius=radius, fill=bg)
    draw.text((x + w // 2, y + h // 2), text, font=fnt, fill=fg, anchor="mm")
    return w, h


def render_cartoon(size, title, series="", age="0+", subtitle="", url=None):
    w, h = size
    vertical = h > w
    s = (w if vertical else w) / 1280.0 if not vertical else w / 1080.0
    img = _toon_background((w, h))
    draw = ImageDraw.Draw(img)
    pad = int((70 if vertical else 64) * s)

    # верхняя строка: логотип + бренд + возрастной значок
    logo_size = int(72 * s)
    logo = B.load_logo(logo_size)
    img.paste(logo, (pad, int(46 * s)), logo)
    head_font = B.font(B.FONT_SEMIBOLD, max(13, int(21 * s)))
    B.draw_spaced(draw, (pad + logo_size + int(14 * s), int(66 * s)), B.KICKER, head_font, B.WHITE, max(2, int(4 * s)))
    if age:
        age_font = B.font(B.FONT_BOLD, max(14, int(26 * s)))
        aw = int(draw.textlength(age, font=age_font) + 26 * s)
        ah = int(age_font.size * 1.5)
        ax = w - pad - aw
        ay = int(44 * s)
        draw.rounded_rectangle((ax, ay, ax + aw, ay + ah), radius=int(10 * s), outline=B.WHITE, width=max(2, int(3 * s)))
        draw.text((ax + aw // 2, ay + ah // 2), age, font=age_font, fill=B.WHITE, anchor="mm")

    # плашка серии
    y = int(h * (0.30 if vertical else 0.34))
    if series:
        ser_font = B.font(B.FONT_BOLD, max(14, int(28 * s)))
        sw, sh = _pill(draw, (pad, y), series, ser_font, B.TOON_ACCENT, (18, 12, 48), pad_x=int(22 * s), pad_y=int(10 * s))
        y += sh + int(22 * s)

    # заголовок
    tw = w - 2 * pad
    max_h = int(h * (0.34 if vertical else 0.36))
    title_font, lines, lh = B.fit_text(draw, title, B.FONT_BOLD, tw, max_h, int(96 * s) if not vertical else int(104 * s), minimum=int(40 * s), line_gap=1.06)
    # тень
    shadow = (16, 8, 48)
    sy = y + int(4 * s)
    for line in lines:
        draw.text((pad + int(4 * s), sy + int(5 * s)), line, font=title_font, fill=shadow)
        sy += lh
    y = B.draw_lines(draw, (pad, y), lines, title_font, B.WHITE, lh)
    y += int(10 * s)
    draw.rectangle((pad, y, pad + int(120 * s), y + int(8 * s)), fill=B.LIME)
    y += int(18 * s)

    if subtitle:
        sub_font, sub_lines, slh = B.fit_text(draw, subtitle, B.FONT_REGULAR, tw, int(h * 0.14), int(32 * s), minimum=int(20 * s), line_gap=1.22)
        B.draw_lines(draw, (pad, y), sub_lines, sub_font, B.TEXT, slh)

    if url or not vertical:
        draw.text((pad, h - int(72 * s)), url or B.DOMAIN, font=B.font(B.FONT_SEMIBOLD, max(14, int(26 * s))), fill=B.LIME)
    return img


# --- примеры ----------------------------------------------------------------

def examples():
    software = B.SOFTWARE_DIR
    tpl = HERE / "templates"
    out = []

    def emit(name, img):
        path = B.save(img, tpl / name)
        out.append((name, img.size))
        return path

    vt_icon = software / "videotools.png"
    for size, suffix in [((1280, 720), "1280x720"), ((1200, 630), "1200x630")]:
        emit(f"program_videotools_{suffix}.png", render_program(
            size,
            title="Video Tools",
            subtitle="Конвертация и склейка видео для Windows без рекламы и водяных знаков",
            bullets="MP4 · MKV · MOV · WebM · GIF · MP3",
            url="soft.bolik.online/index.php?slug=videotools",
            icon=vt_icon if vt_icon.exists() else None,
        ))

    for size, suffix in [((1200, 630), "1200x630"), ((1280, 720), "1280x720")]:
        emit(f"article_habr_{suffix}.png", render_article(
            size,
            title="Video Tools: как устроен конвертер видео на Python и ffmpeg для Windows",
            kicker="СТАТЬЯ · HABR",
            subtitle="",
            url="soft.bolik.online/index.php?slug=videotools",
        ))

    for size, suffix in [((1280, 720), "1280x720"), ((1080, 1920), "1080x1920"), ((1080, 1080), "1080x1080")]:
        emit(f"cartoon_template_{suffix}.png", render_cartoon(
            size,
            title="Название мультфильма",
            series="Серия 1",
            age="0+",
            subtitle="Короткое описание серии",
        ))
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description="Обложки Bolik online: программы, статьи, мультфильмы")
    parser.add_argument("--examples", action="store_true", help="сгенерировать примеры в platforms/templates/")
    sub = parser.add_subparsers(dest="kind")

    p = sub.add_parser("program")
    p.add_argument("--title", required=True)
    p.add_argument("--icon")
    p.add_argument("--subtitle", default="")
    p.add_argument("--bullets", default="")
    p.add_argument("--url", default="")
    p.add_argument("--badge", default="Windows 10/11 · бесплатно")
    p.add_argument("--size", type=parse_size, default=(1280, 720))
    p.add_argument("--out", required=True)

    a = sub.add_parser("article")
    a.add_argument("--title", required=True)
    a.add_argument("--kicker", default="СТАТЬЯ")
    a.add_argument("--subtitle", default="")
    a.add_argument("--url", default=B.DOMAIN)
    a.add_argument("--size", type=parse_size, default=(1200, 630))
    a.add_argument("--out", required=True)

    c = sub.add_parser("cartoon")
    c.add_argument("--title", required=True)
    c.add_argument("--series", default="")
    c.add_argument("--age", default="0+")
    c.add_argument("--subtitle", default="")
    c.add_argument("--url", default=B.DOMAIN)
    c.add_argument("--size", type=parse_size, default=(1280, 720))
    c.add_argument("--out", required=True)

    args = parser.parse_args(argv)
    if args.examples:
        for name, size in examples():
            print(f"templates/{name}: {size[0]}x{size[1]}")
        return 0
    if args.kind == "program":
        img = render_program(args.size, args.title, args.subtitle, args.url, args.bullets, args.icon, args.badge)
    elif args.kind == "article":
        img = render_article(args.size, args.title, args.kicker, args.subtitle, args.url)
    elif args.kind == "cartoon":
        img = render_cartoon(args.size, args.title, args.series, args.age, args.subtitle, args.url)
    else:
        parser.print_help()
        return 2
    path = B.save(img, Path(args.out))
    print(f"{path}: {img.size[0]}x{img.size[1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
