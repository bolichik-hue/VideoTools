# Video Tools

**English** · **Русский** · **Deutsch** · **Español** · **中文**

[English](#en) · [Русский](#ru) · [Deutsch](#de) · [Español](#es) · [中文](#zh)

## Screenshots · Скриншоты · Screenshots · Capturas · 截图

![Conversion](screenshots/convert.png)
*Conversion · Конвертация · Konvertierung · Conversión · 转换*

![Merging](screenshots/merge.png)
*Merging · Объединение · Zusammenfügen · Unión · 合并*

![Formats and presets](screenshots/formats.png)
*Formats and presets · Форматы и пресеты · Formate und Presets · Formatos y preajustes · 格式与预设*

![User guide](screenshots/help_guide.png)
*User guide · Руководство пользователя · Benutzerhandbuch · Guía de usuario · 用户指南*

![FFmpeg reference](screenshots/help_ffmpeg.png)
*FFmpeg reference · Справочник FFmpeg · FFmpeg-Referenz · Referencia FFmpeg · FFmpeg 参考*

![Five interface languages](screenshots/languages.png)
*Five interface languages · Пять языков интерфейса · Fünf Oberflächensprachen · Cinco idiomas de interfaz · 五种界面语言*

![Built-in mini-player](screenshots/miniplayer.png)
*Built-in mini-player · Встроенный мини-плеер · Integrierter Mini-Player · Mini-reproductor integrado · 内置迷你播放器*

---

<a id="en"></a>
## English

**Video Tools** is a free Windows app for converting, compressing and merging video — fast, local and without ads or watermarks. Everything runs on your PC, so your files are never uploaded. The ffmpeg engine is bundled: no codecs or extra tools to install.

### Why Video Tools
- **Local and private:** all processing happens on your computer — no cloud, no uploads.
- **Simple by design:** add files, choose a format or preset, press Convert. Or use the Quick start bar and Quick conversion.
- **Handles awkward files:** .mov, .mod, .moi, .mts from cameras, phones and recorders.
- **No ads, watermarks or subscriptions.**

### Features
- **Conversion:** stream copy without re-encoding or full re-encode with the codec of your choice; 10 formats: MP4 (H.264, H.265, AV1), MKV, MOV (ProRes), WebM (VP9), AVI (Xvid), MPEG-2, MPEG-TS, FLV, GIF and animated WebP.
- **Audio:** MP3, M4A/ALAC, FLAC, OGG, Opus and WAV as regular converter output; extract audio from a video or a whole folder.
- **Subtitles:** burn into the picture, add a mov_text track with a language tag, or extract embedded subtitles to .srt/.ass (PGS/DVD to .sup/.sub).
- **Merging:** join several videos into one MP4 in the order you choose. Stream copy when codecs match, smart merge for different formats; drag rows to reorder; totals for duration and size.
- **Target size and presets:** hit a size limit for H.265, VP9 and AV1; ready presets for Discord, Telegram, VK, YouTube 1080p/4K, vertical 9:16 and For messengers (720p); custom presets, history and JSON export/import.
- **Speed and quality:** hardware encoding NVENC/QSV/AMF, GPU decoding d3d11va/cuda/qsv, deinterlacing, HDR 10-bit and HDR → SDR tone mapping, 10-second test clip with size estimate.
- **Smart queue and batch work:** per-file compression profiles, pause and resume after restart, parallel jobs, folder watching with per-folder profiles and source deletion, tray notifications and Windows autostart, CSV/JSON reports.
- **Windows integration:** Explorer context menu Convert to MP4 (Video Tools), taskbar progress, hotkeys window, high DPI and window position memory.
- **Modern dark interface:** collapsible log, Status and Profile columns, status bar with progress and Cancel, completion banner with savings and Show report, speed and ETA.
- **Diagnostics and report:** ffprobe file report (container, streams, bitrates, frames) and built-in diagnostics for damaged files.
- **Mini-player:** double-click a row to preview; before/after comparison, speed 0.5–2x, volume and Ctrl+S frame screenshot. Uses VLC if installed, otherwise the system player.
- **Command line:** VideoTools-cli.exe — convert, audio, subs, merge, presets, watch, probe; --jobs, --json, --hwaccel and subtitle options.
- **Online converter:** runs in the browser on the website, files are not uploaded; MP4, MKV, WebM (VP8), MP3, WAV and GIF; about 500 MB and 10 minutes.
- **Five languages and help:** interface and help in Russian, English, German, Spanish and Chinese; user guide and FFmpeg reference with search, history and illustrations.

### What's new in 0.17.6
- Updated help and website screenshots in 5 languages (current dark CustomTkinter interface).
- Help: updated section screenshot map — the old editor screenshot was removed and new sections got illustrations.
- Website: updated the Conversion, Formats and presets, Merging images and the gallery caption.

### Install
1. Download VideoTools-Setup-0.17.6.exe from [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest).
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

Requirements: Windows 10/11 (64-bit), about 1 GB free disk space. Internet is needed only for updates and feedback — conversion works fully offline.

The installer is not digitally signed, so Windows SmartScreen may warn you: click **More info → Run anyway**.

**Current version:** 0.17.6
**Installer size:** 301,389,569 bytes (~301.4 MB)
**SHA-256:** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

Verify the hash in PowerShell:
```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

### Feedback and license
- [GitHub Issues](https://github.com/bolichik-hue/VideoTools/issues) — bug reports and suggestions.
- [soft.bolik.online/index.php?slug=videotools](https://soft.bolik.online/index.php?slug=videotools) — the app page on the website.
- Built-in "Report a problem" form in the Help menu.

Proprietary software. The source code is not published. See [LICENSE](LICENSE) for terms.

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="ru"></a>
## Русский

**Video Tools** — бесплатная программа для Windows для конвертации, сжатия и объединения видео. Быстро, локально, без рекламы и водяных знаков. Вся обработка идёт на вашем компьютере: файлы никуда не загружаются. Движок ffmpeg уже в комплекте — ничего дополнительно устанавливать не нужно.

### Почему Video Tools
- **Локально и приватно:** вся обработка на вашем компьютере — без облака и загрузок.
- **Просто:** добавили файлы, выбрали формат или пресет, нажали «Конвертировать». Или воспользовались панелью быстрого запуска и «⚡ Быстрой конвертацией».
- **Понимает «неудобные» файлы:** .mov, .mod, .moi, .mts с камер, телефонов и регистраторов.
- **Без рекламы, водяных знаков и подписок.**

### Возможности
- **Конвертация:** копирование потоков без перекодирования или полное перекодирование с выбором кодека; 10 форматов: MP4 (H.264, H.265, AV1), MKV, MOV (ProRes), WebM (VP9), AVI (Xvid), MPEG-2, MPEG-TS, FLV, GIF и анимированный WebP.
- **Аудио:** MP3, M4A/ALAC, FLAC, OGG, Opus и WAV как обычный результат конвертера; извлечение звука из видео или целой папки.
- **Субтитры:** вшить в картинку, добавить дорожкой mov_text с указанием языка или извлечь встроенные в .srt/.ass (PGS/DVD — в .sup/.sub).
- **Склейка:** несколько роликов в один MP4 в нужном порядке. При совпадении кодеков — без перекодирования; для разных форматов есть умная склейка; перетаскивание строк для порядка, итоги длительности и размера.
- **Целевой размер и пресеты:** подбор битрейта для H.265, VP9 и AV1; готовые профили Discord, Telegram, VK, YouTube 1080p/4K, вертикальное 9:16 и «Для мессенджеров» (720p); свои наборы, история и экспорт/импорт пресетов в JSON.
- **Скорость и качество:** аппаратное кодирование NVENC/QSV/AMF, GPU-декодирование d3d11va/cuda/qsv, деинтерлейс, HDR 10-bit и тонмаппинг HDR → SDR, пробный фрагмент на 10 секунд с оценкой размера.
- **Умная очередь и пакетная работа:** профиль сжатия для каждого файла, пауза и продолжение после перезапуска, параллельные задачи, слежение за папкой с профилем для каждой папки и удалением исходника, трей, уведомления и автозапуск с Windows, отчёты CSV/JSON.
- **Интеграция с Windows:** контекстное меню Проводника «Конвертировать в MP4 (Video Tools)», прогресс в панели задач, окно горячих клавиш, высокий DPI и запоминание окна.
- **Современный тёмный интерфейс:** сворачиваемый журнал, колонки «Статус» и «Профиль», статус-бар с прогрессом и кнопкой «Отменить», баннер завершения с экономией и кнопкой «Показать отчёт», скорость и ETA.
- **Диагностика и отчёт:** паспорт файла ffprobe (контейнер, потоки, битрейты, кадры) и встроенная диагностика повреждённых файлов.
- **Мини-плеер:** двойной клик по строке; сравнение «до/после», скорость 0.5–2x, громкость, скриншот кадра по Ctrl+S. Если установлен VLC — воспроизведение встроенное, иначе откроется системный плеер.
- **Командная строка:** VideoTools-cli.exe — convert, audio, subs, merge, presets, watch, probe; --jobs, --json, --hwaccel и параметры субтитров.
- **Онлайн-конвертер:** работает в браузере на сайте, файлы не загружаются; MP4, MKV, WebM (VP8), MP3, WAV и GIF; около 500 МБ и 10 минут.
- **Пять языков и справка:** интерфейс и справка на русском, английском, немецком, испанском и китайском; руководство пользователя и справочник FFmpeg с поиском, историей и иллюстрациями.

### Что нового в 0.17.6
- Обновлены скриншоты справки и сайта на 5 языках (актуальный тёмный CustomTkinter-интерфейс).
- Справка: обновлена карта скриншотов разделов — убран старый скриншот редактора, добавлены иллюстрации к новым разделам.
- Сайт: обновлены изображения «Конвертация», «Форматы и пресеты», «Объединение» и подпись к галерее.

### Установка
1. Скачайте VideoTools-Setup-0.17.6.exe со страницы [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest).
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

Требования: Windows 10/11 (64-бит), около 1 ГБ свободного места. Интернет нужен только для обновлений и обратной связи — конвертация работает полностью офлайн.

Установщик не подписан цифровой подписью, поэтому Windows SmartScreen может предупредить: нажмите **«Подробнее» → «Всё равно запустить»**.

**Текущая версия:** 0.17.6
**Размер установщика:** 301 389 569 байт (~301,4 МБ)
**SHA-256:** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

Проверить хеш в PowerShell:
```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

### Обратная связь и лицензия
- [GitHub Issues](https://github.com/bolichik-hue/VideoTools/issues) — сообщения об ошибках и предложения.
- [soft.bolik.online/index.php?slug=videotools](https://soft.bolik.online/index.php?slug=videotools) — страница программы на сайте.
- Встроенная форма «Сообщить о проблеме» в меню «Помощь».

Проприетарное программное обеспечение. Исходный код не публикуется. Условия использования — в файле [LICENSE](LICENSE).

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="de"></a>
## Deutsch

**Video Tools** ist eine kostenlose Windows-App zum Konvertieren, Komprimieren und Zusammenfügen von Videos — schnell, lokal und ohne Werbung oder Wasserzeichen. Die gesamte Verarbeitung erfolgt auf Ihrem PC: Dateien werden niemals hochgeladen. Die ffmpeg-Engine ist bereits enthalten — Codecs oder Zusatzprogramme müssen nicht installiert werden.

### Funktionen
- **Konvertierung:** Streams ohne Neukodierung kopieren oder vollständig neu kodieren; 10 Formate: MP4 (H.264, H.265, AV1), MKV, MOV (ProRes), WebM (VP9), AVI (Xvid), MPEG-2, MPEG-TS, FLV, GIF und animiertes WebP.
- **Audio:** MP3, M4A/ALAC, FLAC, OGG, Opus und WAV als reguläre Ausgabe; Audioextraktion aus Videos oder ganzen Ordnern.
- **Untertitel:** ins Bild einbrennen, als mov_text-Spur mit Sprachkennung hinzufügen oder eingebettete Untertitel als .srt/.ass extrahieren (PGS/DVD als .sup/.sub).
- **Zusammenfügen:** mehrere Videos in gewählter Reihenfolge zu einer MP4 verbinden; ohne Neukodierung bei gleichen Codecs, smartes Zusammenfügen für verschiedene Formate.
- **Zielgröße und Presets:** Bitrate passend zur gewünschten Dateigröße für H.265, VP9 und AV1; Presets für Discord, Telegram, VK, YouTube 1080p/4K, vertikal 9:16 und „Für Messenger“ (720p); eigene Presets, Verlauf und JSON-Export/Import.
- **Tempo und Qualität:** Hardware-Kodierung NVENC/QSV/AMF, GPU-Dekodierung d3d11va/cuda/qsv, Deinterlacing, HDR 10-Bit und HDR → SDR, 10-Sekunden-Testclip mit Größenschätzung.
- **Intelligente Warteschlange:** Profil pro Datei, Pause und Fortsetzen nach Neustart, parallele Aufgaben, Ordnerüberwachung mit Profil je Ordner und Löschen der Quelle nach Erfolg, Tray-Benachrichtigungen und Autostart, CSV/JSON-Berichte.
- **Windows-Integration:** Kontextmenü im Explorer „In MP4 konvertieren (Video Tools)“, Fortschritt in der Taskleiste, Fenster für Tastenkürzel, hohe DPI und Speichern der Fensterposition.
- **Moderne dunkle Oberfläche:** einklappbares Protokoll, Spalten Status/Profil, Statusleiste mit Fortschritt und Abbrechen, Abschlussbanner mit Ersparnis und „Bericht anzeigen“, Geschwindigkeit und ETA.
- **Diagnose und Bericht:** ffprobe-Dateibericht und integrierte Diagnose beschädigter Dateien.
- **Mini-Player:** Vorschau per Doppelklick, Vorher/Nachher-Vergleich, Geschwindigkeit 0.5–2x, Screenshot per Ctrl+S.
- **Befehlszeile:** VideoTools-cli.exe — convert, audio, subs, merge, presets, watch, probe; --jobs, --json, --hwaccel.
- **Online-Konverter:** läuft im Browser auf der Website, Dateien werden nicht hochgeladen; MP4, MKV, WebM (VP8), MP3, WAV, GIF; ca. 500 MB und 10 Minuten.
- **Fünf Sprachen und Hilfe:** Oberfläche und Hilfe auf Russisch, Englisch, Deutsch, Spanisch und Chinesisch; Benutzerhandbuch und FFmpeg-Referenz mit Suche und Verlauf.

### Neu in 0.17.6
- Screenshots für Hilfe und Website in 5 Sprachen aktualisiert (aktuelle dunkle CustomTkinter-Oberfläche).
- Hilfe: Screenshot-Zuordnung der Abschnitte aktualisiert.
- Website: Bilder Konvertierung, Formate und Presets, Zusammenfügen sowie Galerie-Beschriftung aktualisiert.

### Installation
1. VideoTools-Setup-0.17.6.exe von [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest) herunterladen.
2. Installer starten und die Sprache wählen.
3. Fertig — die Verknüpfung erscheint im Startmenü (und auf Wunsch auf dem Desktop).

Scoop: `scoop bucket add bolik https://github.com/bolichik-hue/scoop-bucket`, dann `scoop install bolik/videotools`. Chocolatey: `choco install videotools -y`.

Systemanforderungen: Windows 10/11 (64 Bit), etwa 1 GB freier Speicherplatz. Internet wird nur für Updates und Feedback benötigt — die Konvertierung funktioniert offline. Der Installer ist nicht digital signiert; Windows SmartScreen kann warnen: **Weitere Informationen → Trotzdem ausführen**.

**Aktuelle Version:** 0.17.6
**Größe des Installers:** 301 389 569 Bytes (~301,4 MB)
**SHA-256:** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

Proprietäre Software. Der Quellcode wird nicht veröffentlicht. Bedingungen siehe [LICENSE](LICENSE).

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="es"></a>
## Español

**Video Tools** es una aplicación gratuita para Windows para convertir, comprimir y unir vídeo — rápida, local y sin anuncios ni marcas de agua. Todo el procesamiento ocurre en tu PC: los archivos nunca se suben a ningún sitio. El motor ffmpeg ya viene incluido: no hace falta instalar códecs ni herramientas adicionales.

### Funciones
- **Conversión:** copia de pistas sin recodificar o recodificación completa con el códec que elijas; 10 formatos: MP4 (H.264, H.265, AV1), MKV, MOV (ProRes), WebM (VP9), AVI (Xvid), MPEG-2, MPEG-TS, FLV, GIF y WebP animado.
- **Audio:** MP3, M4A/ALAC, FLAC, OGG, Opus y WAV como salida habitual; extracción de audio de vídeos o carpetas completas.
- **Subtítulos:** incrustar en la imagen, añadir como pista mov_text con idioma o extraer los subtítulos incrustados a .srt/.ass (PGS/DVD a .sup/.sub).
- **Unión:** varios vídeos en un solo MP4 en el orden elegido; sin recodificar si coinciden los códecs, unión inteligente para formatos distintos; arrastrar filas para ordenar; totales de duración y tamaño.
- **Tamaño objetivo y preajustes:** bitrate ajustado al tamaño que necesitas para H.265, VP9 y AV1; preajustes para Discord, Telegram, VK, YouTube 1080p/4K, vertical 9:16 y «Para mensajería» (720p); preajustes propios, historial y exportación/importación JSON.
- **Velocidad y calidad:** codificación por hardware NVENC/QSV/AMF, decodificación GPU d3d11va/cuda/qsv, desentrelazado, HDR de 10 bits y HDR → SDR, fragmento de prueba de 10 segundos con estimación de tamaño.
- **Cola inteligente y procesamiento por lotes:** perfil por archivo, pausa y reanudación tras reiniciar, tareas paralelas, vigilancia de carpetas con perfil por carpeta y borrado del original tras el éxito, notificaciones en bandeja e inicio automático, informes CSV/JSON.
- **Integración con Windows:** menú contextual del Explorador «Convertir a MP4 (Video Tools)», progreso en la barra de tareas, ventana de atajos, DPI alto y memoria de la posición de la ventana.
- **Interfaz oscura moderna:** registro plegable, columnas Estado/Perfil, barra de estado con progreso y Cancelar, aviso de finalización con ahorro y Mostrar informe, velocidad y ETA.
- **Diagnóstico e informe:** informe ffprobe del archivo y diagnóstico integrado de archivos dañados.
- **Mini-reproductor:** doble clic en una fila; comparación antes/después, velocidad 0.5–2x, volumen y captura de pantalla con Ctrl+S.
- **Línea de comandos:** VideoTools-cli.exe — convert, audio, subs, merge, presets, watch, probe; --jobs, --json, --hwaccel.
- **Conversor online:** funciona en el navegador en el sitio, los archivos no se suben; MP4, MKV, WebM (VP8), MP3, WAV y GIF; unos 500 MB y 10 minutos.
- **Cinco idiomas y ayuda:** interfaz y ayuda en ruso, inglés, alemán, español y chino; guía de usuario y referencia de FFmpeg con búsqueda, historial e ilustraciones.

### Novedades 0.17.6
- Capturas de la ayuda y del sitio actualizadas en 5 idiomas (interfaz oscura actual de CustomTkinter).
- Ayuda: mapa de capturas por secciones actualizado.
- Sitio: imágenes de Conversión, Formatos y preajustes, Unión y nota de la galería actualizadas.

### Instalación
1. Descarga VideoTools-Setup-0.17.6.exe desde [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest).
2. Ejecuta el instalador y elige el idioma.
3. Listo — el acceso directo aparece en el menú Inicio (y en el escritorio si lo marcas).

Scoop: `scoop bucket add bolik https://github.com/bolichik-hue/scoop-bucket`, después `scoop install bolik/videotools`. Chocolatey: `choco install videotools -y`.

Requisitos: Windows 10/11 (64 bits), unos 1 GB de espacio libre. Internet solo es necesario para actualizaciones y comentarios: la conversión funciona sin conexión. El instalador no está firmado digitalmente; Windows SmartScreen puede avisar: **Más información → Ejecutar de todos modos**.

**Versión actual:** 0.17.6
**Tamaño del instalador:** 301 389 569 bytes (~301,4 MB)
**SHA-256:** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

Software propietario. El código fuente no se publica. Consulta [LICENSE](LICENSE) para las condiciones.

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="zh"></a>
## 中文

**Video Tools** 是一款免费的 Windows 视频转换、压缩与合并工具——快速、本地运行，无广告、无水印。所有处理都在你的电脑上完成，文件不会上传到任何地方。内置 ffmpeg 引擎，无需另行安装编解码器或其他工具。

### 功能
- **转换：** 可直接复制流而不重新编码，也可选择编码器完全重新编码；10 种格式：MP4（H.264、H.265、AV1）、MKV、MOV（ProRes）、WebM（VP9）、AVI（Xvid）、MPEG-2、MPEG-TS、FLV、GIF 和动态 WebP。
- **音频：** MP3、M4A/ALAC、FLAC、OGG、Opus 和 WAV 可作为普通输出；可从视频或整个文件夹中提取音频。
- **字幕：** 烧录到画面中、添加带语言标记的 mov_text 字幕轨，或提取内嵌字幕为 .srt/.ass（PGS/DVD 提取为 .sup/.sub）。
- **合并：** 将多个视频按所需顺序合并为一个 MP4；编解码器一致时无需重新编码，不同格式支持智能合并；可拖动行调整顺序，显示总时长和大小。
- **目标大小与预设：** H.265、VP9 和 AV1 支持按目标文件大小选择码率；内置 Discord、Telegram、VK、YouTube 1080p/4K、竖屏 9:16 和“即时通讯软件”720p 预设；支持自定义预设、历史记录及 JSON 导出/导入。
- **速度与质量：** 硬件编码 NVENC/QSV/AMF、GPU 解码 d3d11va/cuda/qsv、去隔行、10-bit HDR 与 HDR → SDR、10 秒试转片段及大小估算。
- **智能队列与批处理：** 每个文件独立配置、暂停及重启后继续、并行任务、文件夹监视（每个文件夹独立配置，成功后删除源文件）、托盘通知与开机启动、CSV/JSON 报告。
- **Windows 集成：** 资源管理器右键菜单“转换为 MP4 (Video Tools)”、任务栏进度、快捷键窗口、高 DPI 与窗口位置记忆。
- **现代深色界面：** 可折叠日志、状态/配置列、带进度和取消按钮的状态栏、带节省量和“显示报告”的完成横幅、速度与剩余时间。
- **诊断与报告：** ffprobe 文件报告和损坏文件的内置诊断。
- **迷你播放器：** 双击列表行预览；前后对比、0.5–2x 速度、音量及 Ctrl+S 截图。
- **命令行：** VideoTools-cli.exe — convert、audio、subs、merge、presets、watch、probe；--jobs、--json、--hwaccel。
- **在线转换器：** 在网站浏览器中运行，文件不会上传；MP4、MKV、WebM (VP8)、MP3、WAV 和 GIF；约 500 MB、10 分钟。
- **五种语言与帮助：** 界面和帮助支持俄语、英语、德语、西班牙语和中文；内置用户指南和 FFmpeg 参考，支持搜索、历史记录和插图。

### 0.17.6 新增
- 更新 5 种语言的帮助和网站截图（当前深色 CustomTkinter 界面）。
- 帮助：更新了章节截图映射。
- 网站：更新了“转换”、“格式与预设”、“合并”图片和截图说明。

### 安装
1. 从 [Releases](https://github.com/bolichik-hue/VideoTools/releases/latest) 下载 VideoTools-Setup-0.17.6.exe。
2. 运行安装程序并选择界面语言。
3. 完成——开始菜单会创建快捷方式（勾选后也会在桌面创建）。

Scoop：`scoop bucket add bolik https://github.com/bolichik-hue/scoop-bucket`，然后 `scoop install bolik/videotools`。Chocolatey：`choco install videotools -y`。

系统要求：Windows 10/11（64 位），约 1 GB 可用磁盘空间。仅在更新和反馈时需要联网——转换完全离线运行。安装程序没有数字签名；Windows SmartScreen 可能提示：**更多信息 → 仍要运行**。

**当前版本：** 0.17.6
**安装包大小：** 301 389 569 字节（约 301.4 MB）
**SHA-256：** `84cfb9b0a7abd3ae9ac085e5059f5dc5043b62e766738109991b2fa56cae167b`

```powershell
Get-FileHash .\VideoTools-Setup-0.17.6.exe -Algorithm SHA256
```

专有软件，源代码不公开。使用条款见 [LICENSE](LICENSE)。

© 2026 Болеслав Байков (Bolik.inc)
