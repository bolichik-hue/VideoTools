# Bolik online — фирменная графика площадок и контента

Единый стиль для сообществ, каналов и публикаций: программы, статьи, мультфильмы.

## Основа стиля

- **Бренд:** Bolik online · **Сайт:** https://bolik.online
- **Слоган-перечисление:** Программы, статьи и мультфильмы
- **Логотип:** `..\bolik.online\upload_fixed\assets\logo_small.png` (знак, 128×128) и `logo.png` (полный, 1536×512); цветной знак (графит + жёлтый) — `platforms/common/logo_mark_color.png` (пересборка: `python platforms\vk\make_vk_nano.py`)
- **Шрифты:** Segoe UI — Bold (`segoeuib.ttf`), Semibold (`seguisb.ttf`), Regular (`segoeui.ttf`)

### Палитра

| Назначение | Цвет |
|---|---|
| Тёмный фон (верх градиента) | `#07152E` |
| Синий фон (низ градиента) | `#184094` |
| Акцент (лайм) | `#A6E22E` |
| Основной текст | `#FFFFFF` |
| Вторичный текст | `#DEE7F8` |
| Приглушённый текст | `#96B0DE` |
| Мультфильмы: фон | `#2A105C` → `#225CD6` |
| Мультфильмы: акцент | `#FFC53D` |

### Правила

- Фон — вертикальный градиент navy + мягкие свечения (синее сверху справа, лаймовое снизу слева).
- Логотип не растягивать, не поворачивать; на аватарах занимает ~75% квадрата и рассчитан на круглую обрезку.
- Ключевые элементы баннеров — только внутри безопасной зоны площадки.
- Лайм `#A6E22E` — акцент: кикер, домен, разделители, одна плашка. Не заливать им большие площади.

### Маскот

Главный маскот — **v1 «Герой»** (`platforms/vk/mascot/mascot_v1_hero.jpg`, прозрачный PNG `platforms/vk/mascot/png/mascot_main_hero.png`): угольно-чёрная клякса с огромными глазами, жёлтой короной, поднятым большим пальцем и жёлтыми брызгами.

Дополнительные образы (по темам):
- `mascot_v2_paintbrush.jpg` — с кистью (мультфильмы, афиши, листовки);
- `mascot_v3_laptop.jpg` — за ноутбуком (программы, сайты, боты);
- `mascot_v4_gamepad.jpg` — с геймпадом (игры);
- `mascot_v5_expressions.jpg` — лист эмоций 3×2 (стикеры).

См. `platforms/vk/mascot/README.md`; пересборка PNG с прозрачным фоном: `python platforms\vk\mascot\make_mascot_assets.py`.

## Ассеты площадок

Все файлы сгенерированы из одного мастера (`platforms/brandlib.py`) и лежат в `platforms/<площадка>/`.

| Площадка | Файлы | Размер | Статус / куда загружать |
|---|---|---|---|
| VK — сообщество «Bolik online» | `vk/cover_nano.png` / `cover_nano.jpg`, `vk/avatar_nano.png` (Nano Banana + цветной логотип); `vk/cover.png`, `vk/avatar.png` (базовый navy-вариант) | 1590×400, 400×400 | Обложка Nano Banana загружена 21.12.2026; аватар `avatar_nano.png` — вручную в настройках сообщества (`platforms/vk/README.md`) |
| Дзен — канал «Болик онлайн» | `dzen/avatar_nano.png` / `.jpg` (Nano Banana + цветной логотип), `dzen/avatar.png` (базовый), `dzen/cover.png` | 400×400, 1920×1080 | Аватар Nano Banana загружен 21.12.2026; отдельной обложки в редакторе канала нет — шапка канала = аватар + название + описание |
| YouTube | `youtube/avatar.png`, `youtube/banner.png` | 800×800, 2560×1440 (безопасная зона 1546×423) | Канал не создан |
| Rutube | `rutube/avatar.png`, `rutube/banner.png` | 400×400, 1920×1080 | Канал не создан; размер баннера сверить при загрузке |
| Telegram | `telegram/avatar.png` | 512×512 | Канал не создан |
| Habr — профиль `bolichik` | `habr/avatar.png` (400×400), `habr/avatar_96.png` / `.jpg` (96×96 для загрузки) | 400×400 / 96×96 | Аватар загружен 21.12.2026 (Хабр принимает до 96×96) |
| GitHub — аккаунт `bolichik-hue` | `github/avatar.png`, `github/social-preview.png` | 460×460, 1280×640 | Social preview — в настройках репозитория |
| itch.io | `itchio/cover.png` | 630×500 | Страница не создана |
| Общие мастера | `common/avatar_1024.png`, `common/avatar_circle_preview.png` | 1024×1024, 400×400 | Для новых площадок и проверки круглой обрезки |
| Обложка сайта (og:image) | `..\bolik.online\upload_fixed\assets\og-default.png` | 1200×630 | Уже есть на сайте |

## Шаблоны контента (`platforms/templates/`)

| Файл | Что это | Размер |
|---|---|---|
| `program_videotools_1280x720.png`, `program_videotools_1200x630.png` | Карточка программы: иконка + название + описание + фичи + ссылка | 1280×720, 1200×630 |
| `article_habr_1200x630.png`, `article_habr_1280x720.png` | Обложка статьи (Habr / Дзен / VK) | 1200×630, 1280×720 |
| `cartoon_template_1280x720.png` | Превью мультфильма (YouTube / Rutube / VK Видео) | 1280×720 |
| `cartoon_template_1080x1920.png` | Вертикальная обложка (Shorts / Клипы / Reels) | 1080×1920 |
| `cartoon_template_1080x1080.png` | Квадратный пост для соцсетей | 1080×1080 |

### Как сделать новую обложку

Из папки `publisher`:

```powershell
# Карточка программы
python platforms\make_content.py program --title "Video Tools" --icon ..\bolik.online\upload_fixed\assets\software\videotools.png `
  --subtitle "Конвертация и склейка видео для Windows" --bullets "MP4 · MKV · MOV · WebM · GIF · MP3" `
  --url soft.bolik.online/index.php?slug=videotools --size 1280x720 --out platforms\templates\my_program.png

# Обложка статьи
python platforms\make_content.py article --title "Заголовок статьи" --kicker "СТАТЬЯ · HABR" `
  --size 1200x630 --out platforms\templates\my_article.png

# Превью мультфильма
python platforms\make_content.py cartoon --title "Название мультфильма" --series "Серия 1" --age "0+" `
  --subtitle "Короткое описание" --size 1280x720 --out platforms\templates\my_cartoon.png
```

Повторно собрать примеры и все ассеты площадок:

```powershell
python platforms\make_platforms.py
python platforms\make_content.py --examples
```

## Чек-лист загрузки графики

- [x] VK: обложка `platforms/vk/cover.jpg` загружена (21.12.2026)
- [x] VK: загрузить `platforms/vk/avatar_nano.png` (21.12.2026)
- [x] Дзен: загрузить аватар `platforms/dzen/avatar_nano.png` (21.12.2026)
- [x] Дзен: обновить описание, сайт и VK в Дзен-Студии (21.12.2026)
- [ ] YouTube: создать канал, загрузить аватар и баннер (проверить, что текст в безопасной зоне)
- [ ] Rutube: создать канал, загрузить аватар и баннер
- [ ] Telegram: создать канал, загрузить аватар
- [x] Habr: загрузить аватар профиля `platforms/habr/avatar_96.png` (21.12.2026)
- [ ] GitHub: аватар аккаунта и social preview репозитория VideoTools
- [ ] itch.io: создать страницу, загрузить `platforms/itchio/cover.png`
