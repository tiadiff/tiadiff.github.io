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
    },
}

COMMON = {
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
<ol class="steps">
  <li><strong>Lade das ZIP herunter</strong> und wähle <em>Alle extrahieren</em>.</li>
  <li><strong>Starte <code>install.cmd</code></strong> im neuen Ordner und erlaube die Änderungen.</li>
  <li><strong>Schließe die Apps</strong>, die die neuen Formate nutzen sollen, und öffne sie wieder.</li>
</ol>
<div class="note">
  <p><strong>Windows warnt dich,</strong> weil LibreCodec noch nicht signiert ist. Wähle <em>Weitere Informationen</em> und dann <em>Trotzdem ausführen</em>.</p>
  <p>Ist <em>Smart App Control</em> eingeschaltet, blockiert es LibreCodec. Lass diesen Schutz an und nimm einen der anderen Wege.</p>
</div>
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
    "formats_title": "Was es öffnet",
    "formats": [
        ("Video", "HEVC (H.265) und AV1, auch in HDR, VVC, VP9, MPEG-2, VC-1, H.264 mit 10 Bit"),
        ("Aus Kamera und Schnitt", "ProRes, DNxHD und DNxHR, CineForm, HEVC und H.264 in 4:2:2, MXF-Dateien"),
        ("Fotos und Bilder", "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG und mehr, mit Miniaturen im Explorer"),
        ("Ton", "Dolby Digital, TrueHD, DTS und DTS-HD, Opus und AAC mit vielen Kanälen, Monkey's Audio, DSD"),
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
    "description": "Windows 11 meldet ein nicht unterstütztes Format, 0xC00D5212? Warum HEVC-Videos nicht laufen und drei Wege, sie zu öffnen. Zwei davon sind kostenlos.",
    "nav": "HEVC-Videos abspielen",
    "h1": "HEVC-Videos (H.265) unter Windows 11 abspielen",
    "answer": "Windows hat keinen Decoder für HEVC, das Format, in dem iPhones, Drohnen und Actionkameras in 4K aufnehmen. Du kannst die Erweiterung von Microsoft für etwa einen Euro kaufen, einen Player mit eigenen Codecs wie VLC nehmen oder LibreCodec installieren. Das ist kostenlos und bringt HEVC in Windows selbst.",
    "body": """
<h2>Was die Meldung bedeutet</h2>
<p>Die Medienwiedergabe meldet, dass das Element in einem nicht unterstützten Format codiert ist, mit dem Code <code>0xC00D5212</code>. Fotos verlangt eine Erweiterung. Deine Datei ist fast sicher in Ordnung: Windows hat sie geöffnet, hat aber keinen Decoder für das Video darin.</p>
<p>Der Code <code>0xC00D36C4</code> ist etwas anderes. Windows hat die Art der Datei gar nicht erkannt. Auch da hilft LibreCodec, wenn es eine der <a href="{home}#formats">rund 280 Dateiarten ist, die es kennt</a>. Sonst ist der Download vielleicht unvollständig.</p>

<h2>Drei Wege im Vergleich</h2>
<div class="table"><table>
<thead><tr><th></th><th>Erwei&shy;terung von Microsoft</th><th>VLC</th><th>LibreCodec</th></tr></thead>
<tbody>
<tr><th>Preis</th><td>Etwa 1 Euro</td><td>Kostenlos</td><td>Kostenlos</td></tr>
<tr><th>Läuft in Medien&shy;wiedergabe und Fotos</th><td>Ja</td><td>Nein, in VLC</td><td>Ja</td></tr>
<tr><th>Öffnet iPhone-Fotos in Fotos</th><td>Ja, mit der kosten&shy;losen HEIF-Erwei&shy;terung</td><td>Nein</td><td>Ja</td></tr>
<tr><th>Miniaturen im Explorer</th><td>Ja</td><td>Nein</td><td>Ja</td></tr>
<tr><th>HEVC auf Webseiten in Edge</th><td>Ja</td><td>Nein</td><td>Nein</td></tr>
<tr><th>DTS-Ton, ProRes und anderes</th><td>Nein</td><td>Ja, in VLC</td><td>Ja</td></tr>
<tr><th>Von einer bekannten Firma signiert</th><td>Ja</td><td>Ja</td><td>Noch nicht</td></tr>
</tbody></table></div>
<p><strong>Für ein einzelnes Video, jetzt gleich,</strong> ist VLC am schnellsten. <strong>Für alle Videos und Fotos vom Handy</strong> ist ein Decoder in Windows bequemer, denn jede App kann ihn nutzen.</p>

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
        ("Microsoft: in Windows enthaltene Codecs (Englisch)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: Fotos kann diesen Dateityp nicht anzeigen (Englisch)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: HEIF- und HEVC-Medien auf Apple-Geräten", "https://support.apple.com/de-de/116944"),
    ],
}

HEIC = {
    "title": "HEIC-Fotos unter Windows 11 und 10 kostenlos öffnen",
    "description": "iPhone-Fotos lassen sich am PC nicht öffnen? Warum Windows eine Erweiterung verlangt, wie HEIC kostenlos aufgeht und wie das iPhone JPEG-Fotos liefert.",
    "nav": "HEIC-Fotos öffnen",
    "h1": "HEIC-Fotos unter Windows 11 und 10 öffnen",
    "answer": "HEIC ist das Format, in dem iPhones Fotos speichern. Das Bild darin ist mit HEVC komprimiert, deshalb braucht Fotos zwei Teile: die kostenlosen HEIF-Bilderweiterungen von Microsoft und einen Decoder für HEVC, den Microsoft für etwa einen Euro verkauft. LibreCodec ersetzt den bezahlten Teil kostenlos und kommt auch ohne den anderen aus.",
    "body": """
<h2>Probier es zuerst einfach</h2>
<p>Doppelklicke auf ein Foto. Manche PCs haben schon beide Teile, weil der Hersteller sie mitliefert. Verlangt Fotos eine Erweiterung oder zeigt es einen Fehler, lies weiter.</p>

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
    "title": "Video ohne Ton unter Windows 11: DTS, Dolby Digital und TrueHD",
    "description": "Das Bild läuft, aber der Ton fehlt? Windows 11 hat keinen Decoder für DTS und TrueHD und seit Version 24H2 auch keinen für Dolby Digital. So hilfst du dir kostenlos.",
    "nav": "Video ohne Ton",
    "h1": "Das Video läuft unter Windows 11, aber ohne Ton",
    "answer": "Der Ton vieler Filme liegt in DTS, Dolby TrueHD oder Dolby Digital (AC-3) vor. Für die ersten beiden hat Windows keinen Decoder, und seit Version 24H2 von Windows 11 fehlt auch der für Dolby Digital. LibreCodec ergänzt alle drei kostenlos. Ein Player mit eigenen Codecs wie VLC spielt sie ebenfalls ab.",
    "body": """
<h2>Stelle sicher, dass es am Codec liegt</h2>
<p>Spiele ein anderes Video oder Musik ab. Ist auch das stumm, schau nach der Lautstärke und dem Ausgabegerät. Ist nur diese Datei stumm, fehlt ein Decoder. Welcher, zeigt das kostenlose Programm MediaInfo: Sieh im Abschnitt <em>Audio</em> unter <em>Format</em> nach.</p>

<h2>Welchen Ton Windows 11 kennt</h2>
<div class="table"><table>
<thead><tr><th>Format</th><th>Wo es vorkommt</th><th>Nur Windows 11</th><th>Mit LibreCodec</th></tr></thead>
<tbody>
<tr><th>AAC, MP3, FLAC</th><td>Handys, Internet, Musik</td><td>Ja</td><td>Ja</td></tr>
<tr><th>Dolby Digital (AC-3)</th><td>TV-Aufnahmen, DVDs, Filme</td><td>Seit 24H2 nicht enthalten</td><td>Ja</td></tr>
<tr><th>DTS, DTS-HD</th><td>Blu-ray-Filme, <code>.mkv</code>-Dateien</td><td>Nein</td><td>Ja</td></tr>
<tr><th>Dolby TrueHD</th><td>Blu-ray-Filme</td><td>Nein</td><td>Ja</td></tr>
</tbody></table></div>
<p>Laut Microsoft liefern viele PC-Hersteller den Decoder für Dolby Digital selbst mit. Deshalb kann ein Film auf einem PC Ton haben und auf einem anderen mit demselben Windows stumm sein.</p>

<h2>Die fehlenden Decoder ergänzen</h2>
{install}
<p>Öffne den Film noch einmal in der Medienwiedergabe. Jetzt sollte der Ton da sein.</p>

<h2>Wenn es weiter still bleibt</h2>
<ul>
<li><strong>Wähle eine andere Tonspur.</strong> Filme in mehreren Sprachen haben mehrere: Suche in der Medienwiedergabe die Schaltfläche für Sprachen und Untertitel.</li>
<li><strong>Schließe den Player vollständig</strong> und starte ihn neu. Erst dann sucht er nach neuen Decodern.</li>
<li><strong>Geschützte Filme</strong> von Blu-ray-Discs und Streamingdiensten laufen mit LibreCodec nicht.</li>
</ul>
""",
    "faq": [
        ("Warum ging es, bevor ich Windows neu installiert habe?", "PCs, die auf Version 24H2 aktualisiert wurden, behalten den Decoder für Dolby Digital meist. Eine neue Installation hat ihn nicht."),
        ("Kann ich den Ton stattdessen umwandeln?", "Ja. Das kostenlose HandBrake erstellt eine Kopie des Films mit Ton in AAC. Das dauert bei jedem Film seine Zeit."),
        ("Geht es auch mit TV-Aufnahmen?", "Ja. LibreCodec zeigt auch ihre Untertitel, samt Teletext, die Windows weglässt."),
    ],
    "sources": [
        ("Microsoft: in Windows enthaltene Codecs (Englisch)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
    ],
}


# The file format checker runs locally in the browser.
CHECK = {
    "title": "Format von Fotos und Videos erkennen: HEIC, HEVC oder H.264?",
    "description": "Ist das Foto eine HEIC-, JPEG- oder AVIF-Datei? Verwendet ein MP4- oder MOV-Video HEVC oder H.264? Die Prüfung läuft im Browser, ohne Upload.",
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
