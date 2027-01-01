"""LibreCodec · Nederlands."""

LANGUAGE = {
    "code": "nl",
    "html": "nl",
    "og": "nl_NL",
    "name": "Nederlands",
    "hint": "Deze pagina is ook beschikbaar in het Nederlands.",
    "slugs": {
        "home": "",
        "check": "bestandsformaat-controleren",
        "hevc": "hevc-windows-11",
        "heic": "heic-openen-windows-11",
        "sound": "mkv-geen-geluid-dts-dolby",
        "jxl": "jxl-openen-windows-11",
        "av1": "av1-windows-11",
    }
}

COMMON = {
    "navigation": "Kruimelpad",
    "skip": "Naar de inhoud",
    "guides": "Handleidingen",
    "source": "Broncode",
    "languages": "Taal",
    "download": "LibreCodec downloaden",
    "download_short": "Downloaden",
    "download_note": "Gratis ZIP-bestand van {size} MB voor de 64-bits versie van Windows 11 en 10",
    "version": "Versie {version}",
    "copy": "Kopiëren",
    "copied": "Gekopieerd",
    "short_answer": "Kort antwoord",
    "questions": "Veelgestelde vragen",
    "more_guides": "Andere handleidingen",
    "checked": "Gecontroleerd op {date}",
    "sources": "Bronnen",
    "footer_licence": "Open source onder de MIT-licentie. Meegeleverde programma’s zoals FFmpeg, dav1d en libjxl hebben elk hun eigen licentie.",
    "footer_patents": "Op sommige formaten, vooral HEVC, rusten in bepaalde landen octrooien. LibreCodec levert geen octrooilicenties. Ga na of je die nodig hebt voordat je het in een product opneemt.",
    "footer_trademark": "LibreCodec is niet verbonden aan Microsoft, Apple of de rechthebbenden van de formaten. De namen geven alleen aan waarmee het werkt.",
    "footer_problem": "Een probleem met een bestand melden",
    "footer_projects": "Andere programma’s van tiadiff"
}

INSTALL = """
<div class="note"><p>LibreCodec is niet digitaal ondertekend. <a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.md#installation">Controleer de herkomst van het pakket</a> voordat je het installatieprogramma start. Laat je beveiliging ingeschakeld als Windows het blokkeert.</p></div>
<ol class="steps">
  <li><strong>Download het ZIP-bestand</strong> en kies <em>Alles uitpakken</em>.</li>
  <li><strong>Start <code>install.cmd</code></strong> in de nieuwe map en geef toestemming voor de wijzigingen nadat je de bron hebt gecontroleerd.</li>
  <li><strong>Sluit de apps en open ze opnieuw</strong> om de nieuwe formaten te gebruiken.</li>
</ol>
"""

HOME = {
    "title": "LibreCodec: gratis HEVC-, HEIC- en AV1-codecs voor Windows 11 en 10",
    "description": "Open HEIC-foto’s, HEVC- en AV1-video’s en films met DTS-geluid in je vertrouwde Windows-apps. Gratis, open source en met automatische updates.",
    "h1": "HEVC, HEIC en AV1 in je vertrouwde Windows-apps",
    "lead": "LibreCodec voegt ontbrekende decoders toe aan Windows. Met Mediaspeler, Foto’s en Verkenner open je dan ook iPhone-foto’s, 4K-video’s en films die eerst geen geluid hadden. Het programma is gratis, de broncode is openbaar en updates gaan automatisch.",
    "demo_label": "Dezelfde bestanden voor en na de installatie",
    "demo_alone": "Alleen Windows",
    "demo_with": "Met LibreCodec",
    "demo": [
        [
            "IMG_4021.HEIC",
            "HEIC-foto",
            "Extensie nodig",
            "Wordt geopend"
        ],
        [
            "drone-4k.mp4",
            "HEVC-video",
            "Codec ontbreekt",
            "Speelt af"
        ],
        [
            "film.mkv",
            "DTS-geluid",
            "Geen geluid",
            "Met geluid"
        ],
        [
            "A001_C003.mov",
            "Apple ProRes",
            "Codec ontbreekt",
            "Speelt af"
        ],
        [
            "poster.jxl",
            "JPEG XL",
            "Extensie nodig",
            "Wordt geopend"
        ],
        [
            "tv.ts",
            "Tv-opname",
            "Geen ondertitels",
            "Met ondertitels"
        ]
    ],
    "demo_note": "Voorbeeld op een pc zonder extra codecs. Sommige fabrikanten leveren er al een paar mee.",
    "proof_title": "Hoeveel bestanden spelen af?",
    "proof_text": "De ontwikkelaars van FFmpeg verzamelen zeldzame en lastig af te spelen bestanden. De afspeeltechniek van Mediaspeler in Windows 11 is getest met 3.912 video- en audiobestanden uit die collectie.",
    "proof_alone": "Alleen Windows",
    "proof_with": "Met LibreCodec 0.15.0",
    "proof_note": "Bij alledaagse bestanden doet Windows het op zichzelf veel beter. <a href=\"{repo}/blob/main/CHANGELOG.md\">Zo is er gemeten</a>.",
    "sound_link": "Controleer een geluidsspoor dat je niet hoort",
    "formats_title": "Ondersteunde formaten",
    "formats": [
        [
            "Video",
            "HEVC (H.265) en AV1, ook in HDR, VVC, VP9, MPEG-2, VC-1 en 10-bits H.264"
        ],
        [
            "Camera en montage",
            "ProRes, DNxHD en DNxHR, CineForm, HEVC en H.264 met 4:2:2, MXF-bestanden"
        ],
        [
            "Foto’s en afbeeldingen",
            "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG en meer, met miniaturen in Verkenner"
        ],
        [
            "Geluid",
            "Dolby Digital (AC-3), Dolby Digital Plus (E-AC-3), TrueHD, DTS en DTS-HD, meerkanaals Opus en AAC, Monkey’s Audio en DSD"
        ],
        [
            "Ondertiteling",
            "Teletekst en DVB uit tv-opnamen, ondertitels van Blu-ray en dvd, WebVTT"
        ],
        [
            "Onvolledige en oudere bestanden",
            "Onderbroken opnamen van OBS Studio, RealMedia, Flash-video en ongeveer 280 bestandssoorten die Windows niet herkent"
        ]
    ],
    "install_title": "LibreCodec installeren",
    "install_other_title": "Of met één opdracht",
    "install_other": "Deze PowerShell-opdracht downloadt de nieuwste versie, controleert die en installeert het programma:",
    "install_remove": "Zoek voor het verwijderen in <em>Instellingen → Apps</em> naar <strong>HEVC, HEIC, &amp; More LibreCodec</strong>.",
    "limits_title": "Wat je vooraf moet weten",
    "updates_title": "Automatisch bijwerken",
    "updates": "Windows zoekt één keer per dag op GitHub naar een stabiele versie. Na controle wordt die op de achtergrond geïnstalleerd. Bij een verbinding met datalimiet wacht het programma. Je kunt dit uitschakelen. Versies van vóór 0.15.0 moet je één keer handmatig bijwerken.",
    "limits": [
        "<strong>Edge</strong> speelt HEVC op websites alleen met de extensie van Microsoft. Chrome en Opera hebben een eigen decoder. Firefox kan LibreCodec gebruiken als de grafische kaart HEVC ondersteunt.",
        "<strong>Beveiligde films</strong> van Blu-ray of streamingdiensten worden niet ondersteund.",
        "<strong>Pc’s met Snapdragon</strong> worden niet ondersteund. Een processor van Intel of AMD is nodig.",
        "<strong>Het programma opent bestanden,</strong> het zet ze niet om.",
        "<strong>Voor één film</strong> is VLC misschien voldoende. Dat is ook gratis en heeft eigen codecs."
    ],
    "faq": [
        [
            "Is LibreCodec echt gratis?",
            "Ja. De broncode is openbaar onder de MIT-licentie. Er zijn geen advertenties, accounts of betaalde versies."
        ],
        [
            "Hoe controleer ik de herkomst?",
            "GitHub bouwt elke versie uit openbare broncode en Microsoft Defender controleert die vóór publicatie. Je kunt <a href=\"{repo}#installation\">de herkomst zelf nagaan</a>. Er is nog geen bedrijfshandtekening, dus Windows kan waarschuwen."
        ],
        [
            "Heb ik ook de HEVC-video-extensies uit de Microsoft Store nodig?",
            "Niet voor Mediaspeler, Foto’s of Verkenner. Voor HEVC op websites in Edge wel. Als de extensies al zijn geïnstalleerd, geeft Windows ze voorrang."
        ],
        [
            "Welke Windows-versie heb ik nodig?",
            "Een 64-bits versie van Windows 11 of Windows 10 vanaf versie 1809."
        ]
    ]
}

HEVC = {
    "title": "HEVC-video (H.265) afspelen in Windows 11",
    "description": "Een iPhone-video opent niet? Bekijk de betekenis van 0xC00D5212 en 0xC00D36C4 en vergelijk de extensies van Microsoft, VLC en LibreCodec.",
    "nav": "HEVC afspelen",
    "answer": "Controleer eerst of het videospoor HEVC gebruikt. Voor één film kun je VLC proberen. Gebruik voor de apps van Windows de extensies van Microsoft of LibreCodec.",
    "check_link": "Controleer of je MP4 of MOV HEVC gebruikt",
    "h1": "HEVC-video (H.265) afspelen in Windows 11",
    "faq": [
        [
            "Waarom neemt mijn iPhone op in HEVC?",
            "Met hoge efficiëntie neemt de opname minder ruimte in. Bij geschikte opnamestanden kun je in de camera-instellingen bij Structuren kiezen voor meer compatibiliteit."
        ],
        [
            "Kan ik de video ook omzetten?",
            "Ja, bijvoorbeeld naar H.264. Dat kost tijd en opnieuw comprimeren kan de kwaliteit veranderen. Bewaar het origineel."
        ],
        [
            "Werkt het ook in Windows 10?",
            "Ja, vanaf Windows 10 versie 1809, 64-bits, op een pc met een Intel- of AMD-processor."
        ]
    ],
    "sources": [
        [
            "Microsoft: foutcodes van Media Foundation",
            "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"
        ],
        [
            "Microsoft: ondersteunde codecs in Windows",
            "https://learn.microsoft.com/nl-nl/windows/apps/develop/media-authoring-processing/supported-codecs"
        ],
        [
            "Microsoft: Foto’s kan dit bestandstype niet weergeven",
            "https://support.microsoft.com/nl-nl/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"
        ],
        [
            "Apple: HEIF- en HEVC-materiaal gebruiken",
            "https://support.apple.com/nl-nl/116944"
        ]
    ],
    "body": """
<h2>Wat betekenen de foutcodes?</h2>
<p><strong>0xC00D5212</strong> betekent dat Windows geen geschikte decoder heeft gevonden. De code wijst niet specifiek op HEVC. Controleer eerst het geluidsspoor als je wel beeld hebt.</p>
<p><strong>0xC00D36C4</strong> betekent dat Windows het type gegevensstroom niet herkent. Vergelijk de grootte met het origineel en kopieer het bestand opnieuw als het niet volledig is.</p>
<h2>Drie mogelijkheden vergeleken</h2>
<div class="table" role="region" aria-label="HEVC afspelen" tabindex="0"><table>
<thead><tr><th scope="col">Functie</th><th scope="col">Extensie van Microsoft</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
  <tr><th scope="row">Prijs</th><td>Zie de Store</td><td>Gratis</td><td>Gratis</td></tr>
  <tr><th scope="row">Mediaspeler en Foto’s</th><td>Ja</td><td>Alleen in VLC</td><td>Ja</td></tr>
  <tr><th scope="row">HEIC-foto’s van de iPhone</th><td>Met de HEIF-extensie</td><td>Nee</td><td>Ja</td></tr>
  <tr><th scope="row">Miniaturen in Verkenner</th><td>Ja</td><td>Nee</td><td>Ja</td></tr>
  <tr><th scope="row">HEVC op websites in Edge</th><td>Ja</td><td>Nee</td><td>Nee</td></tr>
  <tr><th scope="row">DTS en ProRes</th><td>Nee</td><td>In VLC</td><td>Ja</td></tr>
  <tr><th scope="row">Ondertekend door een bedrijf</th><td>Ja</td><td>Ja</td><td>Nog niet</td></tr>
</tbody>
</table></div>
<p>VLC gebruikt eigen decoders en voegt ze niet toe aan andere apps. De prijs in de Microsoft Store kan per regio verschillen.</p>
<h2>HEVC toevoegen met LibreCodec</h2>
{install}
<p>Open de video opnieuw in Mediaspeler en controleer de miniatuur in Verkenner.</p>
<h2>Als een 4K-video hapert</h2>
<p>LibreCodec gebruikt de grafische kaart wanneer die de video kan decoderen. Anders doet de processor het werk. Veel kaarten ondersteunen geen 4:2:2-opnamen van camera’s. Soms kan de ingebouwde grafische chip van Intel dit wel. <a href="{repo}/blob/main/docs/troubleshooting.md">Controleer welke decoder actief is</a>.</p>
<h2>HEVC in je browser</h2>
<ul>
  <li>Chrome en Opera kunnen HEVC zelf afspelen met een geschikte grafische kaart.</li>
  <li>Firefox kan onder dezelfde voorwaarde LibreCodec gebruiken.</li>
  <li>Edge vereist voor HEVC op websites de extensie van Microsoft.</li>
</ul>
"""
}

HEIC = {
    "title": "HEIC-foto’s van je iPhone openen in Windows 11",
    "description": "Vraagt Foto’s om een video-extensie? Leer hoe HEIF en HEVC samenwerken, open de originele HEIC of zet de foto vanaf je iPhone over als JPEG.",
    "nav": "HEIC openen",
    "answer": "Een HEIC-foto is meestal een HEIF-container met een in HEVC gecomprimeerde afbeelding. Foto’s moet beide ondersteunen. Om de foto te bekijken hoef je het origineel niet om te zetten.",
    "check_link": "Controleer of de foto HEIC of JPEG is",
    "h1": "HEIC-foto’s van je iPhone openen in Windows 11",
    "faq": [
        [
            "Wat is het verschil tussen HEIC en HEIF?",
            "HEIF kan verschillende soorten beeldcompressie bevatten. Bij een HEIC-foto gaat het meestal om HEVC."
        ],
        [
            "Kan ik de foto als JPEG opslaan?",
            "Gebruik de exportfunctie van een geschikte fotobewerker of kies Opslaan als. Alleen de extensie veranderen werkt niet."
        ],
        [
            "Verlies ik kwaliteit door de foto te openen?",
            "Nee, bij het bekijken verandert het origineel niet. Bij export naar JPEG wordt het beeld opnieuw gecomprimeerd. Bewaar daarom de HEIC."
        ]
    ],
    "sources": [
        [
            "Microsoft: Foto’s kan dit bestandstype niet weergeven",
            "https://support.microsoft.com/nl-nl/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"
        ],
        [
            "Apple: HEIF- en HEVC-materiaal gebruiken",
            "https://support.apple.com/nl-nl/116944"
        ]
    ],
    "body": """
<h2>Waarom vraagt Foto’s om een video-extensie?</h2>
<p>HEIF is de verpakking, HEVC zorgt voor de beeldcompressie. Microsoft biedt daarom aparte extensies voor HEIF-afbeeldingen en HEVC-video. Misschien zijn ze al geïnstalleerd. JPEG heeft geen HEVC nodig.</p>
<h2>HEIC-foto’s openen met LibreCodec</h2>
{install}
<p>Open Foto’s opnieuw en kijk of ook de miniaturen in Verkenner verschijnen. Dit werkt ook voor AVIF en JPEG XL.</p>
<h2>Als het om een paar foto’s gaat</h2>
<ul>
  <li>Bij het kopiëren via een kabel kan de iPhone foto’s omzetten in JPEG. Kies hiervoor de automatische overdracht naar Mac of pc in Instellingen → Apps → Foto’s.</li>
  <li>Voor nieuwe JPEG-foto’s kun je in Instellingen → Camera → Structuren voor maximale compatibiliteit kiezen. De bestanden nemen meer ruimte in.</li>
  <li>Bij een online omzetter gaan je foto’s naar de server van iemand anders.</li>
</ul>
<h2>Als de foto nog steeds niet opent</h2>
<ul>
  <li>Sluit Foto’s helemaal af en open de app opnieuw.</li>
  <li>Meld je af en weer aan bij Windows, vooral als iemand anders het programma heeft geïnstalleerd.</li>
  <li>Vergelijk de grootte met het origineel en kopieer een onvolledig bestand opnieuw.</li>
</ul>
<p>Blijft het probleem bestaan? <a href="{repo}/issues">Meld het dan</a> met het toestelmodel en de foutmelding. Publiceer geen privéfoto’s.</p>
"""
}

SOUND = {
    "title": "Windows 11: geen geluid bij MKV met DTS, AC-3 of E-AC-3",
    "description": "Wel beeld maar geen geluid in Windows 11 24H2? Controleer of je MKV een DTS-, AC-3- of E-AC-3-spoor heeft en welke audiodecoder actief is.",
    "nav": "Video zonder geluid",
    "answer": "Controleer eerst het gekozen geluidsspoor als je wel beeld hebt. Bij een schone installatie van Windows 11 kan de AC-3-decoder ontbreken terwijl die na een upgrade nog aanwezig is.",
    "h1": "Windows 11: geen geluid bij MKV met DTS, AC-3 of E-AC-3",
    "faq": [
        [
            "Zijn AC3 en EAC3 hetzelfde?",
            "Nee. AC3 staat voor Dolby Digital en EAC3 voor Dolby Digital Plus. Ondersteuning van de ene betekent niet automatisch ondersteuning van de andere."
        ],
        [
            "Kan ik alleen het geluid omzetten?",
            "Met geschikte software kun je het beeld kopiëren en het geluid omzetten naar bijvoorbeeld AAC. Bewaar het origineel en controleer het aantal kanalen."
        ],
        [
            "Werkt dit ook bij tv-opnamen?",
            "Ja, bij onbeveiligde opnamen. Controleer het audioformaat en probeer ook een ander geluidsspoor als dat beschikbaar is."
        ]
    ],
    "sources": [
        [
            "Microsoft: ondersteunde codecs in Windows",
            "https://learn.microsoft.com/nl-nl/windows/apps/develop/media-authoring-processing/supported-codecs"
        ],
        [
            "Microsoft: AC-3 en Windows 11 24H2",
            "https://support.microsoft.com/nl-nl/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"
        ],
        [
            "LibreCodec: de actieve decoder controleren",
            "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"
        ]
    ],
    "body": """
<h2>Het geluidsspoor herkennen</h2>
<p>Open het bestand in MediaInfo. Bekijk bij het gekozen spoor het formaat onder Audio, niet onder Video. MP4 en MKV zijn containers, geen audiocodecs.</p>
<h2>Wat Windows 11 zelf afspeelt</h2>
<div class="table" role="region" aria-label="Video zonder geluid" tabindex="0"><table>
<thead><tr><th scope="col">Formaat</th><th scope="col">Vaak te vinden in</th><th scope="col">Alleen Windows</th><th scope="col">Met LibreCodec</th></tr></thead>
<tbody>
  <tr><th scope="row">AAC, MP3, FLAC</th><td>Telefoons en muziek</td><td>Ja</td><td>Ja</td></tr>
  <tr><th scope="row">Dolby Digital (AC-3)</th><td>Tv-opnamen en dvd’s</td><td>Niet standaard vanaf 24H2</td><td>Ja</td></tr>
  <tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>MKV en MP4</td><td>Hangt af van de decoders</td><td>Ja</td></tr>
  <tr><th scope="row">DTS, DTS-HD</th><td>Blu-ray en MKV</td><td>Nee</td><td>Ja</td></tr>
  <tr><th scope="row">Dolby TrueHD</th><td>Blu-ray</td><td>Nee</td><td>Ja</td></tr>
</tbody>
</table></div>
<h2 id="ac3">Waarom blijft dezelfde film op maar één pc stil?</h2>
<p>Vanaf Windows 11 24H2 kan de AC-3-decoder ontbreken bij een schone installatie. Een upgrade naar 24H2 behoudt de al aanwezige decoder. Sommige fabrikanten leveren er ook een mee.</p>
<p>Stel dat je het Engelse AAC-spoor hoort en het Nederlandse AC-3-spoor niet. Controleer dan het formaat van het Nederlandse spoor voordat je de luidsprekerinstellingen verandert.</p>
<h2>De ontbrekende decoders toevoegen</h2>
{install}
<h2>Als je nog niets hoort</h2>
<ul>
  <li>Kies een ander spoor in het menu voor talen en ondertitels van Mediaspeler.</li>
  <li>Sluit de speler volledig en start hem opnieuw zodat hij de nieuwe decoders kan vinden.</li>
  <li>Beveiligde films op Blu-ray en bij streamingdiensten worden niet ondersteund.</li>
</ul>
<h2 id="decoder">Controleer na installatie de actieve decoder</h2>
<p>Open een terminal in de installatiemap van LibreCodec en voer <code>.\\lcctl.exe status</code> uit. Zoek onder AUDIO de rij voor het spoor. Een streepje in de decoderkolom betekent dat er geen is gevonden. Een naam garandeert niet dat dit bestand zal afspelen.</p>
<p>Test het bestand met <code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code> en vul je eigen pad in. Werkt het decoderen, open de speler dan opnieuw en controleer het spoor en het appvolume. De controle in de browser herkent video, geen geluidssporen.</p>
"""
}

JXL = {
    "title": "JXL-bestanden (JPEG XL) openen in Windows 11 en 10",
    "description": "Opent een .jxl-afbeelding niet in Windows? Zie welke browsers JPEG XL tonen, wanneer de gratis extensie van Microsoft volstaat en wat in Windows 10 werkt.",
    "nav": "JXL openen",
    "h1": "JXL-bestanden (JPEG XL) openen in Windows 11 en 10",
    "answer": "Wil je één afbeelding bekijken, sleep het bestand dan naar Chrome 155, Firefox 158 of een nieuwere versie. Voor Foto’s en Verkenner volstaat vanaf Windows 11 24H2 de gratis extensie van Microsoft. In Windows 10 en oudere versies van Windows 11 kun je die niet installeren. Daar voegt LibreCodec JPEG XL toe.",
    "check_link": "Controleer of een afbeelding JPEG XL, JPEG of HEIC is",
    "body": """
<h2>Drie mogelijkheden vergeleken</h2>
<div class="table" role="region" aria-label="JXL openen" tabindex="0"><table>
<thead><tr><th scope="col">Functie</th><th scope="col">Chrome of Firefox</th><th scope="col">Extensie van Microsoft</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Prijs</th><td>Gratis</td><td>Gratis</td><td>Gratis</td></tr>
<tr><th scope="row">Windows 11 24H2 en nieuwer</th><td>Ja</td><td>Ja</td><td>Ja</td></tr>
<tr><th scope="row">Windows 10 en Windows 11 tot en met 23H2</th><td>Ja</td><td>Nee</td><td>Ja</td></tr>
<tr><th scope="row">Openen in Foto’s</th><td>Nee, in de browser</td><td>Ja</td><td>Ja</td></tr>
<tr><th scope="row">Miniaturen in Verkenner</th><td>Nee</td><td>Ja</td><td>Ja</td></tr>
<tr><th scope="row">Voegt ook HEIC, HEVC en DTS toe</th><td>Nee</td><td>Nee</td><td>Ja</td></tr>
<tr><th scope="row">Ondertekend door een bedrijf</th><td>Ja</td><td>Ja</td><td>Nog niet</td></tr>
</tbody></table></div>
<p>Edge toont JPEG XL nog niet. Versie 159 downloadt het bestand in plaats van het te openen.</p>

<h2>Vanaf Windows 11 24H2: probeer eerst Microsoft</h2>
<p>Druk op <em>Win + R</em>, typ <code>winver</code> en kijk welke versie je hebt. Installeer vanaf 24H2 de <a href="https://apps.microsoft.com/detail/9mzprth5c0tb">JPEG XL Image Extension</a>, sluit Foto’s en open de app opnieuw. Zie je je afbeeldingen, dan heb je verder niets nodig.</p>

<h2>In Windows 10 of een ouder Windows 11: voeg LibreCodec toe</h2>
{install}
<p>Open de afbeelding in Foto’s en kijk of Verkenner een miniatuur toont. De automatische tests draaien op Windows 11 en Windows Server. Opent een afbeelding niet in Windows 10, <a href="{repo}/issues">laat het ons dan weten</a>.</p>

<h2>Als de afbeelding nog steeds niet opent</h2>
<ul>
<li><strong>Verander de naam niet in <code>.jpg</code>.</strong> De naam verandert, het formaat niet.</li>
<li><strong>Controleer wat het is.</strong> De <a href="{check}">bestandscontrole</a> herkent JPEG XL in je browser, zonder de afbeelding te uploaden.</li>
<li><strong>Meld je af bij Windows en weer aan</strong> als er direct na de installatie geen miniaturen zijn.</li>
</ul>
""",
    "faq": [
        ("Is JXL hetzelfde als JPEG?", "Nee. JPEG XL is een nieuwer formaat. Een JPEG past zonder verlies in een JXL-bestand, maar programma’s die alleen JPEG kennen, kunnen het niet lezen."),
        ("Kan ik een JXL-afbeelding omzetten in JPEG?", "Ja. Open de afbeelding in Foto’s en kies <em>Opslaan als</em>. LibreCodec opent bestanden alleen en slaat ze niet op."),
        ("Ik heb de extensie van Microsoft al. Heb ik LibreCodec nodig?", "Niet voor JPEG XL. Wel voor wat die extensie niet biedt, zoals HEIC-foto’s, HEVC-video en DTS-geluid."),
    ],
    "sources": [
        ("Microsoft Store: JPEG XL Image Extension", "https://apps.microsoft.com/detail/9mzprth5c0tb"),
        ("Chrome for Developers: JPEG XL in Chrome (Engels)", "https://developer.chrome.com/blog/jpeg-xl-in-chrome"),
        ("Firefox 158: releaseopmerkingen (Engels)", "https://www.firefox.com/en-US/firefox/158.0/releasenotes/"),
        ("JPEG XL: nieuws over Windows, Chrome en Firefox (Engels)", "https://jpegxl.com/news/"),
    ],
}

AV1 = {
    "title": "AV1-video afspelen in Windows 11 en 10",
    "description": "Speelt een AV1-video niet af in Windows? Controleer de codec, vergelijk de extensie van Microsoft, VLC en LibreCodec en kijk of je grafische kaart AV1 aankan.",
    "nav": "AV1 afspelen",
    "h1": "AV1-video afspelen in Windows 11 en 10",
    "answer": "Probeer de video eerst te openen: sommige pc’s hebben al een AV1-decoder. Ontbreekt die, dan voegt de gratis extensie van Microsoft uit de Store hem toe. VLC heeft een eigen decoder. LibreCodec voegt AV1 toe zonder de Store, samen met HEVC en DTS.",
    "check_link": "Controleer of je MP4 of MOV AV1 of HEVC gebruikt",
    "body": """
<h2>Is het echt AV1?</h2>
<p>Aan de bestandsextensie zie je dat niet. Een <code>.mp4</code>-, <code>.mkv</code>- of <code>.webm</code>-bestand kan AV1, HEVC, VP9 of H.264 bevatten. De <a href="{check}">bestandscontrole</a> leest MP4 en MOV in je browser. Open MKV en WebM in <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a> en bekijk het formaat onder <em>Video</em>.</p>

<h2>Drie mogelijkheden vergeleken</h2>
<div class="table" role="region" aria-label="AV1 afspelen" tabindex="0"><table>
<thead><tr><th scope="col">Functie</th><th scope="col">Extensie van Microsoft</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Prijs</th><td>Gratis</td><td>Gratis</td><td>Gratis</td></tr>
<tr><th scope="row">Mediaspeler en Foto’s</th><td>Ja</td><td>Alleen in VLC</td><td>Ja</td></tr>
<tr><th scope="row">Miniaturen in Verkenner</th><td>Ja</td><td>Nee</td><td>Ja</td></tr>
<tr><th scope="row">Installeren zonder Microsoft Store</th><td>Nee</td><td>Ja</td><td>Ja</td></tr>
<tr><th scope="row">HEVC, DTS, ProRes en meer</th><td>Nee</td><td>In VLC</td><td>Ja</td></tr>
<tr><th scope="row">Ondertekend door een bedrijf</th><td>Ja</td><td>Ja</td><td>Nog niet</td></tr>
</tbody></table></div>
<p>Mis je alleen AV1, begin dan met de <a href="https://apps.microsoft.com/detail/9mvzqvxjbq9v">AV1 Video Extension</a>. Voor één video is <a href="https://www.videolan.org/vlc/">VLC</a> genoeg.</p>

<h2>AV1 toevoegen met LibreCodec</h2>
{install}
<p>Sluit Mediaspeler en open de video opnieuw.</p>

<h2 id="graphics-card">Welke grafische kaarten AV1 decoderen</h2>
<p>Met een van deze kaarten speelt de video af zonder de processor te belasten:</p>
<ul>
<li><strong>Intel:</strong> de grafische chip van Core-processors vanaf de 11e generatie en Arc-kaarten.</li>
<li><strong>NVIDIA:</strong> GeForce RTX 30-serie en nieuwer.</li>
<li><strong>AMD:</strong> Radeon RX 6000-serie en nieuwer, behalve RX 6400 en RX 6500 XT.</li>
</ul>
<p>LibreCodec laat ook zien wat jouw pc kan. Open een terminal in de installatiemap, voer <code>.\\lcctl.exe status</code> uit en zoek naar <code>av1</code> onder <strong>GPU DECODING</strong>.</p>

<h2>Als de video hapert</h2>
<p>Zonder geschikte kaart doet de processor het werk. 4K met 60 beelden per seconde kan te zwaar zijn voor een ouder model: zoek dan een versie in 1080p. Is de kaart wel geschikt, werk dan eerst het stuurprogramma bij.</p>
""",
    "faq": [
        ("Zijn AV1 en AVIF hetzelfde?", "Ze zijn verwant. AV1 comprimeert video, AVIF is een afbeeldingsformaat met dezelfde methode. LibreCodec opent beide."),
        ("Helpt LibreCodec ook bij AV1 op websites?", "In Firefox wel: kan je grafische kaart AV1 decoderen, dan doet die het werk in plaats van de processor. Chrome heeft een eigen decoder."),
        ("Kan ik de video ook omzetten?", "Ja. Het gratis HandBrake maakt er H.264 van. Dat kost tijd en een beetje kwaliteit, dus bewaar het origineel."),
    ],
    "sources": [
        ("Microsoft: ondersteunde codecs in Windows (Engels)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: extra codecs uit de Store (Engels)", "https://support.microsoft.com/en-us/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("Intel: AV1 vanaf de 11e generatie (Engels)", "https://www.intel.com/content/www/us/en/support/articles/000092831/graphics.html"),
        ("NVIDIA: AV1 op GeForce RTX 30 (Engels)", "https://www.nvidia.com/en-us/geforce/news/rtx-30-series-av1-decoding/"),
        ("AMD: Radeon RX 6500 XT, zonder AV1-decodering (Engels)", "https://www.amd.com/en/products/graphics/desktops/radeon/6000-series/amd-radeon-rx-6500-xt.html"),
    ],
}

CHECK = {
    "title": "Bestandsformaat controleren: HEIC, HEVC of H.264?",
    "description": "Gebruikt je MP4- of MOV-video AV1, HEVC of H.264? Herken ook JPEG XL, JPEG, HEIC en AVIF. Controleer het bestand in je browser, zonder het te uploaden.",
    "nav": "Bestandsformaat controleren",
    "h1": "HEIC of JPEG? HEVC of H.264?",
    "link": "Controleer het formaat van een foto of video",
    "lead": "Kies een foto of video. Je browser leest de bestandskoppen in plaats van af te gaan op de naam of extensie.",
    "select": "Bestand kiezen",
    "drop": "of sleep het hierheen",
    "private": "Je bestand blijft op dit apparaat. Geen upload of installatie nodig.",
    "noscript": "Voor de controle heb je een moderne browser met JavaScript nodig. Het voorbeeld en de handleidingen blijven leesbaar.",
    "demo": "Voorbeeld",
    "actual": "Je bestand",
    "reset": "Wissen",
    "examples": "Probeer een voorbeeld",
    "codec": "Codering",
    "tag": "Code",
    "photo": "Afbeeldingen",
    "video": "Video",
    "busy": "Bestandskoppen lezen…",
    "unknown": "Formaat niet herkend",
    "unreadable": "Kan dit bestand niet lezen",
    "single": "Kies één bestand",
    "advice": {
        "av1": "Het eerste videospoor gebruikt AV1. De code is av01, met een nul. De vergelijkbare code avc1 staat voor H.264.",
        "jxl": "Dit is een JPEG XL-afbeelding. Door de extensie van .jxl in .jpg te veranderen, zet je de afbeelding niet om naar JPEG.",
        "heic": "Deze foto gebruikt de HEIF-container en HEVC-compressie. Controleer of Foto’s beide ondersteunt als de foto niet opent.",
        "avif": "AVIF gebruikt AV1, niet HEVC. Probeer de foto eerst in een bijgewerkte browser te openen.",
        "heif": "Het is een HEIF-container, maar de compressie van het beeld kon niet worden vastgesteld.",
        "image": "Dit formaat heeft geen HEVC nodig. Probeer een andere viewer of kopieer het origineel opnieuw.",
        "hevc": "Het eerste videospoor gebruikt HEVC, ook H.265 genoemd. Vergelijk de mogelijkheden voor Windows als je geen beeld ziet.",
        "video": "Het eerste videospoor gebruikt geen HEVC. Controleer het geluidsspoor als je wel beeld maar geen geluid hebt.",
        "container": "De container is herkend, maar de videocodec niet. Het bestand bevat misschien alleen geluid.",
        "unknown": "De bestandskoppen geven geen uitsluitsel of het formaat wordt niet ondersteund. Het bestand is niet per se beschadigd.",
        "unreadable": "Zorg dat het bestand op dit apparaat staat en kies het opnieuw.",
        "single": "Kies bestanden één voor één om ze te vergelijken."
    },
    "faq": [
        [
            "Wat leest deze pagina?",
            "Het hulpmiddel leest in kleine stukjes maximaal 8 KiB om kenmerken en formaatcodes te vinden. Het speelt het bestand niet af, wijzigt het niet en bewaart het niet."
        ],
        [
            "Waarom is de extensie niet genoeg?",
            "Bij het overzetten kan een iPhone-foto een JPEG worden. MP4 en MOV zijn containers met bijvoorbeeld HEVC of H.264. De controle betreft de kopie die je browser ontvangt."
        ],
        [
            "Weet ik nu of het bestand opent?",
            "Nee. Bij video wordt alleen de eerste beschrijving van het eerste videospoor gecontroleerd. Geluid, geïnstalleerde codecs en beschadigingen worden niet getest. MKV en WebM vallen buiten deze controle."
        ]
    ]
}

WORKSHOP = {
    "index": "Handleidingen per bestandstype",
    "version": "Vanaf LibreCodec 0.16.0",
    "how": "Probeer het op je pc",
    "gallery": "Testbeelden van LibreCodec",
    "pair": [
        "Vooraf: algemene pictogrammen voor Canon en Fujifilm",
        "Achteraf: fotominiaturen in dezelfde map"
    ],
    "articles": {
        "raw": {
            "slug": "raw-fotos-openen-windows-11",
            "nav": "RAW-foto’s",
            "title": "RAW-foto’s openen in de app Foto’s van Windows 11",
            "description": "Bekijk RAW-foto’s van Canon, Nikon, Sony en Fujifilm in Windows 11. Controleer het origineel en ontdek wanneer je een RAW-bewerker nodig hebt.",
            "answer": "Je hoeft een RAW niet om te zetten om de foto te bekijken. Foto’s kan de afbeelding tonen die de camera in het bestand heeft opgeslagen. Dat is iets anders dan de sensorgegevens ontwikkelen.",
            "steps": [
                "Kopieer een origineel CR3-, NEF-, ARW-, RAF-, ORF- of RW2-bestand naar je pc. Bewaar de bijbehorende bestanden.",
                "Klik met de rechtermuisknop op de foto en kies Openen met → Foto’s. Als dat al werkt, hoef je niets te veranderen.",
                "Herkent Foto’s het formaat niet, installeer dan LibreCodec, sluit Foto’s en open dezelfde opname opnieuw. De RAW-extensie van Microsoft houdt voorrang voor de formaten die ze kent."
            ],
            "question": "Waarom wijken de kleuren in mijn fotobewerker af?",
            "reply": "Het voorbeeld gebruikt de camera-instellingen. Een RAW-bewerker kan een ander profiel toepassen. Pas witbalans en belichting aan op het originele RAW-bestand.",
            "caption": "Test van het project: een CR3 van een Canon EOS R3 geopend in Foto’s.",
            "alt": "Foto’s toont een grijze robot op de opname Canon EOS R3.cr3."
        },
        "proraw": {
            "slug": "apple-proraw-dng-iphone-openen",
            "nav": "Apple ProRAW",
            "title": "Apple ProRAW en DNG van je iPhone openen in Windows 11",
            "description": "Opent je ProRAW-foto niet op de pc? Zet het originele DNG-bestand van je iPhone over en bekijk waarom JPEG XL in nieuwere DNG’s verschil maakt.",
            "answer": "Apple ProRAW gebruikt .dng, maar niet elke DNG is ProRAW. Sommige iPhones slaan JPEG XL op in een DNG 1.7-bestand. Een oudere DNG-lezer kan daar moeite mee hebben.",
            "steps": [
                "Zet het ongewijzigde origineel over vanaf de iPhone of iCloud. Wacht tot het downloaden klaar is.",
                "Kies in Verkenner Beeld → Weergeven → Bestandsnaamextensies. Zie je .jpg of .heic, haal dan het origineel op in plaats van de kopie te hernoemen.",
                "Open de DNG in Foto’s na installatie van LibreCodec. Als alleen oudere DNG’s werken, test het nieuwe bestand dan ook in een ProRAW-bewerker."
            ],
            "question": "Bewijst een miniatuur dat dit een ProRAW is?",
            "reply": "Nee. Ook andere telefoons maken DNG’s. Controleer het formaat in Foto’s op de iPhone. Gebruik voor bewerkingen een programma dat ProRAW ondersteunt.",
            "caption": "De map bevat een DNG van een iPhone 12 Pro, een DNG van een Nexus 5X en een apart DNG 1.7-testbestand.",
            "alt": "Op de middelste rij staan een landschap van de iPhone en een toetsenbord van de Nexus, beide als DNG."
        },
        "camera": {
            "slug": "cr3-nef-arw-miniaturen-verkenner",
            "nav": "RAW-miniaturen",
            "title": "CR3-, NEF- en ARW-miniaturen in Verkenner in Windows 11",
            "description": "Alleen pictogrammen voor foto’s van Canon, Nikon of Sony? Gebruik een JPEG om een instelling van Verkenner te onderscheiden van een RAW-probleem.",
            "answer": "Zet een JPEG en een RAW in dezelfde lokale map. Ontbreken beide miniaturen, controleer dan de weergave. Ontbreekt alleen de RAW, controleer dan de ondersteuning voor je camera.",
            "steps": [
                "Kies Grote pictogrammen in Verkenner. Het voorbeeldvenster is een aparte functie.",
                "Schakel in de mapopties onder Weergave de optie uit om altijd pictogrammen en nooit miniaturen te tonen. Download bestanden die nog in de cloud staan.",
                "Probeer de CR3, NEF of ARW in Foto’s. Open na installatie van LibreCodec de map opnieuw en vergelijk de weergave."
            ],
            "question": "Waarom ontbreken alleen de foto’s van één camera?",
            "reply": "Dezelfde extensie kan per model andere gegevens bevatten. Vergelijk twee originelen en noteer het model en de opnamestand. Verwijder geen foto’s om miniaturen te vernieuwen.",
            "caption": "Dezelfde map voor en na de test. Canon en Fujifilm krijgen een miniatuur, de iPhone-DNG had er al een. Selecteer een afbeelding om die te vergroten."
        },
        "office": {
            "slug": "miniaturen-word-excel-powerpoint-zonder-office",
            "nav": "Office-miniaturen",
            "title": "Miniaturen van Word, Excel en PowerPoint zonder Office",
            "description": "Bekijk DOCX-, XLSX- en PPTX-miniaturen in Verkenner in Windows 11 zonder Office. Ontdek waarom sommige documenten alleen een pictogram tonen.",
            "answer": "LibreCodec kan het begin van een document weergeven in plaats van het standaardpictogram. Je hebt geen Word, Excel of PowerPoint nodig om het bestand in een map te herkennen.",
            "steps": [
                "Kies een lokaal DOCX-, XLSX- of PPTX-bestand zonder wachtwoord en vergelijk het met een foto die al een miniatuur heeft.",
                "Kies Extra grote pictogrammen in Verkenner. Zoek de eerste pagina, cellen of dia, niet het voorbeeldvenster.",
                "Zie je nog een pictogram, vergelijk dan met een tweede document van hetzelfde type. Bij beschadigde bestanden of een wachtwoord kan de miniatuur ontbreken."
            ],
            "question": "Kan ik zo alle pagina’s lezen en bewerken?",
            "reply": "Nee. De miniatuur helpt je kiezen. Controleer formules, opmaak en andere pagina’s in een geschikte toepassing.",
            "caption": "De werkelijke cellen A1:D4 uit de testwerkmap, geen schermafbeelding. De eerste rijen helpen de tabel te herkennen."
        },
        "cad": {
            "slug": "cad-3d-miniaturen-step-stl-3mf",
            "nav": "CAD en 3D",
            "title": "CAD- en 3D-miniaturen voor STEP, STL en 3MF in Verkenner",
            "description": "Herken onderdelen en samenstellingen in Windows 11. Wanneer tekent LibreCodec het model en wanneer is een opgeslagen CAD-voorbeeld nodig?",
            "answer": "Bij STEP en STL kan een aanzicht uit de geometrie worden opgebouwd. Sommige eigen formaten, zoals FCStd van FreeCAD, hebben een ingesloten afbeelding nodig.",
            "steps": [
                "Download het model en gekoppelde onderdelen. Vergelijk met extra grote pictogrammen in Verkenner een .step of .stp met een .stl of .3mf.",
                "Heeft alleen de export een miniatuur, controleer dan of het CAD-programma een voorbeeld in het document opslaat.",
                "Schakel in FreeCAD het opslaan van miniaturen in en bewaar een testkopie. Vernieuw de map en vergelijk de bestanden."
            ],
            "question": "Vertelt de miniatuur of ik het onderdeel kan printen?",
            "reply": "Nee. Controleer eenheden, maten, wanden en de staat van het model in je CAD-programma of slicer. Een ingesloten afbeelding kan verouderd zijn.",
            "caption": "Ingesloten voorbeelden van onderdelen en samenstellingen uit de test. Dit zijn geen weergaven die uit STEP zijn berekend.",
            "alt": "Een raster met mechanische onderdelen, waaronder een hendel en een behuizing."
        },
        "midi": {
            "slug": "midi-karaoke-kar-afspelen",
            "nav": "MIDI en karaoke",
            "title": "MIDI en KAR afspelen met karaoketekst in Windows 11",
            "description": "Open MID, MIDI, RMI en KAR in Mediaspeler. Ontdek waarom sommige liedjes tekst op de maat tonen terwijl je bij andere alleen de muziek hoort.",
            "answer": "MIDI bevat noten en aanwijzingen, geen opgenomen stem. LibreCodec gebruikt de instrumenten van Windows en toont de tekst op het juiste moment als die in het bestand staat.",
            "steps": [
                "Kopieer een .mid-, .midi-, .rmi- of .kar-bestand naar je pc en kies Openen met → Mediaspeler.",
                "Probeer karaoke met een KAR-bestand met gesynchroniseerde tekst. Let op de gemarkeerde regel en de volgende.",
                "Spring naar een ander couplet. Hoor je alleen muziek, vergelijk het bestand dan met een KAR waarvan je weet dat er tekst in staat."
            ],
            "question": "Kan ik zo tekst uit een mp3 halen?",
            "reply": "Nee. Deze functie leest tekstgebeurtenissen in het MIDI-bestand. Ze schrijft geen zang uit en scheidt de stem niet van de muziek.",
            "caption": "Test met Fra Martino: de huidige regel is gemarkeerd en de volgende regels blijven zichtbaar.",
            "alt": "Mediaspeler toont ‘Fra Martino’ in geel boven ‘campanaro’."
        },
        "av2": {
            "slug": "av2-video-afspelen-windows-11",
            "nav": "AV2-video",
            "title": "AV2-video afspelen in Windows 11 en het verschil met AV1",
            "description": "Controleer de codec van een MP4, MKV of WebM en speel AV2 af met LibreCodec. Onderzoek waarom video met 10 bits of een hoge resolutie kan haperen.",
            "answer": "AV2 en AV1 zijn verschillende codecs. De extensie .mp4 geeft de container aan, niet de videocodec. LibreCodec decodeert AV2 met dav2d op de processor.",
            "steps": [
                "Open het bestand in MediaInfo. Kijk onder Video of er AV2 staat en noteer de resolutie, beeldsnelheid en kleurdiepte.",
                "Open na installatie van LibreCodec een lokale kopie in Mediaspeler. Naast MP4, MKV en WebM kom je ook IVF, OBU en .av2 tegen.",
                "Hapert het beeld, vergelijk dan met een kleinere AV2-video en let op de processorbelasting. Een hoge resolutie en 10 bits kunnen meer tijd per beeld kosten."
            ],
            "question": "Is de AV1-extensie genoeg voor AV2?",
            "reply": "Nee. Je hebt een AV2-decoder nodig. Loopt het beeld soepel maar zonder geluid, controleer dan het geluidsspoor apart.",
            "caption": "Testbestand van het project: MP4 is de container, AV2 het videospoor. De 30 beelden zijn geen snelheidsmeting van je pc."
        }
    }
}
