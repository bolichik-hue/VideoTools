"""Логотип и аватар маскота для сайта bolik.online.

Берёт мастер-логотип (256x256, графит+жёлтый) и маскота, собирает:
    platforms/site/logo_small.png          — 128x128, белая скруглённая плитка + знак (шапка/фавикон)
    platforms/site/assistant-avatar.png    — 256x256, белая плитка + голова маскота (окно чата)

Запуск из корня publisher:
    python platforms\\site\\make_site_assets.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MASCOT_PNG = ROOT / "platforms" / "vk" / "mascot" / "png" / "mascot_main_hero.png"


def white_tile(src, size, radius, inner, name):
    """Белая скруглённая плитка size×size с содержимым src (вписано в inner×inner)."""
    tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    d.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=(255, 255, 255, 255))
    w, h = src.size
    r = inner / max(w, h)
    s = src.resize((max(1, round(w * r)), max(1, round(h * r))), Image.LANCZOS)
    tile.alpha_composite(s, ((size - s.width) // 2, (size - s.height) // 2))
    tile.save(HERE / name)
    print("saved", name, tile.size)
    return tile


def main():
    master = Image.open(HERE / "logo_master_256.png").convert("RGBA")
    mark = master.crop((16, 5, 234, 222))          # знак без подписи
    white_tile(mark, 128, 28, 96, "logo_small.png")

    mascot = Image.open(MASCOT_PNG).convert("RGBA")
    head = mascot.crop((430, 20, 1030, 620))      # корона, глаза, улыбка
    white_tile(head, 256, 56, 214, "assistant-avatar.png")


if __name__ == "__main__":
    main()
