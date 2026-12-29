# План структуры ссылок сообщества ВКонтакте «Bolik online»

**Сообщество:** https://vk.com/bolik_online (`id: -191694388`)  
**Дата анализа:** 28 декабря 2026 г.  
**Аналитик:** DimAgent  

---

## 1. Проверка продуктовых URL и UTM-параметров

### 1.1. Video Tools
- **Исходный URL:** `https://bolik.online/videotools.php`
- **Фактический URL (редирект):** `https://soft.bolik.online/videotools.php` (HTTP 200 OK)
- **Заголовок страницы (Title):** `Video Tools — конвертер видео — Болик онлайн`
- **Краткое описание:** Конвертер и склейка видео для Windows (офлайн-приложение, v0.17.0) и браузерный онлайн-инструмент (до ~500 МБ). Поддержка MP4, MKV, MOV, WebM, AVI, GIF, H.265/HEVC, AV1, ProRes, обработка субтитров, извлечение аудио и пакетная склейка клипов. Без рекламы и водяных знаков.
- **UTM-ссылка:** `https://bolik.online/videotools.php?utm_source=vk&utm_medium=social&utm_campaign=videotools`  
  *Статус:* Проверено. UTM-параметры полностью сохраняются при перенаправлении на `soft.bolik.online`.

### 1.2. AudioZavod
- **Исходный URL:** `https://bolik.online/audiozavod.php`
- **Фактический URL (редирект):** `https://soft.bolik.online/audiozavod.php` (HTTP 200 OK)
- **Заголовок страницы (Title):** `AudioZavod — аудиоредактор с AI для Windows | Болик онлайн`
- **Краткое описание:** Бесплатный локальный аудиоредактор для Windows (v0.021). Неразрушающий многодорожечный монтаж, 11 встроенных эффектов, цепочка VST3-плагинов, автоматизация параметров и локальные AI-модули (транскрипция Whisper в метки/SRT, удаление пауз, шумоподавление, стемы Demucs, анализ микса, синтез речи TTS).
- **UTM-ссылка:** `https://bolik.online/audiozavod.php?utm_source=vk&utm_medium=social&utm_campaign=audiozavod`  
  *Статус:* Проверено. UTM-параметры корректно сохраняются при перенаправлении на `soft.bolik.online`.

---

## 2. Анализ текущего блока «Ссылки» сообщества VK

По результатам проверки через VK API (`groups.getById` для `bolik_online` с полем `links`):
1. **Текущие ссылки в блоке (6 шт.):**
   - `Video Tools: конвертер и склейка видео для Windows без рекламы и водяных знаков` (`https://vk.com/@bolik_online-video-tools-konverter-i-skleika-video-dlya-windows-bez-rekla`)
   - `Скачать Video Tools` (`https://github.com/bolichik-hue/VideoTools/releases/latest`)
   - `Video Tools` (`https://bolik.online/videotools.php?utm_source=vk&utm_medium=social&utm_campaign=videotools`)
   - `GitHub` (`https://github.com/bolichik-hue`)
   - `Хабр` (`https://habr.com/ru/users/bolichik/`)
   - `Сайт и каталог` (`https://bolik.online`)

2. **Проверка ссылки на Дзен:**
   - В блоке ссылок (`links`) ссылка на Дзен **отсутствует**.
   - Ссылка на Дзен (`https://dzen.ru/id/6b251228e135cb44ad39f178`) есть только в текстовом описании (`description`) группы.

---

## 3. Итоговый план оптимизации блока «Ссылки»

### Ограничения и правила ВКонтакте:
- Максимальная длина пользовательского названия ссылки — **40 символов**.
- В первом экране блока отображаются первые ссылки, поэтому продуктовые страницы и главный сайт должны быть на первых позициях.
- Прямая ссылка на скачивание Video Tools с GitHub (`releases/latest`) удаляется, так как загрузка файла и онлайн-версия доступны на продуктовой странице `https://bolik.online/videotools.php`. Это унифицирует воронку трафика и собирает сквозную статистику через UTM.

### Таблица плана ссылок

| Действие | Название | URL | Описание |
| :--- | :--- | :--- | :--- |
| **Оставить** | `Сайт и каталог` | `https://bolik.online` | Главный сайт бренда и каталог программ |
| **Оставить** | `Video Tools` | `https://bolik.online/videotools.php?utm_source=vk&utm_medium=social&utm_campaign=videotools` | Страница продукта Video Tools (конвертер и склейка видео) с UTM |
| **Добавить** | `AudioZavod` | `https://bolik.online/audiozavod.php?utm_source=vk&utm_medium=social&utm_campaign=audiozavod` | Страница продукта AudioZavod (AI-аудиоредактор для Windows) с UTM |
| **Добавить** | `Дзен` | `https://dzen.ru/id/6b251228e135cb44ad39f178` | Канал бренда на Дзене со статьями и обзорами |
| **Оставить** | `Хабр` | `https://habr.com/ru/users/bolichik/` | Профиль автора и статьи на Хабре |
| **Оставить** | `GitHub` | `https://github.com/bolichik-hue` | Репозиторий исходного кода проектов бренда |
| **Оставить** | `Статья о Video Tools` | `https://vk.com/@bolik_online-video-tools-konverter-i-skleika-video-dlya-windows-bez-rekla` | Обзорная статья VK-лонгрид о продукте Video Tools |
| **Удалить** | `Скачать Video Tools` | `https://github.com/bolichik-hue/VideoTools/releases/latest` | Удалить лишний дубль (загрузка осуществляется со страницы Video Tools) |

---

## 4. Примечания по внедрению

1. **Порядок ссылок:** Ссылки расположены строго по приоритету целевого действия: Сайт каталога → Флагманские продукты (Video Tools, AudioZavod) → Медиа-площадки (Дзен, Хабр, GitHub) → Внутриплатформенный контент (VK-статья).
2. **Лимиты названий:** Все названия укладываются в лимит 40 символов (`Сайт и каталог` — 14, `Video Tools` — 11, `AudioZavod` — 10, `Дзен` — 4, `Хабр` — 4, `GitHub` — 6, `Статья о Video Tools` — 21).
3. **Управление ссылками ВКонтакте:** Поскольку текущий VK CLI не поддерживает управление блоком ссылок через API, изменения вносятся вручную администратором сообщества в разделе *Управление → Ссылки*.
