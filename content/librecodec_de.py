"""LibreCodec pages in German."""

LANGUAGE = {
    "code": "de",
    "html": "de",
    "og": "de_DE",
    "name": "Deutsch",
    "hint": "Diese Seite gibt es auch auf Deutsch.",
    "slugs": {
        "home": "",
        "check": "dateiformat-erkennen",
        "hevc": "hevc-windows-11",
        "heic": "heic-oeffnen-windows-11",
        "sound": "video-ohne-ton-dts-dolby",
        "jxl": "jxl-oeffnen-windows-11",
        "av1": "av1-windows-11",
    },
}

COMMON = {
    "navigation": "Brotkrumennavigation",
    "skip": "Zum Inhalt",
    "guides": "Anleitungen",
    "source": "Quellcode",
    "languages": "Sprache",
    "download": "LibreCodec herunterladen",
    "download_short": "Herunterladen",
    "download_note": "Kostenloses ZIP, {size} MB, für Windows 11 und 10 mit 64 Bit",
    "version": "Version {version}",
    "copy": "Kopieren",
    "copied": "Kopiert",
    "short_answer": "Kurz gesagt",
    "questions": "Fragen",
    "more_guides": "Weitere Anleitungen",
    "checked": "Geprüft am {date}",
    "sources": "Quellen",
    "footer_licence": "Open Source unter der MIT-Lizenz. Enthält FFmpeg, dav1d, libjxl und weitere Software mit eigenen Lizenzen.",
    "footer_patents": "Manche Formate, vor allem HEVC, sind in einigen Ländern durch Patente geschützt. LibreCodec enthält keine Patentlizenz: Kläre, ob du eine brauchst, bevor du es in ein Produkt einbaust.",
    "footer_trademark": "LibreCodec gehört nicht zu Microsoft, Apple oder den Inhabern der Formate. Ihre Namen sagen nur, womit es funktioniert.",
    "footer_problem": "Datei melden, die sich nicht öffnet",
    "footer_projects": "Weitere Programme von tiadiff",
}

INSTALL = """
<div class="note"><p>LibreCodec ist nicht signiert. <a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.md#installation">Prüfe die Herkunft des Pakets</a>, bevor du das Installationsprogramm startest. Wenn Windows es blockiert, lass die Schutzfunktionen eingeschaltet.</p></div>
<ol class="steps">
  <li><strong>Lade das ZIP herunter</strong> und wähle <em>Alle extrahieren</em>.</li>
  <li><strong>Starte <code>install.cmd</code></strong> im neuen Ordner und erlaube die Änderungen.</li>
  <li><strong>Schließe die Apps</strong>, die die neuen Formate nutzen sollen, und öffne sie wieder.</li>
</ol>
"""

HOME = {
    "title": "LibreCodec: kostenlose HEVC-, HEIC- und AV1-Codecs für Windows",
    "description": "Öffne HEVC-Videos, HEIC-Fotos, AV1, DTS und Hunderte weitere Formate in den Windows-Apps, die du schon nutzt. Kostenlos, Open Source, mit automatischen Updates.",
    "h1": "HEVC, HEIC und AV1 in den Windows-Apps, die du schon nutzt",
    "lead": "LibreCodec ergänzt die Decoder, die Windows fehlen. Danach öffnen Medienwiedergabe, Fotos und Explorer die Fotos vom iPhone, 4K-Videos und Filme, die bisher stumm blieben. Es ist kostenlos und Open Source und hält sich selbst aktuell.",
    "demo_label": "Dieselben Dateien, vorher und nachher",
    "demo_alone": "Nur Windows",
    "demo_with": "Mit LibreCodec",
    "demo": [
        ("IMG_4021.HEIC", "HEIC-Foto", "Erweiterung nötig", "Öffnet sich"),
        ("drone-4k.mp4", "HEVC-Video", "Codec fehlt", "Läuft"),
        ("film.mkv", "DTS-Ton", "Kein Ton", "Läuft mit Ton"),
        ("A001_C003.mov", "Apple ProRes", "Codec fehlt", "Läuft"),
        ("poster.jxl", "JPEG XL", "Erweiterung nötig", "Öffnet sich"),
        ("tv.ts", "TV-Aufnahme", "Keine Untertitel", "Mit Untertiteln"),
    ],
    "demo_note": "Auf einem PC ohne zusätzliche Codecs. Manche Hersteller liefern einige davon mit.",
    "proof_title": "Wie viel mehr sich abspielen lässt",
    "proof_text": "Die Entwickler von FFmpeg pflegen eine Sammlung schwieriger und seltener Dateien. Mit 3.912 davon, Filmen und Tönen, wurde die Technik der Windows-11-Medienwiedergabe getestet.",
    "proof_alone": "Nur Windows",
    "proof_with": "Mit LibreCodec 0.15.0",
    "proof_note": "Mit den Dateien eines normalen Computers schneidet Windows allein viel besser ab. <a href=\"{repo}/blob/main/CHANGELOG.md\">So wurde gemessen</a> (Englisch).",
    "sound_link": "Tonspur bei stummen Videos prüfen",
    "formats_title": "Was es öffnet",
    "formats": [
        ("Video", "HEVC (H.265) und AV1, auch in HDR, VVC, VP9, MPEG-2, VC-1, H.264 mit 10 Bit"),
        ("Aus Kamera und Schnitt", "ProRes, DNxHD und DNxHR, CineForm, HEVC und H.264 in 4:2:2, MXF-Dateien"),
        ("Fotos und Bilder", "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG und mehr, mit Miniaturen im Explorer"),
        ("Ton", "Dolby Digital (AC-3), Dolby Digital Plus (E-AC-3), TrueHD, DTS und DTS-HD, Opus und AAC mit vielen Kanälen, Monkey's Audio, DSD"),
        ("Untertitel", "Teletext und DVB aus TV-Aufnahmen, Blu-ray und DVD, WebVTT"),
        ("Unfertige und alte Dateien", "Abgebrochene Aufnahmen aus OBS Studio, RealMedia, Flash-Videos und rund 280 Dateiarten, die Windows nicht kennt"),
    ],
    "install_title": "Installieren",
    "install_other_title": "Oder mit einem Befehl",
    "install_other": "In PowerShell lädt dieser Befehl die neueste Version herunter, prüft und installiert sie:",
    "install_remove": "Zum Entfernen suchst du in <em>Einstellungen &gt; Apps</em> nach <strong>HEVC, HEIC, &amp; More LibreCodec</strong>. Es bleibt nichts zurück.",
    "limits_title": "Gut zu wissen, bevor du es installierst",
    "limits": [
        "<strong>Edge</strong> spielt HEVC auf Webseiten nur mit der Erweiterung von Microsoft ab. Chrome und Opera haben einen eigenen Decoder. Firefox nutzt LibreCodec, wenn deine Grafikkarte HEVC beherrscht.",
        "<strong>Geschützte Filme</strong> von Blu-ray-Discs und Streamingdiensten laufen nicht.",
        "<strong>PCs mit Snapdragon</strong> werden nicht unterstützt. Nötig ist ein Prozessor von Intel oder AMD.",
        "<strong>Es öffnet Dateien, es wandelt sie nicht um.</strong>",
        "<strong>Für einen einzigen Film</strong> brauchst du es vielleicht nicht: Auch VLC ist kostenlos und bringt eigene Codecs mit.",
    ],
    "updates_title": "Es hält sich selbst aktuell",
    "updates": "Einmal am Tag sucht Windows auf GitHub nach einer neuen stabilen Version, prüft und installiert sie, ohne Fenster und ohne Fragen. Bei einer Verbindung mit Datenlimit wartet es, und du kannst es abschalten. Versionen vor 0.15.0 können das noch nicht: Installiere die neue einmal darüber.",
    "faq": [
        ("Ist LibreCodec wirklich kostenlos?", "Ja. Der Quellcode ist öffentlich und steht unter der MIT-Lizenz. Es gibt keine Werbung, kein Konto und keine Bezahlversion."),
        ("Ist es sicher?", "GitHub baut jede Version aus dem öffentlichen Quellcode, und Microsoft Defender prüft sie vor der Veröffentlichung. Jeder kann <a href=\"{repo}#installation\">nachprüfen, dass ein Download von dort stammt</a> (Englisch). Es ist noch nicht von einer Firma signiert, deshalb zeigt Windows eine Warnung."),
        ("Brauche ich noch die HEVC-Videoerweiterungen aus dem Microsoft Store?", "Nicht für Medienwiedergabe, Fotos und Explorer. Du brauchst sie für HEVC-Videos auf Webseiten in Edge. Sind sie installiert, nutzt Windows weiterhin zuerst sie."),
        ("Welches Windows brauche ich?", "Windows 11 mit 64 Bit oder Windows 10 ab Version 1809."),
    ],
}

HEVC = {
    "title": "HEVC-Videos (H.265) unter Windows 11 kostenlos abspielen",
    "description": "MP4 oder MOV läuft unter Windows 11 nicht? Prüfe, ob das Video HEVC nutzt, vergleiche drei Lösungen und kläre die Fehler 0xC00D5212 und 0xC00D36C4.",
    "nav": "HEVC-Videos abspielen",
    "h1": "HEVC-Videos (H.265) unter Windows 11 abspielen",
    "answer": "MP4 und MOV sind Container. Das Video kann HEVC (H.265) oder H.264 verwenden. Probiere zuerst die Wiedergabe. Funktioniert sie, brauchst du nichts zu installieren. Für HEVC kannst du sonst VLC verwenden oder Windows um einen Decoder erweitern.",
    "check_link": "Prüfe, ob dein MP4- oder MOV-Video HEVC oder H.264 verwendet",
    "body": """
<h2>Was bedeuten die Fehler 0xC00D5212 und 0xC00D36C4?</h2>
<p><code>0xC00D5212</code> · Windows findet keinen passenden Decoder für die Wiedergabe. Die Meldung allein weist nicht auf HEVC hin. Siehst du ein Bild, hörst aber nichts, prüfe zuerst die <a href="/librecodec/de/video-ohne-ton-dts-dolby/">Tonspur</a>.</p>
<p><code>0xC00D36C4</code> · Windows erkennt den Typ des Datenstroms nicht. Vergleiche die Dateigröße mit dem Original. Kopiere die Datei bei Bedarf erneut oder prüfe die <a href="{home}#formats">unterstützten Formate</a>.</p>

<h2>Drei Wege im Vergleich</h2>
<div class="table"><table>
<thead><tr><th></th><th>Erwei&shy;terung von Microsoft</th><th>VLC</th><th>LibreCodec</th></tr></thead>
<tbody>
<tr><th>Preis</th><td>Preis im Store prüfen</td><td>Kostenlos</td><td>Kostenlos</td></tr>
<tr><th>Läuft in Medien&shy;wiedergabe und Fotos</th><td>Ja</td><td>Nein, in VLC</td><td>Ja</td></tr>
<tr><th>Öffnet iPhone-Fotos in Fotos</th><td>Ja, mit der kosten&shy;losen HEIF-Erwei&shy;terung</td><td>Nein</td><td>Ja</td></tr>
<tr><th>Miniaturen im Explorer</th><td>Ja</td><td>Nein</td><td>Ja</td></tr>
<tr><th>HEVC auf Webseiten in Edge</th><td>Ja</td><td>Nein</td><td>Nein</td></tr>
<tr><th>DTS-Ton, ProRes und anderes</th><td>Nein</td><td>Ja, in VLC</td><td>Ja</td></tr>
<tr><th>Von einer bekannten Firma signiert</th><td>Ja</td><td>Ja</td><td>Noch nicht</td></tr>
</tbody></table></div>
<p>Für ein einzelnes Video kannst du <a href="https://www.videolan.org/vlc/">VLC</a> mit seinen eigenen Decodern nutzen. Für die Wiedergabe in Windows-Apps vergleiche die <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">Erweiterungen von Microsoft</a> mit LibreCodec. Die Preise im Store können variieren.</p>

<h2>HEVC mit LibreCodec in Windows ergänzen</h2>
{install}
<p>Ein Doppelklick spielt das Video nun in der Medienwiedergabe ab, und der Explorer zeigt eine Miniatur davon.</p>

<h2>Wenn ein 4K-Video ruckelt</h2>
<p>LibreCodec nutzt die Grafikkarte, wenn sie das Video decodieren kann, und sonst den Prozessor. Fast alle Karten der letzten Jahre beherrschen das HEVC von Handys und Drohnen. Kameras nehmen dagegen oft in 4:2:2 auf, und das können viele Karten von NVIDIA und AMD nicht. Dann kann die Grafik im Intel-Prozessor einspringen, wenn sie eingeschaltet ist. Wie du das herausfindest, steht auf Englisch unter <a href="{repo}/blob/main/docs/troubleshooting.md">Troubleshooting</a>.</p>

<h2>HEVC auf Webseiten</h2>
<ul>
<li><strong>Chrome und Opera</strong> spielen es selbst ab, wenn deine Grafikkarte es decodieren kann.</li>
<li><strong>Firefox</strong> spielt es mit LibreCodec ab, unter derselben Bedingung.</li>
<li><strong>Edge</strong> akzeptiert nur die Erweiterung von Microsoft.</li>
</ul>
""",
    "faq": [
        ("Warum nimmt mein iPhone in HEVC auf?", "Weil die Dateien bei gleicher Qualität kleiner sind. Um ab jetzt in H.264 aufzunehmen, öffne auf dem iPhone <em>Einstellungen &gt; Kamera &gt; Formate</em> und wähle <em>Maximale Kompatibilität</em>."),
        ("Kann ich die Videos stattdessen umwandeln?", "Ja. Das kostenlose HandBrake macht daraus H.264. Das dauert, und ein wenig Qualität geht verloren."),
        ("Geht es auch mit Windows 10?", "Ja, ab Version 1809 mit 64 Bit."),
    ],
    "sources": [
        ("Microsoft: Fehlercodes der Media Foundation (Englisch)", "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"),
        ("Microsoft: in Windows enthaltene Codecs (Englisch)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: Fotos kann diesen Dateityp nicht anzeigen (Englisch)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: HEIF- und HEVC-Medien auf Apple-Geräten", "https://support.apple.com/de-de/116944"),
    ],
}

HEIC = {
    "title": "HEIC-Fotos unter Windows 11 und 10 kostenlos öffnen",
    "description": "Öffne HEIC-Fotos vom iPhone unter Windows 11 und 10. Prüfe, ob du schon ein JPEG hast und welche Erweiterungen die Fotos-App benötigt.",
    "nav": "HEIC-Fotos öffnen",
    "h1": "HEIC-Fotos unter Windows 11 und 10 öffnen",
    "answer": "Öffne ein Bild mit der Fotos-App. Wird es angezeigt, brauchst du nichts weiter. Fragt die App nach einer Erweiterung, prüfe zunächst die Kopie auf dem PC. Das iPhone kann Fotos beim Übertragen in JPEG umwandeln.",
    "check_link": "Prüfe, ob dein Foto eine HEIC-, JPEG- oder AVIF-Datei ist",
    "body": """
<h2>Warum verlangt die Fotos-App eine Videoerweiterung?</h2>
<p>Eine HEIC-Datei enthält ein mit HEVC komprimiertes Bild in einem HEIF-Container. Deshalb nennt Microsoft <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">zwei Erweiterungen: HEIF und HEVC</a>. Vielleicht sind sie bereits installiert. Bei einer JPEG-Datei hilft ein HEVC-Decoder nicht.</p>

<h2>HEIC-Fotos mit LibreCodec öffnen</h2>
{install}
<p>Jetzt öffnen sich HEIC-Fotos in Fotos, und der Explorer zeigt ihre Miniaturen. Dasselbe gilt für AVIF und JPEG XL, die immer mehr Webseiten verwenden.</p>

<h2>Wenn du nur wenige Fotos hast</h2>
<ul>
<li><strong>Kopiere sie per Kabel.</strong> Das iPhone kann sie dabei in JPEG umwandeln. Das tut es, wenn ganz unten in <em>Einstellungen &gt; Apps &gt; Fotos</em> die Option <em>Automatisch</em> gewählt ist.</li>
<li><strong>Fotografiere ab jetzt in JPEG.</strong> Öffne auf dem iPhone <em>Einstellungen &gt; Kamera &gt; Formate</em> und wähle <em>Maximale Kompatibilität</em>. Die Dateien werden größer.</li>
<li><strong>Vorsicht bei Online-Konvertern.</strong> Sie funktionieren, aber deine Fotos landen auf einem fremden Server.</li>
</ul>

<h2>Wenn ein Foto immer noch nicht aufgeht</h2>
<ul>
<li>Schließe Fotos vollständig und öffne es wieder.</li>
<li>Melde dich bei Windows ab und wieder an, vor allem wenn jemand anderes LibreCodec auf diesem PC installiert hat.</li>
<li>Prüfe die Datei: Ein Foto, das nicht bis zum Ende kopiert wurde, geht nirgends auf.</li>
</ul>
<p>Bleibt es danach geschlossen, <a href="{repo}/issues">sag uns Bescheid</a>. Von 466 HEIC- und AVIF-Fotos aus Handys, Kameras und Testsammlungen öffnen sich nur sieben nicht, und die sind absichtlich beschädigt.</p>
""",
    "faq": [
        ("Was ist der Unterschied zwischen HEIC und HEIF?", "HEIF ist der Behälter, wie eine Kiste für Bilder. Eine HEIC-Datei ist so eine Kiste mit Bildern in HEVC. Eine AVIF-Datei ist dieselbe Idee mit AV1."),
        ("Kann ich ein HEIC-Foto als JPEG speichern?", "Ja. Öffne es in Fotos und nimm <em>Speichern unter</em>. LibreCodec selbst öffnet Dateien nur, es speichert keine."),
        ("Geht dabei Qualität verloren?", "Nein. Das Foto wird nur gelesen, die Datei bleibt, wie sie ist."),
    ],
    "sources": [
        ("Microsoft: Fotos kann diesen Dateityp nicht anzeigen (Englisch)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: HEIF- und HEVC-Medien auf Apple-Geräten", "https://support.apple.com/de-de/116944"),
    ],
}

SOUND = {
    "title": "Video ohne Ton unter Windows 11: AC-3, E-AC-3 und DTS",
    "description": "Bild, aber kein Ton bei MKV oder MP4? Prüfe die Tonspur auf AC-3, E-AC-3 oder DTS. So findest du heraus, warum Dolby Digital unter Windows 11 24H2 fehlen kann.",
    "nav": "Video ohne Ton",
    "h1": "Das Video läuft unter Windows 11, aber ohne Ton",
    "answer": "Hörst du auch bei Musik nichts, prüfe Lautstärke und Ausgabegerät. Ist nur ein Video stumm, probiere zuerst eine andere Tonspur. Ein fehlender Decoder ist nur eine mögliche Ursache.",
    "body": """
<h2>So erkennst du das Format der Tonspur</h2>
<p>Öffne die Datei in <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a>. Lies das Feld <em>Format</em> im Abschnitt <em>Audio</em> der gewählten Spur, nicht im Abschnitt Video. MP4 und MKV sind Container und keine Audiocodecs.</p>

<h2>Welchen Ton Windows 11 kennt</h2>
<div class="table" role="region" aria-label="Video ohne Ton" tabindex="0"><table>
<thead><tr><th scope="col">Format</th><th scope="col">Wo es vorkommt</th><th scope="col">Nur Windows 11</th><th scope="col">Mit LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">AAC, MP3, FLAC</th><td>Handys, Internet, Musik</td><td>Ja</td><td>Ja</td></tr>
<tr><th scope="row">Dolby Digital (AC-3)</th><td>TV-Aufnahmen, DVDs, Filme</td><td>Ab 24H2 nicht standardmäßig</td><td>Ja</td></tr>
<tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>MKV- und MP4-Dateien</td><td>Je nach installierten Decodern</td><td>Ja</td></tr>
<tr><th scope="row">DTS, DTS-HD</th><td>Blu-ray-Filme, <code>.mkv</code>-Dateien</td><td>Nein</td><td>Ja</td></tr>
<tr><th scope="row">Dolby TrueHD</th><td>Blu-ray-Filme</td><td>Nein</td><td>Ja</td></tr>
</tbody></table></div>

<h2 id="ac3">Warum bleibt derselbe Film nur auf einem PC stumm?</h2>
<p>Bei einer Neuinstallation ab Windows 11 24H2 kann der AC-3-Decoder fehlen. Beim Upgrade auf 24H2 bleibt ein vorhandener Decoder erhalten. Manche PC-Hersteller installieren ihn auch vor.</p>
<p>Ein Beispiel: Die englische Tonspur ist in AAC kodiert, die deutsche in AC-3. Hörst du die englische Spur, funktionieren die Lautsprecher. Wähle die deutsche Spur und prüfe deren Format, bevor du Einstellungen änderst.</p>

<h2>Die fehlenden Decoder ergänzen</h2>
{install}
<p>Öffne den Film noch einmal in der Medienwiedergabe. Jetzt sollte der Ton da sein.</p>

<h2>Wenn es weiter still bleibt</h2>
<ul>
<li><strong>Wähle eine andere Tonspur.</strong> Filme in mehreren Sprachen haben mehrere: Suche in der Medienwiedergabe die Schaltfläche für Sprachen und Untertitel.</li>
<li><strong>Schließe den Player vollständig</strong> und starte ihn neu. Erst dann sucht er nach neuen Decodern.</li>
<li><strong>Geschützte Filme</strong> von Blu-ray-Discs und Streamingdiensten laufen mit LibreCodec nicht.</li>
</ul>

<h2 id="decoder">Nach der Installation den aktiven Decoder prüfen</h2>
<p>Öffne im Installationsordner von LibreCodec ein Terminal und gib <code>.\\lcctl.exe status</code> ein. Suche unter <strong>AUDIO</strong> nach dem Format der Tonspur. Ein Strich in der Spalte für den Decoder bedeutet, dass das Programm keinen gefunden hat. Ein Eintrag allein garantiert noch keine Wiedergabe.</p>
<p>Mit <code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code> testest du die Datei selbst. Setze deinen eigenen Pfad ein. Lässt sich der Ton dekodieren, starte den Player neu und prüfe Tonspur und App-Lautstärke. Der Formatcheck im Browser erkennt nur das Videoformat, keine Tonspuren.</p>
""",
    "faq": [
        ("Sind AC3 und EAC3 dasselbe?", "Nein. AC3 oder AC-3 steht für Dolby Digital, EAC3, E-AC-3 oder DD+ für Dolby Digital Plus. LibreCodec dekodiert beides. Die Dateiendung verrät nicht, welche Tonspur du ausgewählt hast."),
        ("Kann ich den Ton stattdessen umwandeln?", "Ja. Das kostenlose HandBrake erstellt eine Kopie des Films mit Ton in AAC. Das dauert bei jedem Film seine Zeit."),
        ("Geht es auch mit TV-Aufnahmen?", "Ja. LibreCodec zeigt auch ihre Untertitel, samt Teletext, die Windows weglässt."),
    ],
    "sources": [
        ("Microsoft: in Windows enthaltene Codecs (Englisch)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: AC-3 und Windows 11 24H2", "https://support.microsoft.com/de-de/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("LibreCodec: aktiven Decoder ermitteln (Englisch)", "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"),
    ],
}

JXL = {
    "title": "JXL-Dateien (JPEG XL) unter Windows 11 und 10 öffnen",
    "description": "Ein .jxl-Bild öffnet sich unter Windows nicht? Welche Browser JPEG XL zeigen, wann Microsofts kostenlose Erweiterung reicht und was unter Windows 10 hilft.",
    "nav": "JXL-Bilder öffnen",
    "h1": "JXL-Dateien (JPEG XL) unter Windows 11 und 10 öffnen",
    "answer": "Für ein einzelnes Bild genügt Chrome 155, Firefox 158 oder eine neuere Version: Zieh die Datei einfach hinein. Für Fotos und den Explorer gibt es ab Windows 11 24H2 die kostenlose Erweiterung von Microsoft. Unter Windows 10 und älteren Versionen von Windows 11 lässt sie sich nicht installieren. Dort ergänzt LibreCodec JPEG XL.",
    "check_link": "Prüfe, ob ein Bild JPEG XL, JPEG oder HEIC ist",
    "body": """
<h2>Drei Wege im Vergleich</h2>
<div class="table" role="region" aria-label="JXL-Bilder öffnen" tabindex="0"><table>
<thead><tr><th scope="col">Was du brauchst</th><th scope="col">Chrome oder Firefox</th><th scope="col">Erwei&shy;terung von Microsoft</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Preis</th><td>Kostenlos</td><td>Kostenlos</td><td>Kostenlos</td></tr>
<tr><th scope="row">Windows 11 ab 24H2</th><td>Ja</td><td>Ja</td><td>Ja</td></tr>
<tr><th scope="row">Windows 10 und Windows 11 bis 23H2</th><td>Ja</td><td>Nein</td><td>Ja</td></tr>
<tr><th scope="row">Öffnet Bilder in Fotos</th><td>Nein, im Browser</td><td>Ja</td><td>Ja</td></tr>
<tr><th scope="row">Miniaturen im Explorer</th><td>Nein</td><td>Ja</td><td>Ja</td></tr>
<tr><th scope="row">Ergänzt auch HEIC, HEVC und DTS</th><td>Nein</td><td>Nein</td><td>Ja</td></tr>
<tr><th scope="row">Von einer bekannten Firma signiert</th><td>Ja</td><td>Ja</td><td>Noch nicht</td></tr>
</tbody></table></div>
<p>Edge zeigt JPEG XL noch nicht an. Version 159 lädt die Datei herunter, statt sie zu öffnen.</p>

<h2>Ab Windows 11 24H2 zuerst Microsoft probieren</h2>
<p>Drücke <em>Win + R</em>, gib <code>winver</code> ein und lies die Version ab. Ab 24H2 installierst du die <a href="https://apps.microsoft.com/detail/9mzprth5c0tb">JPEG XL Image Extension</a>. Schließe danach die Fotos-App und öffne sie wieder. Werden deine Bilder angezeigt, brauchst du nichts weiter.</p>

<h2>Unter Windows 10 oder einem älteren Windows 11 hilft LibreCodec</h2>
{install}
<p>Öffne das Bild in Fotos und sieh nach, ob der Explorer eine Miniatur zeigt. Die automatischen Tests laufen unter Windows 11 und Windows Server. Öffnet sich ein Bild unter Windows 10 nicht, <a href="{repo}/issues">sag uns Bescheid</a>.</p>

<h2>Wenn sich das Bild immer noch nicht öffnet</h2>
<ul>
<li><strong>Benenne es nicht in <code>.jpg</code> um.</strong> Der Name ändert sich, das Format darin nicht.</li>
<li><strong>Prüfe, was es ist.</strong> Der <a href="{check}">Formatcheck</a> erkennt JPEG XL im Browser, ohne das Bild hochzuladen.</li>
<li><strong>Melde dich bei Windows ab und wieder an,</strong> wenn direkt nach der Installation die Miniaturen fehlen.</li>
</ul>
""",
    "faq": [
        ("Ist JXL dasselbe wie JPEG?", "Nein. JPEG XL ist ein neueres Format. Ein JPEG lässt sich ohne Verlust in eine JXL-Datei packen, aber Programme, die nur JPEG kennen, können sie nicht lesen."),
        ("Kann ich ein JXL-Bild in JPEG umwandeln?", "Ja. Öffne es in Fotos und nimm <em>Speichern unter</em>. LibreCodec selbst öffnet Dateien nur, es speichert keine."),
        ("Ich habe schon die Erweiterung von Microsoft. Brauche ich LibreCodec?", "Nicht für JPEG XL. Nützlich ist es für das, was der Erweiterung fehlt, etwa HEIC-Fotos, HEVC-Videos und DTS-Ton."),
    ],
    "sources": [
        ("Microsoft Store: JPEG XL Image Extension", "https://apps.microsoft.com/detail/9mzprth5c0tb"),
        ("Chrome for Developers: JPEG XL in Chrome (Englisch)", "https://developer.chrome.com/blog/jpeg-xl-in-chrome"),
        ("Firefox 158: Versionshinweise (Englisch)", "https://www.firefox.com/en-US/firefox/158.0/releasenotes/"),
        ("JPEG XL: Neuigkeiten zu Windows, Chrome und Firefox (Englisch)", "https://jpegxl.com/news/"),
    ],
}

AV1 = {
    "title": "AV1-Videos unter Windows 11 und 10 kostenlos abspielen",
    "description": "Ein AV1-Video läuft unter Windows nicht? Erkenne den Codec, vergleiche Microsofts Erweiterung, VLC und LibreCodec und prüfe, ob deine Grafikkarte AV1 kann.",
    "nav": "AV1-Videos abspielen",
    "h1": "AV1-Videos unter Windows 11 und 10 abspielen",
    "answer": "Öffne das Video zuerst: Manche PCs haben schon einen Decoder für AV1. Fehlt er, ergänzt ihn die kostenlose Erweiterung von Microsoft aus dem Store. VLC bringt seinen eigenen mit. LibreCodec ergänzt AV1 ohne den Store, zusammen mit HEVC und DTS.",
    "check_link": "Prüfe, ob dein MP4- oder MOV-Video AV1 oder HEVC verwendet",
    "body": """
<h2>Ist es wirklich AV1?</h2>
<p>Die Dateiendung verrät es nicht. Eine <code>.mp4</code>-, <code>.mkv</code>- oder <code>.webm</code>-Datei kann AV1, HEVC, VP9 oder H.264 enthalten. Der <a href="{check}">Formatcheck</a> liest MP4 und MOV im Browser. MKV und WebM öffnest du in <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a>: Lies dort das Feld <em>Format</em> im Abschnitt <em>Video</em>.</p>

<h2>Drei Wege im Vergleich</h2>
<div class="table" role="region" aria-label="AV1-Videos abspielen" tabindex="0"><table>
<thead><tr><th scope="col">Was du brauchst</th><th scope="col">Erwei&shy;terung von Microsoft</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Preis</th><td>Kostenlos</td><td>Kostenlos</td><td>Kostenlos</td></tr>
<tr><th scope="row">Läuft in Medien&shy;wiedergabe und Fotos</th><td>Ja</td><td>Nein, in VLC</td><td>Ja</td></tr>
<tr><th scope="row">Miniaturen im Explorer</th><td>Ja</td><td>Nein</td><td>Ja</td></tr>
<tr><th scope="row">Installation ohne Microsoft Store</th><td>Nein</td><td>Ja</td><td>Ja</td></tr>
<tr><th scope="row">HEVC, DTS, ProRes und anderes</th><td>Nein</td><td>Ja, in VLC</td><td>Ja</td></tr>
<tr><th scope="row">Von einer bekannten Firma signiert</th><td>Ja</td><td>Ja</td><td>Noch nicht</td></tr>
</tbody></table></div>
<p>Fehlt dir nur AV1, fang mit der <a href="https://apps.microsoft.com/detail/9mvzqvxjbq9v">AV1 Video Extension</a> an. Für ein einzelnes Video reicht <a href="https://www.videolan.org/vlc/">VLC</a>.</p>

<h2>AV1 mit LibreCodec in Windows ergänzen</h2>
{install}
<p>Schließe die Medienwiedergabe und öffne das Video noch einmal.</p>

<h2 id="graphics-card">Welche Grafikkarten AV1 decodieren</h2>
<p>Mit einer davon läuft das Video, ohne den Prozessor zu belasten:</p>
<ul>
<li><strong>Intel:</strong> die Grafik der Core-Prozessoren ab der 11. Generation und Arc-Karten.</li>
<li><strong>NVIDIA:</strong> GeForce RTX ab der Serie 30.</li>
<li><strong>AMD:</strong> Radeon RX ab der Serie 6000, außer RX 6400 und RX 6500 XT.</li>
</ul>
<p>LibreCodec zeigt dir auch, was dein PC kann. Öffne in seinem Installationsordner ein Terminal, gib <code>.\\lcctl.exe status</code> ein und suche unter <strong>GPU DECODING</strong> nach <code>av1</code>.</p>

<h2>Wenn das Video ruckelt</h2>
<p>Ohne passende Karte übernimmt der Prozessor. 4K mit 60 Bildern pro Sekunde kann für einen älteren zu viel sein: Nimm dann eine Fassung in 1080p. Passt die Karte, aktualisiere zuerst ihren Treiber.</p>
""",
    "faq": [
        ("Sind AV1 und AVIF dasselbe?", "Sie sind verwandt. AV1 komprimiert Videos, AVIF ist ein Bildformat mit demselben Verfahren. LibreCodec öffnet beides."),
        ("Hilft LibreCodec auch bei AV1 auf Webseiten?", "In Firefox ja: Beherrscht deine Grafikkarte AV1, übernimmt sie die Arbeit statt des Prozessors. Chrome hat einen eigenen Decoder."),
        ("Kann ich das Video stattdessen umwandeln?", "Ja. Das kostenlose HandBrake macht daraus H.264. Das dauert, und ein wenig Qualität geht verloren."),
    ],
    "sources": [
        ("Microsoft: in Windows enthaltene Codecs (Englisch)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: weitere Codecs aus dem Store (Englisch)", "https://support.microsoft.com/en-us/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("Intel: AV1 ab der 11. Generation (Englisch)", "https://www.intel.com/content/www/us/en/support/articles/000092831/graphics.html"),
        ("NVIDIA: AV1 auf GeForce RTX 30 (Englisch)", "https://www.nvidia.com/en-us/geforce/news/rtx-30-series-av1-decoding/"),
        ("AMD: Radeon RX 6500 XT, ohne AV1-Decodierung (Englisch)", "https://www.amd.com/en/products/graphics/desktops/radeon/6000-series/amd-radeon-rx-6500-xt.html"),
    ],
}


# The file format checker runs locally in the browser.
CHECK = {
    "title": "Format von Fotos und Videos erkennen: HEIC, HEVC oder H.264?",
    "description": "Nutzt dein MP4- oder MOV-Video AV1, HEVC oder H.264? Unterscheide auch JPEG XL von JPEG, HEIC und AVIF. Die Prüfung läuft im Browser, ohne Upload.",
    "nav": "Dateiformat erkennen",
    "h1": "HEIC oder JPEG? HEVC oder H.264?",
    "link": "Format eines Fotos oder Videos prüfen",
    "lead": "Wähle ein Foto oder Video aus. Dein Browser prüft die Kopfdaten der Datei, statt sich auf den Namen oder die Endung zu verlassen.",
    "select": "Datei auswählen",
    "drop": "oder hier ablegen",
    "private": "Die Datei bleibt auf deinem Gerät. Kein Upload, keine Installation.",
    "noscript": "Die Dateiprüfung benötigt JavaScript in einem aktuellen Browser. Beispiel und Anleitungen sind auch ohne JavaScript lesbar.",
    "demo": "Beispiel",
    "actual": "Deine Datei",
    "reset": "Zurücksetzen",
    "examples": "Beispiel ansehen",
    "codec": "Kodierung",
    "tag": "Kennung",
    "photo": "Bilder",
    "video": "Videos",
    "busy": "Kopfdaten werden gelesen…",
    "unknown": "Format nicht erkannt",
    "unreadable": "Lesen nicht möglich",
    "single": "Nur eine Datei auswählen",
    "advice": {
        "av1": "Die erste Videospur nutzt AV1. Die Kennung lautet av01 mit einer Null. Die ähnlich aussehende Kennung avc1 steht für H.264.",
        "jxl": "Das Bild hat das Format JPEG XL. Wenn du die Endung von .jxl in .jpg änderst, wird das Bild dadurch nicht in JPEG umgewandelt.",
        "heic": "Dieses HEIF-Bild verwendet HEVC. Wenn die Windows-Fotoanzeige es nicht öffnen kann, prüfe die Unterstützung für beide Formate.",
        "avif": "AVIF nutzt AV1, nicht HEVC. Öffne das Foto zuerst in einem aktuellen Browser, bevor du einen Codec installierst.",
        "heif": "Die Kennung steht für einen HEIF-Container. Wie das Bild komprimiert wurde, lässt sich daraus nicht ablesen.",
        "image": "Für dieses Format brauchst du kein HEVC. Falls das Bild nicht angezeigt wird, probiere einen anderen Bildbetrachter oder kopiere das Original neu.",
        "hevc": "Die erste Videospur verwendet HEVC, auch H.265 genannt. Bleibt das Bild aus, vergleiche die Möglichkeiten unter Windows.",
        "video": "Die erste Videospur verwendet einen anderen Codec als HEVC. Wenn du ein Bild siehst, aber nichts hörst, prüfe die Tonspur.",
        "container": "Der Container wurde erkannt, aber kein Videocodec. Die Datei enthält möglicherweise nur Audio.",
        "unknown": "Die Kopfdaten sind nicht eindeutig oder das Format wird nicht unterstützt. Die Datei muss deshalb nicht beschädigt sein.",
        "unreadable": "Prüfe, ob die Datei auf diesem Gerät verfügbar ist, und wähle sie erneut aus.",
        "single": "Um mehrere Dateien zu vergleichen, wähle sie nacheinander aus."
    },
    "faq": [
        [
            "Was wird gelesen?",
            "Die Seite liest in kleinen Abschnitten höchstens 8 KiB und sucht nach Bildsignaturen und Formatkennungen. Die Datei wird weder abgespielt noch verändert oder gespeichert."
        ],
        [
            "Warum reicht die Dateiendung nicht aus?",
            "Ein iPhone-Foto kann bei der Übertragung in JPEG umgewandelt werden. MP4 und MOV sind Container. Darin können HEVC, H.264 oder andere Codecs stecken. Geprüft wird die Kopie, die dein Browser erhält."
        ],
        [
            "Weiß ich danach, ob sich die Datei öffnen lässt?",
            "Nein. Bei Videos wird nur die erste Beschreibung der ersten Videospur gelesen. Ton, installierte Codecs und der Zustand der Datei werden nicht geprüft. MKV und WebM werden nicht unterstützt."
        ]
    ]
}

WORKSHOP = {
    "index": "Anleitungen nach Dateityp",
    "version": "Ab LibreCodec 0.16.0",
    "how": "Auf dem eigenen PC ausprobieren",
    "gallery": "Testbilder von LibreCodec",
    "pair": [
        "Vorher: Symbole für die Dateien von Canon und Fujifilm",
        "Nachher: Vorschaubilder im selben Ordner"
    ],
    "articles": {
        "raw": {
            "slug": "raw-fotos-oeffnen-windows-11",
            "nav": "RAW-Fotos",
            "title": "RAW-Fotos unter Windows 11 in der Fotos-App öffnen",
            "description": "RAW-Dateien von Canon, Nikon, Sony und Fujifilm in der Fotos-App ansehen. So prüfen Sie die Originaldatei und erkennen, wann Sie einen RAW-Konverter brauchen.",
            "answer": "Sie müssen ein RAW-Foto zum Ansehen nicht umwandeln. Die Fotos-App kann das fertige Bild anzeigen, das die Kamera in der Datei abgelegt hat. Dabei werden die Sensordaten nicht neu entwickelt.",
            "steps": [
                "Kopieren Sie eine Originaldatei wie CR3, NEF, ARW, RAF, ORF oder RW2 auf den PC. Bewahren Sie Begleitdateien auf.",
                "Klicken Sie mit der rechten Maustaste auf das Foto und wählen Sie Öffnen mit → Fotos. Wenn es sich öffnet, müssen Sie nichts ändern.",
                "Erkennt die App das Format nicht, installieren Sie LibreCodec, schließen Sie Fotos und öffnen Sie dieselbe Aufnahme erneut. Die RAW-Erweiterung von Microsoft hat bei unterstützten Formaten Vorrang."
            ],
            "question": "Warum sehen die Farben im Bildbearbeitungsprogramm anders aus?",
            "reply": "Das Vorschaubild nutzt die Einstellungen der Kamera. Ein RAW-Konverter kann ein anderes Profil verwenden. Ändern Sie Belichtung und Weißabgleich am Original.",
            "caption": "Im Test öffnet die Fotos-App eine CR3-Datei aus einer Canon EOS R3.",
            "alt": "Die Fotos-App zeigt einen grauen Roboter in der Aufnahme Canon EOS R3.cr3."
        },
        "proraw": {
            "slug": "apple-proraw-dng-windows-oeffnen",
            "nav": "Apple ProRAW",
            "title": "Apple ProRAW und DNG vom iPhone unter Windows 11 öffnen",
            "description": "Das iPhone-Foto lässt sich am PC nicht öffnen? Übertragen Sie das DNG-Original und prüfen Sie, welche Rolle JPEG XL bei neueren DNG-Dateien spielt.",
            "answer": "Apple ProRAW hat die Endung .dng. Nicht jedes DNG ist aber ProRAW. Einige iPhones speichern JPEG XL in einer DNG-Datei der Version 1.7. Ältere Programme können damit überfordert sein.",
            "steps": [
                "Übertragen Sie das unbearbeitete Original vom iPhone oder aus iCloud. Warten Sie, bis die Datei vollständig heruntergeladen ist.",
                "Wählen Sie im Explorer Ansicht → Anzeigen → Dateinamenerweiterungen. Bei .jpg oder .heic brauchen Sie das Original. Umbenennen hilft nicht.",
                "Öffnen Sie das DNG nach der Installation von LibreCodec in Fotos. Funktionieren nur ältere Dateien, prüfen Sie das neue Original in einem ProRAW-Editor."
            ],
            "question": "Erkenne ich ProRAW am Vorschaubild?",
            "reply": "Nein. Auch andere Telefone speichern DNG. Prüfen Sie das Format auf dem iPhone in Fotos. Zum Bearbeiten brauchen Sie ein Programm für ProRAW.",
            "caption": "Im Testordner liegen ein DNG vom iPhone 12 Pro, eines vom Nexus 5X und eine separate DNG-1.7-Testdatei.",
            "alt": "In der mittleren Reihe sind die Landschaft vom iPhone und die Tastatur vom Nexus als DNG zu sehen."
        },
        "camera": {
            "slug": "cr3-nef-arw-miniaturansichten-explorer",
            "nav": "RAW-Miniaturen",
            "title": "CR3-, NEF- und ARW-Miniaturansichten im Windows-11-Explorer",
            "description": "Nur Symbole für Fotos von Canon, Nikon oder Sony? Ein JPEG hilft, eine Explorer-Einstellung von einem RAW-Problem zu unterscheiden.",
            "answer": "Legen Sie ein JPEG und eine RAW-Datei im selben lokalen Ordner ab. Fehlen beide Miniaturen, prüfen Sie zuerst die Ansicht. Fehlt nur das RAW-Foto, prüfen Sie die Kameraunterstützung.",
            "steps": [
                "Wählen Sie Ansicht → Große Symbole. Das Vorschaufenster ist davon unabhängig.",
                "Deaktivieren Sie in den Ordneroptionen unter Ansicht die Option Immer Symbole statt Miniaturansichten anzeigen. Laden Sie Cloud-Dateien vollständig herunter.",
                "Öffnen Sie die CR3-, NEF- oder ARW-Datei in Fotos. Öffnen Sie den Ordner nach der Installation von LibreCodec erneut und vergleichen Sie die Ansichten."
            ],
            "question": "Warum betrifft das nur eine Kamera?",
            "reply": "Trotz gleicher Endung können die Bilddaten je nach Modell abweichen. Vergleichen Sie zwei Originale und notieren Sie Modell und Aufnahmemodus. Löschen Sie keine Fotos.",
            "caption": "Derselbe Ordner vor und nach dem Test. Die Bilder von Canon und Fujifilm kommen hinzu, das iPhone-DNG hatte bereits eine Miniatur. Zum Vergrößern ein Bild auswählen."
        },
        "office": {
            "slug": "word-excel-powerpoint-miniaturen-ohne-office",
            "nav": "Office-Miniaturen",
            "title": "Miniaturansichten für Word, Excel und PowerPoint ohne Office",
            "description": "DOCX, XLSX und PPTX im Explorer von Windows 11 ohne Office erkennen. Warum einige Dokumente trotz großer Symbole keine Vorschau zeigen.",
            "answer": "LibreCodec kann den Dokumentanfang statt eines allgemeinen Symbols anzeigen. Um eine Datei im Ordner zu erkennen, brauchen Sie weder Word noch Excel oder PowerPoint.",
            "steps": [
                "Legen Sie eine lokale DOCX-, XLSX- oder PPTX-Datei ohne Kennwort neben ein Foto mit Miniaturansicht.",
                "Wählen Sie im Explorer Extragroße Symbole. Achten Sie auf die erste Seite, die ersten Zellen oder die erste Folie, nicht auf das Vorschaufenster.",
                "Fehlt das Bild, vergleichen Sie ein zweites Dokument desselben Typs. Beschädigte oder kennwortgeschützte Dateien können ohne Miniatur bleiben."
            ],
            "question": "Kann ich alle Seiten lesen und bearbeiten?",
            "reply": "Nein. Die Miniatur hilft bei der Auswahl. Prüfen Sie Formeln, Layout und weitere Seiten in einem geeigneten Programm.",
            "caption": "Die Zellen A1:D4 der Testdatei im Original, keine Bildschirmaufnahme. An den ersten Zeilen lässt sich die Tabelle erkennen."
        },
        "cad": {
            "slug": "cad-3d-miniaturen-step-stl-3mf",
            "nav": "CAD und 3D",
            "title": "CAD- und 3D-Miniaturen für STEP, STL und 3MF im Explorer",
            "description": "Bauteile und Baugruppen unter Windows 11 erkennen. Wann LibreCodec das Modell berechnet und wann das CAD-Programm eine Vorschau speichern muss.",
            "answer": "Bei STEP und STL lässt sich eine Ansicht aus der Geometrie erzeugen. Manche programmeigenen Formate wie FCStd von FreeCAD benötigen dagegen ein eingebettetes Bild.",
            "steps": [
                "Laden Sie das Modell und verknüpfte Bauteile herunter. Vergleichen Sie im Explorer mit extragroßen Symbolen eine .step oder .stp mit einer .stl oder .3mf.",
                "Hat nur die exportierte Datei eine Miniatur, prüfen Sie die Einstellung zum Speichern einer Vorschau im CAD-Programm.",
                "Aktivieren Sie das Speichern von Miniaturen in FreeCAD. Speichern Sie eine Kopie, aktualisieren Sie den Ordner und vergleichen Sie die Dateien."
            ],
            "question": "Zeigt mir die Miniatur, ob das Teil druckbar ist?",
            "reply": "Nein. Prüfen Sie Einheiten, Maße, Wände und Netz im CAD-Programm oder Slicer. Eingebettete Bilder können veraltet sein.",
            "caption": "Eingebettete Bilder von Bauteilen und Baugruppen aus dem Test, keine gerenderten STEP-Dateien.",
            "alt": "Miniaturen mechanischer Teile, darunter ein Hebel und ein Gehäuse."
        },
        "midi": {
            "slug": "midi-kar-karaoke-windows-abspielen",
            "nav": "MIDI und Karaoke",
            "title": "MIDI und KAR mit Karaoke-Text unter Windows 11 abspielen",
            "description": "MID, MIDI, RMI und KAR in der Medienwiedergabe öffnen. Warum bei manchen Liedern der Text mitläuft und bei anderen nur die Musik zu hören ist.",
            "answer": "Eine MIDI-Datei enthält Noten und Anweisungen, keine Gesangsaufnahme. LibreCodec nutzt die Instrumente von Windows und zeigt den Text an, wenn er mit Zeitangaben hinterlegt ist.",
            "steps": [
                "Kopieren Sie eine .mid-, .midi-, .rmi- oder .kar-Datei auf den PC. Wählen Sie Öffnen mit → Medienwiedergabe.",
                "Testen Sie Karaoke mit einer KAR-Datei mit synchronem Text. Achten Sie auf die hervorgehobene und die folgende Zeile.",
                "Springen Sie zu einer anderen Strophe. Hören Sie nur Musik, vergleichen Sie das Stück mit einer KAR-Datei, die sicher Text enthält."
            ],
            "question": "Funktioniert das auch mit einem MP3-Lied?",
            "reply": "Nein. Gelesen werden Textereignisse in MIDI-Dateien. Die Funktion schreibt keinen Gesang mit und entfernt keine Stimmen.",
            "caption": "Beim Testlied Fra Martino ist die aktuelle Zeile hervorgehoben, die nächsten bleiben sichtbar.",
            "alt": "„Fra Martino“ erscheint gelb über „campanaro“ in der Medienwiedergabe."
        },
        "av2": {
            "slug": "av2-video-windows-11-abspielen",
            "nav": "AV2-Video",
            "title": "AV2-Videos unter Windows 11 abspielen: Unterschied zu AV1",
            "description": "Videocodec in MP4, MKV oder WebM prüfen, AV2 mit LibreCodec abspielen und ruckelnde Wiedergabe bei 10 Bit oder hoher Auflösung eingrenzen.",
            "answer": "AV2 ist ein anderer Codec als AV1. Die Endung .mp4 verrät den Container, nicht den Videocodec. LibreCodec dekodiert AV2 mit dav2d auf der CPU.",
            "steps": [
                "Öffnen Sie die Datei in MediaInfo. Prüfen Sie unter Video, ob AV2 angegeben ist. Notieren Sie Auflösung, Bildrate und Farbtiefe.",
                "Öffnen Sie nach der Installation von LibreCodec eine lokale Kopie in der Medienwiedergabe. Neben MP4, MKV und WebM gibt es IVF, OBU und .av2.",
                "Ruckelt das Bild, vergleichen Sie ein kleineres AV2-Video und beobachten Sie die CPU-Last. Hohe Auflösungen und 10 Bit können mehr Zeit pro Bild erfordern."
            ],
            "question": "Reicht die AV1-Erweiterung auch für AV2?",
            "reply": "Nein, Sie brauchen einen AV2-Decoder. Läuft das Bild flüssig, aber ohne Ton, prüfen Sie die Audiospur getrennt.",
            "caption": "Testdatei des Projekts: Der Container ist MP4, der Videostream AV2. Die 30 Bilder messen nicht die Leistung Ihres PCs."
        }
    }
}
