# ВКонтакте — публикация AudioZavod

Сообщество: **Bolik online** — https://vk.com/bolik_online · id `-191694388` · screen_name `bolik_online`
Оформление сообщества — общее для всех программ Bolik online (см. `../../../platforms/vk/README.md` и `../../../PLATFORMS.md`).

## Материалы AudioZavod

- Лонгрид (статья): `longread.md`
- Короткий пост-анонс: `post.md`
- Обложка статьи / картинка к посту: `../../platforms/templates/article_audiozavod_vk_1280x720.png` (или карточка программы `../../platforms/templates/program_audiozavod_1280x720.png`)
- Скриншоты для вставки: `../../screenshots/editor.png`, `../../screenshots/ai.png`, `../../screenshots/transcript.png`, `../../screenshots/export.png`, `../../screenshots/inspector.png`, `../../screenshots/help.png`, `../../screenshots/updates.png`

## UTM-ссылки

- Статья: https://bolik.online/audiozavod.php?utm_source=vk&utm_medium=article&utm_campaign=audiozavod
- Пост: https://bolik.online/audiozavod.php?utm_source=vk&utm_medium=social&utm_campaign=audiozavod
- Прямое скачивание (если нужно): https://bolik.online/Utilits/Audio_zavod/AudioZavod-0.019-win64.zip

## Публикация через CLI

Из папки `..\..\..\..\vk.bolik.online` (нужен `.env` с `VK_TOKEN`/`VK_USER_TOKEN`):

```powershell
node vk.mjs check
node vk.mjs post "<текст поста>" --attach "<путь к картинке>"
node vk.mjs wall --count 20
```

Статья-лонгрид (VK-article) публикуется через веб-интерфейс сообщества: «Управление → Статьи → Создать», заголовок и текст из `longread.md`, обложка — `editor.png` или `program_audiozavod_1280x720.png`.

## Хештеги

`#AudioZavod #аудиоредактор #монтажзвука #подкаст #Windows #бесплатныепрограммы #bolikonline`

## Тон

Авторский, от первого лица, без рекламной воды: локальность (файлы никуда не загружаются), бесплатность, конкретные бытовые задачи (подкаст, запись с микрофона, чистка от пауз и шума, LUFS-нормализация), честные ограничения.
