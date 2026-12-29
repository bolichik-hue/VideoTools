# Дзен — публикация AudioZavod

Канал: **«Болик онлайн»** — https://dzen.ru/id/6b251228e135cb44ad39f178
Оформление канала — общее для всех программ Bolik online (см. `../../../platforms/dzen/README.md`).

## Материалы AudioZavod

- Статья: `article.md`
- Обложка: `../../platforms/templates/article_audiozavod_dzen_1200x630.png` (или карточка программы `../../platforms/templates/program_audiozavod_1200x630.png`)
- Скриншоты для вставки: `../../screenshots/editor.png`, `../../screenshots/ai.png`, `../../screenshots/transcript.png`, `../../screenshots/inspector.png`, `../../screenshots/export.png`, `../../screenshots/help.png`, `../../screenshots/updates.png`, `../../screenshots/toolbar.png`, `../../screenshots/theme-dark.png`, `../../screenshots/theme-light.png`

## Правило обновления статьи

- **Не заменять статью целиком** при выходе новой версии: дописывать в существующую статью отдельным блоком **«Обновление X.Y.Z» / «Что нового в X.Y.Z»** в конец (сохранять комментарии, историю и обложку).
- В `article.md` для нового релиза готовить раздел-дополнение (например, `## Обновление 0.027`), который добавляется в конец уже опубликованной статьи в редакторе Дзен-Студии; полный текст статьи — только для первой публикации.
- Текущая (базовая) статья 0.026: https://dzen.ru/a/azOjRhLaVicdCUbN
- История: статья 0.019 → заменена на 0.024 → заменена на 0.026 (до введения правила); статьи 0.019 и 0.024 удалены.

## UTM-ссылки

- Сайт: https://bolik.online/audiozavod.php?utm_source=zen&utm_medium=article&utm_campaign=audiozavod
- Прямое скачивание: https://bolik.online/Utilits/Audio_zavod/AudioZavod-Setup-0.026.exe

## Публикация

Из Дзен-Студии: https://dzen.ru/profile/editor/id/6b251228e135cb44ad39f178 → «Статьи». Первая публикация — «Создать статью» (заголовок и текст — из `article.md`, обложка и скриншоты загружаются в редакторе). Обновления версий — правкой существующей статьи (дописать блок «Обновление X.Y.Z» в конец).

## Тон

«История создания / как устроено»: путь проекта (от MVP до 0.026), стек (Python/FastAPI + Canvas/Web Audio, pywebview/WebView2), неочевидные технические решения (AI-модули на CPU, VST3/VST2-хост, автоматизация эффектов и точное серверное превью, LUFS, MIDI, облачная синхронизация), честные ограничения.
