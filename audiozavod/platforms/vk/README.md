# ВКонтакте — публикация AudioZavod

Сообщество: **Bolik online** — https://vk.com/bolik_online · id `-191694388` · screen_name `bolik_online`
Оформление сообщества — общее для всех программ Bolik online (см. `../../../platforms/vk/README.md` и `../../../PLATFORMS.md`).

## Материалы AudioZavod

- Лонгрид (статья): `longread.md`
- Короткий пост-анонс: `post.md`
- Обложка статьи / картинка к посту: `../../platforms/templates/article_audiozavod_vk_1280x720.png` (или карточка программы `../../platforms/templates/program_audiozavod_1280x720.png`)
- Скриншоты для вставки: `../../screenshots/editor.png`, `../../screenshots/ai.png`, `../../screenshots/transcript.png`, `../../screenshots/inspector.png`, `../../screenshots/help.png`, `../../screenshots/toolbar.png`, `../../screenshots/theme-dark.png`, `../../screenshots/theme-light.png`

## Правило обновления статьи

- **Не заменять статью целиком** при выходе новой версии: дописывать в существующую статью отдельным блоком **«Обновление X.Y.Z» / «Что нового в X.Y.Z»** в конец (сохранять комментарии, историю и обложку статьи).
- В `longread.md` для нового релиза готовить раздел-дополнение (например, `## Обновление 0.027`), который добавляется в конец уже опубликованной статьи в редакторе VK; полный текст статьи — только для первой публикации.
- Пост-анонс версии — новый пост в сообществе (со скриншотами), старые посты остаются в истории.
- Текущая (базовая) статья 0.026: https://vk.com/@bolik_online-audiozavod-0026-obnovlennyi-interfeis-i-proslushivanie-s-mes
- История: статья 0.019 → заменена на 0.024 → заменена на 0.026 (до введения правила); статья 0.024 удалена.

## UTM-ссылки

- Статья: https://bolik.online/audiozavod.php?utm_source=vk&utm_medium=article&utm_campaign=audiozavod
- Пост: https://bolik.online/audiozavod.php?utm_source=vk&utm_medium=social&utm_campaign=audiozavod
- Прямое скачивание (если нужно): https://bolik.online/Utilits/Audio_zavod/AudioZavod-Setup-0.026.exe

## Публикация через CLI

Из папки `..\..\..\..\vk.bolik.online` (нужен `.env` с `VK_TOKEN`/`VK_USER_TOKEN`):

```powershell
node vk.mjs check
node vk.mjs post "<текст поста>"
node vk.mjs wall --count 20
```

Пост-анонс публикуется через CLI (`node vk.mjs post`), скриншоты добавляются через веб-интерфейс редактирования записи (ключ сообщества не умеет `photos.getWallUploadServer`). Статья-лонгрид (VK-article) публикуется и редактируется через веб-интерфейс сообщества («Управление → Статьи»); обложка — `article_audiozavod_vk_1280x720.png`.

## Хештеги

`#AudioZavod #аудиоредактор #монтажзвука #подкасты #Windows #бесплатныепрограммы #bolikonline`

## Тон

Авторский, от первого лица, без рекламной воды: локальность (файлы никуда не загружаются), бесплатность, конкретные бытовые задачи (подкаст, запись с микрофона, чистка от пауз и шума, LUFS-нормализация), честные ограничения.
