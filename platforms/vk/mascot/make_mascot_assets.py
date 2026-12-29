"""Маскот «Болик онлайн»: вырезает белый фон и сохраняет прозрачные PNG.

Запуск из корня репозитория:
    python platforms/vk/mascot/make_mascot_assets.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE / "png"


def cutout(src: Path, dst: Path, tol: int = 26):
    im = Image.open(src).convert("RGB")
    arr = np.asarray(im).astype(np.int16)
    # фон: близко к белому со всех сторон
    white = (arr[..., 0] > 255 - tol) & (arr[..., 1] > 255 - tol) & (arr[..., 2] > 255 - tol)
    h, w = white.shape
    bg = np.zeros((h, w), dtype=bool)
    stack = []
    for x in range(w):
        for y in (0, h - 1):
            if white[y, x] and not bg[y, x]:
                bg[y, x] = True
                stack.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if white[y, x] and not bg[y, x]:
                bg[y, x] = True
                stack.append((y, x))
    while stack:
        y, x = stack.pop()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and white[ny, nx] and not bg[ny, nx]:
                bg[ny, nx] = True
                stack.append((ny, nx))
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    rgba = np.dstack([np.asarray(im), alpha])
    out = Image.fromarray(rgba, "RGBA")
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    OUT.mkdir(parents=True, exist_ok=True)
    out.save(dst)
    print(dst.name, out.size)


if __name__ == "__main__":
    pairs = [
        ("mascot_v1_hero.jpg", "mascot_main_hero.png"),
        ("mascot_v2_paintbrush.jpg", "mascot_paintbrush.png"),
        ("mascot_v2_alt.jpg", "mascot_paintbrush_alt.png"),
        ("mascot_v3_laptop.jpg", "mascot_laptop.png"),
        ("mascot_v4_gamepad.jpg", "mascot_gamepad.png"),
    ]
    for src, dst in pairs:
        cutout(HERE / src, OUT / dst)
