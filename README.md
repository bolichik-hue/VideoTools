# Video Tools

**Русский** · **English** · **Deutsch** · **Español** · **中文**

[Русский](#ru) · [English](#en) · [Deutsch](#de) · [Español](#es) · [中文](#zh)

## Скриншоты · Screenshots · Screenshots · Capturas · 截图

![Конвертация](screenshots/convert.png)
*Конвертация · Conversion · Konvertierung · Conversión · 转换*

![Объединение](screenshots/merge.png)
*Объединение · Merging · Zusammenfügen · Unión · 合并*

![Форматы и пресеты](screenshots/formats.png)
*Форматы и пресеты · Formats and presets · Formate und Presets · Formatos y preajustes · 格式与预设*

![Руководство пользователя](screenshots/help_guide.png)
*Руководство пользователя · User guide · Benutzerhandbuch · Guía de usuario · 用户指南*

![Справочник FFmpeg](screenshots/help_ffmpeg.png)
*Справочник FFmpeg · FFmpeg reference · FFmpeg-Referenz · Referencia FFmpeg · FFmpeg 参考*

![Пять языков](screenshots/languages.png)
*Пять языков интерфейса · Five interface languages · Fünf Oberflächensprachen · Cinco idiomas de interfaz · 五种界面语言*

![Мини-плеер](screenshots/miniplayer.png)
*Встроенный мини-плеер · Built-in mini-player · Integrierter Mini-Player · Mini-reproductor integrado · 内置迷你播放器*

---

<a id="ru"></a>
## Русский

**Video Tools** — настольная программа для Windows для конвертации и объединения видео. Вся обработка идёт локально: файлы никуда не загружаются. Внутри используется ffmpeg, поэтому поддерживаются и популярные форматы, и «неудобные» вроде `.mov`, `.mod`, `.moi`, `.mts`.

**Скачать:** [последний релиз](https://github.com/bolichik-hue/VideoTools/releases/latest) · [страница на сайте](https://soft.bolik.online/index.php?slug=videotools)

### Возможности

- **Конвертация:** копирование потоков без перекодирования или полное перекодирование с выбором кодека.
- **10 форматов и кодеки:** MP4 (H.264, H.265, AV1), MKV, MOV (включая ProRes), WebM (VP9), AVI (Xvid), MPEG-2, MPEG-TS, FLV, GIF, анимированный WebP; аудио MP3, OGG Vorbis, Opus, WAV, ALAC.
- **Целевой размер файла:** подбирает битрейт под нужный объём (для H.265, VP9, AV1).
- **Пресеты и профили:** Discord, Telegram, VK, YouTube 1080p/4K, вертикальное 9:16, «Для мессенджеров» (720p), собственные наборы и история.
- **Субтитры:** вшить в изображение или добавить дорожкой `mov_text` с указанием языка.
- **Склейка:** объединение нескольких файлов в один MP4 с контролем порядка.
- **HDR и MTS:** работа с HDR-контентом (10-bit HEVC) и дорожками MTS с камер.
- **Аппаратное ускорение:** аппаратное кодирование H.265/AV1 и деинтерлейс.
- **Пробный фрагмент:** 10 секунд из середины файла и оценка итогового размера.
- **Паспорт файла:** отчёт ffprobe — контейнер, потоки, битрейты, кадры.
- **Извлечение аудио:** из видео и целых папок.
- **Аудио в конвертере:** MP3, M4A, FLAC, OGG, Opus и WAV как обычный выход.
- **HDR → SDR:** тонмаппинг для SDR-выходов.
- **Пакетная работа:** слежение за папкой с профилем для каждой папки и удалением исходника, параллельная конвертация, отчёт CSV/JSON.
- **Пресеты JSON:** экспорт и импорт своих пресетов.
- **Командная строка:** VideoTools-cli.exe — `convert`, `audio`, `subs`, `merge`, `presets`, `watch`, `probe`, `--jobs`, `--json`.
- **Обновления:** прямо из программы, с докачкой и проверкой SHA-256.
- **Интерфейс и справка на 5 языках:** русский, English, Deutsch, Español, 中文.
- **Дополнительно:** диагностика, встроенная форма обратной связи, мини-плеер.
- **Новое в 0.17.1–0.17.6:** извлечение встроенных субтитров в `.srt`/`.ass` (PGS/DVD — `.sup`/`.sub`); умная очередь с профилем для каждого файла, паузой и продолжением после перезапуска; GPU-декодирование `d3d11va`/`cuda`/`qsv` и бенчмарк; контекстное меню Проводника, прогресс в панели задач, watch-трей с уведомлениями и автозапуском; панель быстрого запуска, колонки «Статус»/«Профиль», сворачиваемый журнал, окно горячих клавиш, высокий DPI и запоминание окна; статус-бар с прогрессом и кнопкой «Отменить», текстовый «Статус», запоминание сортировки, баннер с экономией и кнопкой «Показать отчёт», обновлённый тёмный CustomTkinter-интерфейс и свежие скриншоты справки и сайта на 5 языках.

### Системные требования

- Windows 10/11 (64-бит).
- Около 1 ГБ свободного места на диске.
- Интернет нужен только для обновлений и обратной связи — конвертация полностью локальная.

### Установка

1. Скачайте `VideoTools-Setup-0.17.6.exe` со страницы [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest).
2. Запустите установщик и выберите язык интерфейса.
3. Готово — ярлык появится в меню «Пуск» (и на рабочем столе, если отметить).

Установка через Scoop (без прав администратора):

```powershell
scoop bucket add bolik https://github.com/bolichik-hue/scoop-bucket
scoop install bolik/videotools
```

Установка через Chocolatey (нужны права администратора):

```powershell
choco install videotools -y
```

Установщик не подписан цифровой подписью, поэтому Windows SmartScreen может предупредить: нажмите **«Подробнее» → «Всё равно запустить»**.

**Текущая версия:** 0.17.6
**Размер установщика:** 301 389 569 байт
**SHA-256:** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

Проверить хеш в PowerShell:

```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

### Обратная связь

- Встроенная форма «Сообщить о проблеме» в меню «Помощь» программы.
- [GitHub Issues](https://github.com/bolichik-hue/VideoTools/issues) — сообщения об ошибках и предложения.
- [soft.bolik.online/index.php?slug=videotools](https://soft.bolik.online/index.php?slug=videotools) — страница программы на сайте.

### Лицензия

Проприетарное программное обеспечение. Исходный код не публикуется. Условия использования — в файле [LICENSE](LICENSE).

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="en"></a>
## English

**Video Tools** is a Windows desktop app for converting and merging video. All processing happens locally — your files are never uploaded anywhere. It is built on ffmpeg, so it handles both popular formats and awkward ones such as `.mov`, `.mod`, `.moi` and `.mts`.

**Download:** [latest release](https://github.com/bolichik-hue/VideoTools/releases/latest) · [website page](https://soft.bolik.online/index.php?slug=videotools)

### Features

- **Conversion:** stream copy without re-encoding, or a full re-encode with the codec of your choice.
- **10 formats and codecs:** MP4 (H.264, H.265, AV1), MKV, MOV (including ProRes), WebM (VP9), AVI (Xvid), MPEG-2, MPEG-TS, FLV, GIF, animated WebP; audio MP3, OGG Vorbis, Opus, WAV, ALAC.
- **Target file size:** picks the bitrate to hit the size you need (for H.265, VP9 and AV1).
- **Presets and profiles:** Discord, Telegram, VK, YouTube 1080p/4K, vertical 9:16, "For messengers" (720p), custom presets and history.
- **Subtitles:** burn them into the picture or add a `mov_text` track with a language tag.
- **Merging:** join several files into one MP4, with control over the order.
- **HDR and MTS:** works with HDR content (10-bit HEVC) and MTS tracks from cameras.
- **Hardware acceleration:** hardware encoding for H.265/AV1, plus deinterlacing.
- **Test clip:** 10 seconds from the middle and an estimate of the final size.
- **File report:** ffprobe report — container, streams, bitrates, frames.
- **Audio extraction:** from videos and whole folders.
- **Audio in the converter:** MP3, M4A, FLAC, OGG, Opus and WAV as a regular output.
- **HDR → SDR:** tone mapping for SDR outputs.
- **Batch work:** folder watching with per-folder profiles and source deletion on success, parallel conversion, CSV/JSON report.
- **JSON presets:** export and import your own presets.
- **Command line:** VideoTools-cli.exe — `convert`, `audio`, `subs`, `merge`, `presets`, `watch`, `probe`, `--jobs`, `--json`.
- **Updates:** built into the app, with resumable downloads and SHA-256 verification.
- **Interface and help in 5 languages:** Russian, English, German, Spanish, Chinese.
- **Extras:** diagnostics, in-app feedback form, mini-player.
- **New in 0.17.1–0.17.6:** extract embedded subtitles to `.srt`/`.ass` (PGS/DVD — `.sup`/`.sub`); smart queue with per-file profile, pause and resume after restart; GPU decoding `d3d11va`/`cuda`/`qsv` and benchmark; Explorer context menu, taskbar progress, watch tray with notifications and autostart; quick start bar, Status/Profile columns, collapsible log, hotkeys window, high DPI and window position memory; status bar with progress and Cancel, text Status column, remembered sorting, completion banner with savings and Show report, refreshed dark CustomTkinter UI and updated help/site screenshots in 5 languages.

### System requirements

- Windows 10/11 (64-bit).
- About 1 GB of free disk space.
- Internet is needed only for updates and feedback — conversion works fully offline.

### Installation

1. Download `VideoTools-Setup-0.17.6.exe` from [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest).
2. Run the installer and choose the interface language.
3. Done — a shortcut appears in the Start menu (and on the desktop if selected).

Install with Scoop (no administrator rights needed):

```powershell
scoop bucket add bolik https://github.com/bolichik-hue/scoop-bucket
scoop install bolik/videotools
```

Install with Chocolatey (administrator rights required):

```powershell
choco install videotools -y
```

The installer is not digitally signed, so Windows SmartScreen may warn you: click **More info → Run anyway**.

**Current version:** 0.17.6
**Installer size:** 301,389,569 bytes
**SHA-256:** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

Verify the hash in PowerShell:

```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

### Feedback

- Built-in "Report a problem" form in the Help menu.
- [GitHub Issues](https://github.com/bolichik-hue/VideoTools/issues) — bug reports and suggestions.
- [soft.bolik.online/index.php?slug=videotools](https://soft.bolik.online/index.php?slug=videotools) — the app page on the website.

### License

Proprietary software. The source code is not published. See [LICENSE](LICENSE) for terms.

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="de"></a>
## Deutsch

**Video Tools** ist eine Windows-Desktop-App zum Konvertieren und Zusammenfügen von Videos. Die gesamte Verarbeitung erfolgt lokal — Dateien werden nirgendwohin hochgeladen. Im Kern steckt ffmpeg, daher werden sowohl gängige Formate als auch schwierige wie `.mov`, `.mod`, `.moi` und `.mts` unterstützt.

**Herunterladen:** [neuestes Release](https://github.com/bolichik-hue/VideoTools/releases/latest) · [Seite auf der Website](https://soft.bolik.online/index.php?slug=videotools)

### Funktionen

- **Konvertierung:** Streams ohne Neukodierung kopieren oder vollständig neu kodieren — mit frei wählbarem Codec.
- **10 Formate und Codecs:** MP4 (H.264, H.265, AV1), MKV, MOV (auch ProRes), WebM (VP9), AVI (Xvid), MPEG-2, MPEG-TS, FLV, GIF, animiertes WebP; Audio MP3, OGG Vorbis, Opus, WAV, ALAC.
- **Zielgröße:** wählt die Bitrate passend zur gewünschten Dateigröße (für H.265, VP9 und AV1).
- **Presets und Profile:** Discord, Telegram, VK, YouTube 1080p/4K, vertikal 9:16, „Für Messenger“ (720p), eigene Sätze und Verlauf.
- **Untertitel:** in das Bild einbrennen oder als `mov_text`-Spur mit Sprachkennung hinzufügen.
- **Zusammenfügen:** mehrere Dateien zu einem MP4 verbinden — mit Kontrolle über die Reihenfolge.
- **HDR und MTS:** Arbeit mit HDR-Inhalten (10-Bit-HEVC) und MTS-Spuren von Kameras.
- **Hardwarebeschleunigung:** Hardware-Kodierung für H.265/AV1 sowie Deinterlacing.
- **Testclip:** 10 Sekunden aus der Mitte und eine Schätzung der Endgröße.
- **Dateibericht:** ffprobe-Bericht — Container, Streams, Bitraten, Frames.
- **Audioextraktion:** aus Videos und ganzen Ordnern.
- **Audio im Konverter:** MP3, M4A, FLAC, OGG, Opus und WAV als normale Ausgabe.
- **HDR → SDR:** Tonemapping für SDR-Ausgaben.
- **Stapelverarbeitung:** Ordnerüberwachung mit eigenem Profil je Ordner und Löschen der Quelle nach Erfolg, parallele Konvertierung, CSV/JSON-Bericht.
- **JSON-Presets:** Export und Import eigener Presets.
- **Befehlszeile:** VideoTools-cli.exe — `convert`, `audio`, `subs`, `merge`, `presets`, `watch`, `probe`, `--jobs`, `--json`.
- **Updates:** direkt in der App, mit Fortsetzung und SHA-256-Prüfung.
- **Oberfläche und Hilfe in 5 Sprachen:** Russisch, Englisch, Deutsch, Spanisch, Chinesisch.
- **Extras:** Diagnose, Feedback-Formular in der App, Mini-Player.
- **Neu in 0.17.1–0.17.6:** eingebettete Untertitel als `.srt`/`.ass` extrahieren (PGS/DVD — `.sup`/`.sub`); intelligente Warteschlange mit Dateiprofil, Pause und Fortsetzen nach Neustart; GPU-Dekodierung `d3d11va`/`cuda`/`qsv` und Benchmark; Explorer-Kontextmenü, Fortschritt in der Taskleiste, Watch-Tray mit Benachrichtigungen und Autostart; Schnellstartleiste, Spalten Status/Profil, einklappbares Protokoll, Fenster für Tastenkürzel, hohe DPI und Speichern der Fensterposition; Statusleiste mit Fortschritt und Abbrechen, Textspalte Status, gemerkte Sortierung, Abschlussbanner mit Ersparnis und Bericht anzeigen, erneuerte dunkle CustomTkinter-Oberfläche und aktualisierte Hilfe-/Website-Screenshots in 5 Sprachen.

### Systemanforderungen

- Windows 10/11 (64 Bit).
- Etwa 1 GB freier Speicherplatz.
- Internet wird nur für Updates und Feedback benötigt — die Konvertierung funktioniert vollständig offline.

### Installation

1. Laden Sie `VideoTools-Setup-0.17.6.exe` von [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest) herunter.
2. Starten Sie den Installer und wählen Sie die Oberflächensprache.
3. Fertig — die Verknüpfung erscheint im Startmenü (und auf dem Desktop, falls ausgewählt).

Installation mit Scoop (ohne Administratorrechte):

```powershell
scoop bucket add bolik https://github.com/bolichik-hue/scoop-bucket
scoop install bolik/videotools
```

Installation mit Chocolatey (Administratorrechte erforderlich):

```powershell
choco install videotools -y
```

Der Installer ist nicht digital signiert; Windows SmartScreen kann warnen: klicken Sie auf **„Weitere Informationen“ → „Trotzdem ausführen“**.

**Aktuelle Version:** 0.17.6
**Größe des Installers:** 301 389 569 Bytes
**SHA-256:** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

Hash in PowerShell prüfen:

```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

### Feedback

- Eingebautes Formular „Problem melden“ im Menü „Hilfe“.
- [GitHub Issues](https://github.com/bolichik-hue/VideoTools/issues) — Fehlerberichte und Vorschläge.
- [soft.bolik.online/index.php?slug=videotools](https://soft.bolik.online/index.php?slug=videotools) — die Programmseite auf der Website.

### Lizenz

Proprietäre Software. Der Quellcode wird nicht veröffentlicht. Bedingungen siehe [LICENSE](LICENSE).

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="es"></a>
## Español

**Video Tools** es una aplicación de escritorio para Windows para convertir y unir vídeo. Todo el procesamiento es local: los archivos nunca se suben a ningún sitio. Por dentro usa ffmpeg, así que admite tanto formatos populares como otros incómodos como `.mov`, `.mod`, `.moi` y `.mts`.

**Descargar:** [última versión](https://github.com/bolichik-hue/VideoTools/releases/latest) · [página en el sitio](https://soft.bolik.online/index.php?slug=videotools)

### Funciones

- **Conversión:** copia de pistas sin recodificar o recodificación completa con el códec que elijas.
- **10 formatos y códecs:** MP4 (H.264, H.265, AV1), MKV, MOV (incluido ProRes), WebM (VP9), AVI (Xvid), MPEG-2, MPEG-TS, FLV, GIF, WebP animado; audio MP3, OGG Vorbis, Opus, WAV, ALAC.
- **Tamaño objetivo:** calcula el bitrate para el tamaño de archivo que necesitas (para H.265, VP9 y AV1).
- **Preajustes y perfiles:** Discord, Telegram, VK, YouTube 1080p/4K, vertical 9:16, «Para mensajería» (720p), preajustes propios e historial.
- **Subtítulos:** incrustarlos en la imagen o añadirlos como pista `mov_text` con idioma.
- **Unión:** combina varios archivos en un solo MP4 controlando el orden.
- **HDR y MTS:** trabajo con contenido HDR (HEVC de 10 bits) y pistas MTS de cámaras.
- **Aceleración por hardware:** codificación por hardware para H.265/AV1 y desentrelazado.
- **Fragmento de prueba:** 10 segundos del centro y una estimación del tamaño final.
- **Informe del archivo:** informe ffprobe — contenedor, pistas, bitrates, fotogramas.
- **Extracción de audio:** de vídeos y carpetas completas.
- **Audio en el convertidor:** MP3, M4A, FLAC, OGG, Opus y WAV como salida habitual.
- **HDR → SDR:** tone mapping para salidas SDR.
- **Procesamiento por lotes:** vigilancia de carpetas con perfil por carpeta y eliminación del original tras el éxito, conversión paralela, informe CSV/JSON.
- **Ajustes en JSON:** exportar e importar tus propios preajustes.
- **Línea de comandos:** VideoTools-cli.exe — `convert`, `audio`, `subs`, `merge`, `presets`, `watch`, `probe`, `--jobs`, `--json`.
- **Actualizaciones:** desde la propia aplicación, con reanudación y verificación SHA-256.
- **Interfaz y ayuda en 5 idiomas:** ruso, inglés, alemán, español y chino.
- **Extras:** diagnóstico, formulario de comentarios integrado, reproductor mini.
- **Novedades 0.17.1–0.17.6:** extracción de subtítulos incrustados a `.srt`/`.ass` (PGS/DVD — `.sup`/`.sub`); cola inteligente con perfil por archivo, pausa y reanudación tras reiniciar; decodificación GPU `d3d11va`/`cuda`/`qsv` y benchmark; menú contextual del Explorador, progreso en la barra de tareas, bandeja de vigilancia con notificaciones e inicio automático; barra de inicio rápido, columnas Estado/Perfil, registro plegable, ventana de atajos, DPI alto y memoria de la posición de la ventana; barra de estado con progreso y Cancelar, columna Estado con texto, orden recordado, aviso de finalización con ahorro y Mostrar informe, interfaz oscura CustomTkinter renovada y capturas de ayuda/sitio actualizadas en 5 idiomas.

### Requisitos

- Windows 10/11 (64 bits).
- Unos 1 GB de espacio libre en disco.
- Internet solo es necesario para actualizaciones y comentarios: la conversión funciona totalmente sin conexión.

### Instalación

1. Descarga `VideoTools-Setup-0.17.6.exe` desde [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest).
2. Ejecuta el instalador y elige el idioma de la interfaz.
3. Listo — el acceso directo aparece en el menú Inicio (y en el escritorio si lo marcas).

Instalación con Scoop (sin permisos de administrador):

```powershell
scoop bucket add bolik https://github.com/bolichik-hue/scoop-bucket
scoop install bolik/videotools
```

Instalación con Chocolatey (requiere permisos de administrador):

```powershell
choco install videotools -y
```

El instalador no está firmado digitalmente, así que Windows SmartScreen puede avisar: pulsa **«Más información» → «Ejecutar de todos modos»**.

**Versión actual:** 0.17.6
**Tamaño del instalador:** 301 389 569 bytes
**SHA-256:** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

Comprobar el hash en PowerShell:

```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

### Comentarios

- Formulario «Informar de un problema» en el menú «Ayuda».
- [GitHub Issues](https://github.com/bolichik-hue/VideoTools/issues) — errores y sugerencias.
- [soft.bolik.online/index.php?slug=videotools](https://soft.bolik.online/index.php?slug=videotools) — página del programa en el sitio.

### Licencia

Software propietario. El código fuente no se publica. Consulta [LICENSE](LICENSE) para las condiciones.

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="zh"></a>
## 中文

**Video Tools** 是一款 Windows 桌面应用，用于视频转换与合并。所有处理都在本地完成，文件不会上传到任何地方。程序内置 ffmpeg，既支持常见格式，也支持 `.mov`、`.mod`、`.moi`、`.mts` 等较特殊的格式。

**下载：** [最新版本](https://github.com/bolichik-hue/VideoTools/releases/latest) · [网站页面](https://soft.bolik.online/index.php?slug=videotools)

### 功能

- **转换：** 可直接复制流而不重新编码，也可选择编码器完全重新编码。
- **10 种格式与编码：** MP4（H.264、H.265、AV1）、MKV、MOV（含 ProRes）、WebM（VP9）、AVI（Xvid）、MPEG-2、MPEG-TS、FLV、GIF、动态 WebP；音频 MP3、OGG Vorbis、Opus、WAV、ALAC。
- **目标大小：** 根据所需文件大小自动选择码率（支持 H.265、VP9、AV1）。
- **预设与配置：** Discord、Telegram、VK、YouTube 1080p/4K、竖屏 9:16、「即时通讯软件」720p，以及自定义预设和历史记录。
- **字幕：** 可烧录到画面中，或添加带语言标记的 `mov_text` 字幕轨。
- **合并：** 将多个文件合并为一个 MP4，可调整顺序。
- **HDR 与 MTS：** 支持 HDR 内容（10-bit HEVC）以及相机拍摄的 MTS 轨道。
- **硬件加速：** 支持 H.265/AV1 硬件编码以及去隔行。
- **试转片段：** 从中间截取 10 秒，并估算最终大小。
- **文件报告：** ffprobe 报告——容器、轨道、码率、帧。
- **音频提取：** 可从视频或整个文件夹中提取音频。
- **音频转换：** MP3、M4A、FLAC、OGG、Opus 和 WAV 可作为普通输出格式。
- **HDR → SDR：** 为 SDR 输出提供色调映射。
- **批处理：** 监视文件夹（每个文件夹独立配置，成功后删除源文件）、并行转换、CSV/JSON 报告。
- **JSON 预设：** 导出和导入自定义预设。
- **命令行：** VideoTools-cli.exe — `convert`、`audio`、`subs`、`merge`、`presets`、`watch`、`probe`、`--jobs`、`--json`。
- **更新：** 程序内置更新，支持断点续传和 SHA-256 校验。
- **界面与帮助支持 5 种语言：** 俄语、英语、德语、西班牙语、中文。
- **其他：** 诊断工具、内置反馈表单、迷你播放器。
- **0.17.1–0.17.6 新增：** 提取内嵌字幕为 `.srt`/`.ass`（PGS/DVD 为 `.sup`/`.sub`）；智能队列（每个文件独立配置、暂停、重启后继续）；GPU 解码 `d3d11va`/`cuda`/`qsv` 及基准测试；资源管理器右键菜单、任务栏进度、监视文件夹托盘通知与开机启动；快速启动栏、状态/配置列、可折叠日志、快捷键窗口、高 DPI 与窗口位置记忆；带进度和“取消”按钮的状态栏、文本状态列、记忆排序、带节省量和“显示报告”的完成横幅、更新后的深色 CustomTkinter 界面及 5 种语言的帮助/网站截图。

### 系统要求

- Windows 10/11（64 位）。
- 约 1 GB 可用磁盘空间。
- 仅在更新和反馈时需要联网——转换完全离线运行。

### 安装

1. 从 [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest) 下载 `VideoTools-Setup-0.17.6.exe`。
2. 运行安装程序并选择界面语言。
3. 完成——开始菜单会创建快捷方式（勾选后也会在桌面创建）。

使用 Scoop 安装（无需管理员权限）：

```powershell
scoop bucket add bolik https://github.com/bolichik-hue/scoop-bucket
scoop install bolik/videotools
```

使用 Chocolatey 安装（需要管理员权限）：

```powershell
choco install videotools -y
```

安装程序没有数字签名，Windows SmartScreen 可能会提示：点击 **「更多信息」→「仍要运行」**。

**当前版本：** 0.17.6
**安装包大小：** 301 389 569 字节
**SHA-256：** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

在 PowerShell 中校验：

```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

### 反馈

- 程序内「报告问题」表单（「帮助」菜单）。
- [GitHub Issues](https://github.com/bolichik-hue/VideoTools/issues) —— 错误报告与建议。
- [soft.bolik.online/index.php?slug=videotools](https://soft.bolik.online/index.php?slug=videotools) —— 网站上的程序页面。

### 许可

专有软件，源代码不公开。使用条款见 [LICENSE](LICENSE)。

© 2026 Болеслав Байков (Bolik.inc)
