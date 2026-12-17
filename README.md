# Video Tools

Программа для Windows для конвертации и объединения видео. Работает локально: файлы никуда не загружаются. Внутри используется ffmpeg, поэтому поддерживаются как популярные форматы, так и «неудобные» вроде `.mov`, `.mod`, `.moi`, `.mts`.

**Скачать:** [последний релиз](https://github.com/bolichik-hue/VideoTools/releases/latest) · [страница на сайте](https://bolik.online/videotools.php)

## Скриншоты

![Конвертация](screenshots/convert.png)

![Объединение](screenshots/merge.png)

![Выбор формата](screenshots/formats.png)

## Возможности

- **Конвертация видео:** MP4 (H.264, H.265, AV1), MKV, MOV (включая ProRes), WebM (VP9), AVI (Xvid), MPEG-2, MPEG-TS, FLV, GIF, анимированный WebP.
- **Аудио:** MP3, OGG Vorbis, Opus, WAV, ALAC; извлечение аудио из видео и папок.
- **Готовые профили:** Discord, VK, YouTube (1080p, 4K, 9:16), «Для мессенджеров» (720p).
- **Гибкое кодирование:** целевой размер файла для H.265/VP9/AV1, аппаратное кодирование H.265/AV1, HDR 10-bit для HEVC.
- **Субтитры:** вшить в видео или сохранить отдельной дорожкой.
- **Объединение:** склейка нескольких видео в один MP4.
- **Пробный фрагмент:** 10 секунд перед полной конвертацией.
- **Обновления:** прямо из программы, с докачкой и проверкой SHA-256.
- **Языки интерфейса и справки:** русский, English, Deutsch, Español, 中文.
- **Дополнительно:** встроенная диагностика, форма обратной связи, мини-плеер.

## Системные требования

- Windows 10/11 (64-бит).
- Около 1 ГБ свободного места на диске.
- Интернет нужен только для обновлений и обратной связи — конвертация полностью локальная.

## Установка

1. Скачайте `VideoTools-Setup-0.15.0.exe` со страницы [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest).
2. Запустите установщик и выберите язык интерфейса.
3. Готово — ярлык появится в меню «Пуск» (и на рабочем столе, если отметить).

**Текущая версия:** 0.15.0
**Размер установщика:** 290 093 736 байт
**SHA-256:** `24c3565d244c55154ab218d42908382db88a81962b0c910a198035030a2c200d`

Проверить хеш в PowerShell:

```powershell
Get-FileHash .\VideoTools-Setup-0.15.0.exe -Algorithm SHA256
```

## Обратная связь

- Встроенная форма «Сообщить о проблеме» в меню «Помощь» программы.
- [GitHub Issues](https://github.com/bolichik-hue/VideoTools/issues) — сообщения об ошибках и предложения.
- [bolik.online/videotools.php](https://bolik.online/videotools.php) — страница программы на сайте.

## Лицензия

Проприетарное программное обеспечение. Исходный код не публикуется. Условия использования — в файле [LICENSE](LICENSE).

© 2026 Болеслав Байков (Bolik.inc)

---

## English

**Video Tools** is a Windows desktop app for video conversion and merging. Everything runs locally — files never leave your computer.

Download the latest installer from [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest). Requires Windows 10/11 (64-bit), about 1 GB of free disk space. Interface and help are available in Russian, English, German, Spanish and Chinese.

The source code is not published; see [LICENSE](LICENSE) for terms.
