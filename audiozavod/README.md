# AudioZavod

**Русский** · **English** · **Deutsch** · **Español** · **中文**

[Русский](#ru) · [English](#en) · [Deutsch](#de) · [Español](#es) · [中文](#zh)

## Скриншоты · Screenshots · Screenshots · Capturas · 截图

![Многодорожечный редактор](screenshots/editor.png)
*Многодорожечный редактор и waveform · Multi-track editor and waveform · Mehrspur-Editor und Wellenform · Editor multipista y forma de onda · 多轨编辑器与波形*

![AI-модули](screenshots/ai.png)
*AI-модули: транскрипция, паузы, шумоподавление, стемы, озвучка · AI modules: transcription, silence, denoise, stems, voice-over · KI-Module: Transkription, Pausen, Rauschunterdrückung, Stems, Sprachausgabe · Módulos de IA: transcripción, silencios, reducción de ruido, stems, locución · AI 模块：转录、静音、降噪、分轨、配音*

![Правка по тексту](screenshots/transcript.png)
*Правка по тексту транскрипта · Transcript-based editing · Bearbeitung über das Transkript · Edición por transcripción · 按转录文本编辑*

![Экспорт](screenshots/export.png)
*Экспорт: WAV, MP3, FLAC, OGG, LUFS, метаданные и главы · Export: WAV, MP3, FLAC, OGG, LUFS, tags and chapters · Export: WAV, MP3, FLAC, OGG, LUFS, Tags und Kapitel · Exportación: WAV, MP3, FLAC, OGG, LUFS, etiquetas y capítulos · 导出：WAV、MP3、FLAC、OGG、LUFS、标签与章节*

![Эффекты и автоматизация](screenshots/inspector.png)
*Инспектор: эффекты дорожки и автоматизация · Inspector: track effects and automation · Inspektor: Spur-Effekte und Automation · Inspector: efectos de pista y automatización · 检查器：音轨效果与自动化*

![Встроенная справка](screenshots/help.png)
*Встроенная справка на 5 языках · Built-in help in 5 languages · Integrierte Hilfe in 5 Sprachen · Ayuda integrada en 5 idiomas · 内置 5 种语言帮助*

![Обновления и откат версий](screenshots/updates.png)
*Обновления и откат версий прямо из программы · In-app updates and version rollback · Updates und Versions-Rollback in der App · Actualizaciones y vuelta atrás de versión desde la app · 程序内更新与版本回退*

---

<a id="ru"></a>
## Русский

**AudioZavod** — бесплатный локальный аудиоредактор с AI для Windows: неразрушающий многодорожечный монтаж, 11 встроенных эффектов, VST3- и VST2-плагины, автоматизация, запись с микрофона и AI-модули — транскрипция Whisper, удаление пауз, шумоподавление, разделение на стемы, анализ микса и озвучка. Вся обработка идёт на вашем компьютере: файлы никуда не загружаются.

**Скачать:** [страница на сайте](https://bolik.online/audiozavod.php) · [архив 0.019](https://bolik.online/Utilits/Audio_zavod/AudioZavod-0.019-win64.zip) · [манифест версий](https://bolik.online/Utilits/Audio_zavod/version.json) · [GitHub](https://github.com/bolichik-hue/AudioZavod)

### Возможности

- **Монтаж:** неразрушающий мультитрек, waveform, выделение, cut/copy/paste, разрезание, trim, фейды, реверс, нормализация, кроссфейды и привязка к zero-crossing.
- **11 встроенных эффектов:** эквалайзер, компрессор, реверберация, лимитер, дисторшн, шумовой гейт, фильтры НЧ/ВЧ, режектор, хорус, эхо/задержка — с пресетами; эффекты доступны на клипе, дорожке и мастере.
- **VST3 и VST2:** хост VST3 (pedalboard) и собственный VST2-хост на ctypes; 10 бесплатных VST3-плагинов (7 продуктов: Airwindows Consolidated, Dragonfly Reverb, TDR Nova, TDR Kotelnikov, TDR VOS SlickEQ, PeakEater, modEQ) уже в комплекте; живое превью и мониторинг параметров.
- **Автоматизация:** громкость, панорама и параметры эффектов по времени; точки перетаскиваются мышью прямо на дорожке.
- **AI-модули (локально на CPU):** транскрипция Whisper (SRT/VTT/TXT), удаление пауз, шумоподавление, анализ микса, озвучка (SAPI / edge-tts / Piper), разделение на стемы (Demucs), мастер-ассистент, умное завершение, умный монтаж по транскрипту, правка текста с пересборкой аудио, автодакинг, авто-цепочка для голоса, растяжение времени, диаризация спикеров, джингл/аутро.
- **Правка по тексту транскрипта:** удаление слов и пауз с ripple-сдвигом, перенос слов, замена слов озвучкой TTS с пересборкой аудио.
- **MIDI:** импорт `.mid`/`.midi` с синтезом в аудиодорожку и экспорт меток проекта в MIDI-файл.
- **Запись с микрофона:** с прослушиванием остальных дорожек и калибровкой смещения.
- **Экспорт:** WAV, MP3, FLAC, OGG; нормализация по пику или по громкости LUFS (BS.1770-4); каждая дорожка отдельным файлом (ZIP); метаданные ID3/Vorbis и RIFF INFO, главы из меток, обложка для MP3/FLAC/WAV.
- **Точное превью:** при включённых VST-плагинах или автоматизации эффектов микс рендерится на сервере и звучит так же, как в экспорте.
- **Спектрограмма** на клипах таймлайна.
- **Пакетная обработка:** очередь файлов — удаление пауз, LUFS-нормализация, конвертация, результат одним ZIP.
- **Шаблоны и пресеты:** проекты «Подкаст», «YouTube», «Стриминг»; пресеты экспорта.
- **Аккаунт и облако:** вход через bolik.online (device flow), синхронизация JSON проекта и медиафайлов.
- **Нативный вывод:** WASAPI exclusive / ASIO через sounddevice (PortAudio).
- **Командная строка:** `scripts/az_cli.py` — `process`, `trim`, `batch`, `midi`, `markers`.
- **Обновления:** прямо из программы, включая откат на старую версию, с проверкой SHA-256.
- **Интерфейс и справка на 5 языках:** русский, English, Deutsch, Español, 中文.
- **Онлайн-конвертер** на странице программы: работает в браузере, файл не уходит на сервер.

### Системные требования

- Windows 10/11 (64-бит).
- WebView2 Runtime (входит в состав Microsoft Edge).
- `ffmpeg` в PATH.
- Около 1 ГБ свободного места на диске (распакованная сборка — около 1 ГБ, архив — 478,6 МБ).
- Интернет нужен для обновлений, аккаунта и облачной синхронизации; AI-модели, плагины и интерфейс уже внутри архива — монтаж и AI-модули работают офлайн.

### Установка

1. Скачайте `AudioZavod-0.019-win64.zip` со страницы [bolik.online/audiozavod.php](https://bolik.online/audiozavod.php).
2. Распакуйте архив в любую папку и запустите `AudioZavod.exe` — установка не требуется.
3. Для первого запуска нужен установленный `ffmpeg` в PATH.

**Текущая версия:** 0.019 (28.12.2026)
**Размер архива:** 478 610 067 байт (~478,6 МБ)
**SHA-256:** `716b4767680aa030422919058b3359904c1c1fbdce17a25437b724e41f314395`

Проверить хеш в PowerShell:

```powershell
Get-FileHash .\AudioZavod-0.019-win64.zip -Algorithm SHA256
```

### Обратная связь

- [Страница программы на сайте](https://bolik.online/audiozavod.php) — версии, история изменений, онлайн-конвертер.
- [Сообщество ВКонтакте «Bolik online»](https://vk.com/bolik_online) — новости и комментарии.
- [Каталог программ Bolik online](https://bolik.online).

### Лицензия

Бесплатная программа для Windows (freeware). Исходный код отдельно не публикуется. Сторонние плагины и библиотеки распространяются под собственными лицензиями.

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="en"></a>
## English

**AudioZavod** is a free local audio editor with AI for Windows: non-destructive multi-track editing, 11 built-in effects, VST3 and VST2 plugins, automation, microphone recording and AI modules — Whisper transcription, silence removal, noise reduction, stem separation, mix analysis and voice-over. All processing happens on your computer: your files are never uploaded anywhere.

**Download:** [website page](https://bolik.online/audiozavod.php) · [0.019 archive](https://bolik.online/Utilits/Audio_zavod/AudioZavod-0.019-win64.zip) · [version manifest](https://bolik.online/Utilits/Audio_zavod/version.json) · [GitHub](https://github.com/bolichik-hue/AudioZavod)

### Features

- **Editing:** non-destructive multi-track timeline, waveform, selection, cut/copy/paste, split, trim, fades, reverse, normalise, crossfades and zero-crossing snapping.
- **11 built-in effects:** EQ, compressor, reverb, limiter, distortion, noise gate, low-pass/high-pass filters, notch, chorus, echo/delay — with presets; effects work on clips, tracks and the master bus.
- **VST3 and VST2:** VST3 host (pedalboard) and a custom ctypes VST2 host; 10 free VST3 plugins included (Airwindows Consolidated, Dragonfly Reverb, TDR Nova, TDR Kotelnikov, TDR VOS SlickEQ, PeakEater, modEQ); live preview and parameter monitoring.
- **Automation:** volume, pan and effect parameters over time; points can be dragged directly on the track.
- **AI modules (local, CPU):** Whisper transcription (SRT/VTT/TXT), silence removal, noise reduction, mix analysis, voice-over (SAPI / edge-tts / Piper), stem separation (Demucs), mastering assistant, smart ending, transcript-based smart editing, text replacement with audio rebuild, auto-ducking, voice chain, time-stretch, speaker diarization, jingle/outro.
- **Transcript editing:** remove words and pauses with ripple shift, move words, replace words with TTS voice-over and rebuild the audio.
- **MIDI:** import `.mid`/`.midi` and synthesise them into an audio track; export project markers to a MIDI file.
- **Microphone recording:** with playback of other tracks and recording offset calibration.
- **Export:** WAV, MP3, FLAC, OGG; peak or LUFS loudness normalisation (BS.1770-4); each track as a separate file (ZIP); ID3/Vorbis tags and RIFF INFO, chapters from markers, cover art for MP3/FLAC/WAV.
- **Exact preview:** when enabled VST plugins or effect automation are present, the mix is rendered on the server and sounds exactly like the export.
- **Spectrogram** on timeline clips.
- **Batch processing:** file queue — silence removal, LUFS normalisation, conversion, results in one ZIP.
- **Templates and presets:** "Podcast", "YouTube", "Streaming" project templates; export presets.
- **Account and cloud:** sign-in via bolik.online (device flow), project JSON and media sync.
- **Native output:** WASAPI exclusive / ASIO via sounddevice (PortAudio).
- **Command line:** `scripts/az_cli.py` — `process`, `trim`, `batch`, `midi`, `markers`.
- **Updates:** built into the app, including rollback to an older version, with SHA-256 verification.
- **Interface and help in 5 languages:** Russian, English, German, Spanish, Chinese.
- **Online converter** on the program page: runs in the browser, the file is never uploaded to a server.

### System requirements

- Windows 10/11 (64-bit).
- WebView2 Runtime (included with Microsoft Edge).
- `ffmpeg` in PATH.
- About 1 GB of free disk space (the unpacked build is about 1 GB, the archive is 478.6 MB).
- Internet is needed for updates, account and cloud sync; AI models, plugins and the interface are already inside the archive — editing and AI modules work offline.

### Installation

1. Download `AudioZavod-0.019-win64.zip` from [bolik.online/audiozavod.php](https://bolik.online/audiozavod.php).
2. Unpack the archive into any folder and run `AudioZavod.exe` — no installation required.
3. `ffmpeg` must be installed and available in PATH for the first launch.

**Current version:** 0.019 (28.12.2026)
**Archive size:** 478,610,067 bytes (~478.6 MB)
**SHA-256:** `716b4767680aa030422919058b3359904c1c1fbdce17a25437b724e41f314395`

Verify the hash in PowerShell:

```powershell
Get-FileHash .\AudioZavod-0.019-win64.zip -Algorithm SHA256
```

### Feedback

- [Program page on the website](https://bolik.online/audiozavod.php) — versions, changelog, online converter.
- [VK community "Bolik online"](https://vk.com/bolik_online) — news and comments.
- [Bolik online software catalogue](https://bolik.online).

### License

Free software for Windows (freeware). The source code is not published separately. Third-party plugins and libraries are distributed under their own licenses.

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="de"></a>
## Deutsch

**AudioZavod** ist ein kostenloser lokaler Audio-Editor mit KI für Windows: zerstörungsfreier Mehrspur-Schnitt, 11 integrierte Effekte, VST3- und VST2-Plugins, Automation, Mikrofonaufnahme und KI-Module — Whisper-Transkription, Pausen entfernen, Rauschunterdrückung, Stem-Trennung, Mix-Analyse und Sprachausgabe. Die gesamte Verarbeitung erfolgt auf Ihrem Computer: Dateien werden nirgendwohin hochgeladen.

**Herunterladen:** [Seite auf der Website](https://bolik.online/audiozavod.php) · [Archiv 0.019](https://bolik.online/Utilits/Audio_zavod/AudioZavod-0.019-win64.zip) · [Versionsmanifest](https://bolik.online/Utilits/Audio_zavod/version.json) · [GitHub](https://github.com/bolichik-hue/AudioZavod)

### Funktionen

- **Schnitt:** zerstörungsfreie Mehrspur-Zeitleiste, Wellenform, Auswahl, Ausschneiden/Kopieren/Einfügen, Teilen, Trimmen, Fades, Rückwärts, Normalisieren, Crossfades und Zero-Crossing-Rastung.
- **11 integrierte Effekte:** EQ, Kompressor, Reverb, Limiter, Distortion, Noise Gate, Tief-/Hochpass, Notch, Chorus, Echo/Delay — mit Presets; Effekte auf Clip-, Spur- und Master-Ebene.
- **VST3 und VST2:** VST3-Host (pedalboard) und ein eigener VST2-Host auf ctypes; 10 kostenlose VST3-Plugins bereits enthalten (Airwindows Consolidated, Dragonfly Reverb, TDR Nova, TDR Kotelnikov, TDR VOS SlickEQ, PeakEater, modEQ); Live-Vorschau und Parameter-Monitoring.
- **Automation:** Lautstärke, Panorama und Effektparameter über die Zeit; Punkte lassen sich direkt auf der Spur ziehen.
- **KI-Module (lokal, CPU):** Whisper-Transkription (SRT/VTT/TXT), Pausen entfernen, Rauschunterdrückung, Mix-Analyse, Sprachausgabe (SAPI / edge-tts / Piper), Stem-Trennung (Demucs), Mastering-Assistent, intelligentes Ende, intelligenter Schnitt per Transkript, Textersetzung mit Audio-Neuaufbau, Auto-Ducking, Voice-Kette, Time-Stretch, Sprecher-Diarisierung, Jingle/Outro.
- **Transkript-Bearbeitung:** Wörter und Pausen mit Ripple-Verschiebung entfernen, Wörter verschieben, Wörter per TTS ersetzen und Audio neu aufbauen.
- **MIDI:** Import von `.mid`/`.midi` mit Synthese in eine Audiospur; Export der Projektmarker als MIDI-Datei.
- **Mikrofonaufnahme:** mit Wiedergabe der übrigen Spuren und Kalibrierung des Aufnahmeversatzes.
- **Export:** WAV, MP3, FLAC, OGG; Normalisierung nach Spitzenwert oder LUFS (BS.1770-4); jede Spur als eigene Datei (ZIP); ID3/Vorbis-Tags und RIFF INFO, Kapitel aus Markern, Cover für MP3/FLAC/WAV.
- **Exakte Vorschau:** bei aktiven VST-Plugins oder Effekt-Automation wird der Mix auf dem Server gerendert und klingt wie der Export.
- **Spektrogramm** auf den Clips der Zeitleiste.
- **Stapelverarbeitung:** Datei-Warteschlange — Pausen entfernen, LUFS-Normalisierung, Konvertierung, Ergebnis als ZIP.
- **Vorlagen und Presets:** Projektvorlagen „Podcast“, „YouTube“, „Streaming“; Export-Presets.
- **Konto und Cloud:** Anmeldung über bolik.online (Device Flow), Synchronisation von Projekt-JSON und Mediendateien.
- **Native Ausgabe:** WASAPI exclusive / ASIO über sounddevice (PortAudio).
- **Befehlszeile:** `scripts/az_cli.py` — `process`, `trim`, `batch`, `midi`, `markers`.
- **Updates:** direkt in der App, inklusive Rollback auf eine ältere Version, mit SHA-256-Prüfung.
- **Oberfläche und Hilfe in 5 Sprachen:** Russisch, Englisch, Deutsch, Spanisch, Chinesisch.
- **Online-Konverter** auf der Programmseite: läuft im Browser, die Datei wird nicht auf einen Server hochgeladen.

### Systemanforderungen

- Windows 10/11 (64 Bit).
- WebView2 Runtime (im Lieferumfang von Microsoft Edge).
- `ffmpeg` in PATH.
- Etwa 1 GB freier Speicherplatz (die entpackte Version ist etwa 1 GB groß, das Archiv 478,6 MB).
- Internet wird für Updates, Konto und Cloud-Synchronisation benötigt; KI-Modelle, Plugins und Oberfläche sind bereits im Archiv enthalten — Schnitt und KI-Module funktionieren offline.

### Installation

1. Laden Sie `AudioZavod-0.019-win64.zip` von [bolik.online/audiozavod.php](https://bolik.online/audiozavod.php) herunter.
2. Entpacken Sie das Archiv in einen beliebigen Ordner und starten Sie `AudioZavod.exe` — eine Installation ist nicht erforderlich.
3. Für den ersten Start muss `ffmpeg` in PATH vorhanden sein.

**Aktuelle Version:** 0.019 (28.12.2026)
**Größe des Archivs:** 478 610 067 Bytes (~478,6 MB)
**SHA-256:** `716b4767680aa030422919058b3359904c1c1fbdce17a25437b724e41f314395`

Hash in PowerShell prüfen:

```powershell
Get-FileHash .\AudioZavod-0.019-win64.zip -Algorithm SHA256
```

### Feedback

- [Programmseite auf der Website](https://bolik.online/audiozavod.php) — Versionen, Änderungshistorie, Online-Konverter.
- [VK-Community „Bolik online“](https://vk.com/bolik_online) — Neuigkeiten und Kommentare.
- [Software-Katalog Bolik online](https://bolik.online).

### Lizenz

Kostenlose Software für Windows (Freeware). Der Quellcode wird nicht separat veröffentlicht. Drittanbieter-Plugins und -Bibliotheken stehen unter ihren eigenen Lizenzen.

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="es"></a>
## Español

**AudioZavod** es un editor de audio local y gratuito con IA para Windows: edición multipista no destructiva, 11 efectos integrados, plugins VST3 y VST2, automatización, grabación con micrófono y módulos de IA — transcripción con Whisper, eliminación de silencios, reducción de ruido, separación de stems, análisis de mezcla y locución. Todo el procesamiento ocurre en tu ordenador: los archivos nunca se suben a ningún sitio.

**Descargar:** [página en el sitio](https://bolik.online/audiozavod.php) · [archivo 0.019](https://bolik.online/Utilits/Audio_zavod/AudioZavod-0.019-win64.zip) · [manifiesto de versiones](https://bolik.online/Utilits/Audio_zavod/version.json) · [GitHub](https://github.com/bolichik-hue/AudioZavod)

### Funciones

- **Edición:** línea de tiempo multipista no destructiva, forma de onda, selección, cortar/copiar/pegar, dividir, recortar, fundidos, inversión, normalización, fundidos cruzados y ajuste a cero.
- **11 efectos integrados:** ecualizador, compresor, reverberación, limitador, distorsión, puerta de ruido, filtros paso alto/bajo, notch, chorus, eco/retardo — con preajustes; efectos en clips, pistas y máster.
- **VST3 y VST2:** host VST3 (pedalboard) y host VST2 propio sobre ctypes; 10 plugins VST3 gratuitos ya incluidos (Airwindows Consolidated, Dragonfly Reverb, TDR Nova, TDR Kotelnikov, TDR VOS SlickEQ, PeakEater, modEQ); vista previa en vivo y monitorización de parámetros.
- **Automatización:** volumen, panorama y parámetros de efectos en el tiempo; los puntos se arrastran directamente en la pista.
- **Módulos de IA (locales, CPU):** transcripción Whisper (SRT/VTT/TXT), eliminación de silencios, reducción de ruido, análisis de mezcla, locución (SAPI / edge-tts / Piper), separación de stems (Demucs), asistente de masterización, final inteligente, edición inteligente por transcripción, sustitución de texto con reconstrucción de audio, auto-ducking, cadena de voz, time-stretch, diarización de hablantes, jingle/outro.
- **Edición por transcripción:** eliminar palabras y pausas con desplazamiento ripple, mover palabras, sustituir palabras con locución TTS y reconstruir el audio.
- **MIDI:** importar `.mid`/`.midi` con síntesis a una pista de audio; exportar los marcadores del proyecto a un archivo MIDI.
- **Grabación con micrófono:** con reproducción de las demás pistas y calibración del desfase de grabación.
- **Exportación:** WAV, MP3, FLAC, OGG; normalización por pico o por LUFS (BS.1770-4); cada pista en un archivo aparte (ZIP); etiquetas ID3/Vorbis y RIFF INFO, capítulos a partir de marcadores, carátula para MP3/FLAC/WAV.
- **Vista previa exacta:** con plugins VST activos o automatización de efectos, la mezcla se renderiza en el servidor y suena igual que la exportación.
- **Espectrograma** en los clips de la línea de tiempo.
- **Procesamiento por lotes:** cola de archivos — eliminación de silencios, normalización LUFS, conversión, resultado en un ZIP.
- **Plantillas y preajustes:** plantillas de proyecto «Podcast», «YouTube», «Streaming»; preajustes de exportación.
- **Cuenta y nube:** inicio de sesión mediante bolik.online (device flow), sincronización del JSON del proyecto y de los medios.
- **Salida nativa:** WASAPI exclusive / ASIO mediante sounddevice (PortAudio).
- **Línea de comandos:** `scripts/az_cli.py` — `process`, `trim`, `batch`, `midi`, `markers`.
- **Actualizaciones:** desde la propia aplicación, incluida la vuelta atrás de versión, con verificación SHA-256.
- **Interfaz y ayuda en 5 idiomas:** ruso, inglés, alemán, español y chino.
- **Convertidor en línea** en la página del programa: funciona en el navegador, el archivo no se sube a ningún servidor.

### Requisitos

- Windows 10/11 (64 bits).
- WebView2 Runtime (incluido con Microsoft Edge).
- `ffmpeg` en PATH.
- Unos 1 GB de espacio libre en disco (la versión descomprimida ocupa unos 1 GB, el archivo 478,6 MB).
- Internet solo es necesario para actualizaciones, cuenta y sincronización en la nube; los modelos de IA, plugins e interfaz ya están dentro del archivo: la edición y los módulos de IA funcionan sin conexión.

### Instalación

1. Descarga `AudioZavod-0.019-win64.zip` desde [bolik.online/audiozavod.php](https://bolik.online/audiozavod.php).
2. Descomprime el archivo en cualquier carpeta y ejecuta `AudioZavod.exe` — no hace falta instalación.
3. Para el primer inicio, `ffmpeg` debe estar instalado en PATH.

**Versión actual:** 0.019 (28.12.2026)
**Tamaño del archivo:** 478 610 067 bytes (~478,6 MB)
**SHA-256:** `716b4767680aa030422919058b3359904c1c1fbdce17a25437b724e41f314395`

Comprobar el hash en PowerShell:

```powershell
Get-FileHash .\AudioZavod-0.019-win64.zip -Algorithm SHA256
```

### Comentarios

- [Página del programa en el sitio](https://bolik.online/audiozavod.php) — versiones, historial de cambios, convertidor en línea.
- [Comunidad VK «Bolik online»](https://vk.com/bolik_online) — novedades y comentarios.
- [Catálogo de programas Bolik online](https://bolik.online).

### Licencia

Software gratuito para Windows (freeware). El código fuente no se publica por separado. Los plugins y bibliotecas de terceros se distribuyen bajo sus propias licencias.

© 2026 Болеслав Байков (Bolik.inc)

---

<a id="zh"></a>
## 中文

**AudioZavod** 是一款免费的 Windows 本地 AI 音频编辑器：无损多轨编辑、11 种内置效果器、VST3 与 VST2 插件、自动化、麦克风录音，以及 AI 模块——Whisper 转录、删除静音、降噪、分轨、混音分析和配音。所有处理都在你的电脑上完成，文件不会上传到任何地方。

**下载：** [网站页面](https://bolik.online/audiozavod.php) · [0.019 压缩包](https://bolik.online/Utilits/Audio_zavod/AudioZavod-0.019-win64.zip) · [版本清单](https://bolik.online/Utilits/Audio_zavod/version.json) · [GitHub](https://github.com/bolichik-hue/AudioZavod)

### 功能

- **编辑：** 无损多轨时间线、波形、选择、剪切/复制/粘贴、分割、裁剪、淡入淡出、倒放、归一化、交叉淡化与过零点吸附。
- **11 种内置效果：** 均衡器、压缩器、混响、限制器、失真、噪声门、高通/低通滤波、陷波、合唱、回声/延迟——带预设；效果可用于片段、音轨和总线上。
- **VST3 与 VST2：** VST3 宿主（pedalboard）和自研 ctypes VST2 宿主；已内置 10 个免费 VST3 插件（Airwindows Consolidated、Dragonfly Reverb、TDR Nova、TDR Kotelnikov、TDR VOS SlickEQ、PeakEater、modEQ）；实时预览和参数监听。
- **自动化：** 音量、声像和效果参数随时间变化；可直接在音轨上拖动节点。
- **AI 模块（本地 CPU）：** Whisper 转录（SRT/VTT/TXT）、删除静音、降噪、混音分析、配音（SAPI / edge-tts / Piper）、分轨（Demucs）、母带助手、智能收尾、按转录文本智能剪辑、文字替换并重建音频、自动闪避、人声处理链、时间拉伸、说话人分离、片头/片尾。
- **按转录文本编辑：** 删除词语和停顿并联动平移、移动词语、用 TTS 配音替换词语并重建音频。
- **MIDI：** 导入 `.mid`/`.midi` 并合成为音频轨；将项目标记导出为 MIDI 文件。
- **麦克风录音：** 录音时播放其他音轨，并可校准录音偏移。
- **导出：** WAV、MP3、FLAC、OGG；峰值或 LUFS 响度归一化（BS.1770-4）；每条音轨单独导出（ZIP）；ID3/Vorbis 标签与 RIFF INFO、由标记生成章节、MP3/FLAC/WAV 封面。
- **精确预览：** 启用 VST 插件或效果自动化时，混音在服务端渲染，听感与导出完全一致。
- **频谱图** 叠加在时间线片段上。
- **批处理：** 文件队列——删除静音、LUFS 归一化、转换，结果打包为 ZIP。
- **模板与预设：** “播客”“YouTube”“流媒体”项目模板；导出预设。
- **账号与云同步：** 通过 bolik.online 登录（device flow），同步项目 JSON 和媒体文件。
- **原生输出：** 通过 sounddevice（PortAudio）使用 WASAPI exclusive / ASIO。
- **命令行：** `scripts/az_cli.py` — `process`、`trim`、`batch`、`midi`、`markers`。
- **更新：** 程序内更新，支持回退到旧版本，并校验 SHA-256。
- **界面与帮助支持 5 种语言：** 俄语、英语、德语、西班牙语、中文。
- **在线转换器** 位于程序页面：在浏览器中运行，文件不会上传到服务器。

### 系统要求

- Windows 10/11（64 位）。
- WebView2 Runtime（随 Microsoft Edge 安装）。
- PATH 中有 `ffmpeg`。
- 约 1 GB 可用磁盘空间（解压后约 1 GB，压缩包 478.6 MB）。
- 仅在更新、账号和云同步时需要联网；AI 模型、插件和界面已包含在压缩包内——编辑和 AI 模块可离线运行。

### 安装

1. 从 [bolik.online/audiozavod.php](https://bolik.online/audiozavod.php) 下载 `AudioZavod-0.019-win64.zip`。
2. 解压到任意文件夹并运行 `AudioZavod.exe`——无需安装。
3. 首次运行需要系统 PATH 中已安装 `ffmpeg`。

**当前版本：** 0.019（28.12.2026）
**压缩包大小：** 478 610 067 字节（约 478.6 MB）
**SHA-256：** `716b4767680aa030422919058b3359904c1c1fbdce17a25437b724e41f314395`

在 PowerShell 中校验：

```powershell
Get-FileHash .\AudioZavod-0.019-win64.zip -Algorithm SHA256
```

### 反馈

- [网站上的程序页面](https://bolik.online/audiozavod.php) —— 版本、更新日志、在线转换器。
- [VK 社区 «Bolik online»](https://vk.com/bolik_online) —— 新闻与评论。
- [Bolik online 软件目录](https://bolik.online)。

### 许可

面向 Windows 的免费软件（freeware）。源代码不单独公开。第三方插件和库遵循各自的许可证。

© 2026 Болеслав Байков (Bolik.inc)
