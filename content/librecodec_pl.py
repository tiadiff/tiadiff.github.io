"""LibreCodec · Polski."""

LANGUAGE = {
    "code": "pl",
    "html": "pl",
    "og": "pl_PL",
    "name": "Polski",
    "hint": "Ta strona jest dostępna także po polsku.",
    "slugs": {
        "home": "",
        "check": "sprawdz-format-pliku",
        "hevc": "hevc-windows-11",
        "heic": "jak-otworzyc-heic-windows-11",
        "sound": "mkv-bez-dzwieku-dts-dolby"
    }
}

COMMON = {
    "navigation": "Ścieżka nawigacji",
    "skip": "Przejdź do treści",
    "guides": "Poradniki",
    "source": "Kod źródłowy",
    "languages": "Język",
    "download": "Pobierz LibreCodec",
    "download_short": "Pobierz",
    "download_note": "Bezpłatny ZIP, {size} MB, dla 64-bitowego Windows 11 i 10",
    "version": "Wersja {version}",
    "copy": "Kopiuj",
    "copied": "Skopiowano",
    "short_answer": "W skrócie",
    "questions": "Pytania i odpowiedzi",
    "more_guides": "Inne poradniki",
    "checked": "Sprawdzono: {date}",
    "sources": "Źródła",
    "footer_licence": "Kod jest dostępny na licencji MIT. Dołączone programy, w tym FFmpeg, dav1d i libjxl, mają własne licencje.",
    "footer_patents": "W niektórych krajach część formatów, zwłaszcza HEVC, jest chroniona patentami. LibreCodec nie zawiera licencji patentowych. Zanim dołączysz go do produktu, sprawdź, czy ich potrzebujesz.",
    "footer_trademark": "LibreCodec nie jest powiązany z firmami Microsoft i Apple ani z właścicielami formatów. Nazwy służą do opisania zgodności.",
    "footer_problem": "Zgłoś problem z plikiem",
    "footer_projects": "Inne programy tiadiff"
}

INSTALL = """
<div class="note"><p>Instalator LibreCodec nie ma podpisu cyfrowego. Przed uruchomieniem <a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.md#installation">sprawdź pochodzenie pakietu</a>. Jeśli Windows go blokuje, nie wyłączaj zabezpieczeń.</p></div>
<ol class="steps">
  <li><strong>Pobierz plik ZIP</strong> i wybierz <em>Wyodrębnij wszystkie</em>.</li>
  <li>W nowym folderze <strong>uruchom <code>install.cmd</code></strong> i po sprawdzeniu źródła zezwól na zmiany.</li>
  <li><strong>Zamknij i otwórz ponownie aplikacje</strong>, które mają korzystać z nowych formatów.</li>
</ol>
"""

HOME = {
    "title": "LibreCodec: darmowe kodeki HEVC, HEIC i AV1 dla Windows 11 i 10",
    "description": "Otwieraj zdjęcia HEIC i filmy HEVC oraz AV1 z dźwiękiem DTS w aplikacjach Windows. LibreCodec jest bezpłatny, ma otwarty kod i automatyczne aktualizacje.",
    "h1": "HEVC, HEIC i AV1 w aplikacjach Windows, które już znasz",
    "lead": "LibreCodec dodaje brakujące dekodery do systemu Windows. Dzięki nim Odtwarzacz multimedialny, Zdjęcia i Eksplorator plików obsługują zdjęcia z iPhone’a, filmy 4K oraz nagrania, w których brakowało dźwięku. Program jest bezpłatny i sam się aktualizuje.",
    "demo_label": "Te same pliki przed instalacją i po niej",
    "demo_alone": "Sam Windows",
    "demo_with": "Z LibreCodec",
    "demo": [
        [
            "IMG_4021.HEIC",
            "Zdjęcie HEIC",
            "Brak rozszerzenia",
            "Otwiera się"
        ],
        [
            "drone-4k.mp4",
            "Film HEVC",
            "Brak kodeka",
            "Odtwarza się"
        ],
        [
            "film.mkv",
            "Dźwięk DTS",
            "Brak dźwięku",
            "Z dźwiękiem"
        ],
        [
            "A001_C003.mov",
            "Apple ProRes",
            "Brak kodeka",
            "Odtwarza się"
        ],
        [
            "poster.jxl",
            "JPEG XL",
            "Brak rozszerzenia",
            "Otwiera się"
        ],
        [
            "tv.ts",
            "Nagranie TV",
            "Brak napisów",
            "Z napisami"
        ]
    ],
    "demo_note": "Przykład z komputera bez dodatkowych kodeków. Niektórzy producenci instalują je fabrycznie.",
    "proof_title": "Ile plików udało się odtworzyć?",
    "proof_text": "Twórcy FFmpeg gromadzą rzadkie i trudne do odtworzenia pliki. Na 3912 nagraniach wideo i audio z tej kolekcji sprawdzono mechanizm odtwarzania w Windows 11.",
    "proof_alone": "Sam Windows",
    "proof_with": "Z LibreCodec 0.15.0",
    "proof_note": "Ze zwykłymi plikami Windows radzi sobie znacznie lepiej. <a href=\"{repo}/blob/main/CHANGELOG.md\">Opis pomiaru</a>.",
    "sound_link": "Sprawdź, dlaczego nie słychać ścieżki dźwiękowej",
    "formats_title": "Obsługiwane formaty",
    "formats": [
        [
            "Wideo",
            "HEVC (H.265) i AV1, również w HDR, VVC, VP9, MPEG-2, VC-1, 10-bitowy H.264"
        ],
        [
            "Kamery i montaż",
            "ProRes, DNxHD, DNxHR, CineForm, HEVC i H.264 z próbkowaniem 4:2:2, pliki MXF"
        ],
        [
            "Zdjęcia i grafika",
            "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG i inne, z miniaturami w Eksploratorze plików"
        ],
        [
            "Dźwięk",
            "Dolby Digital (AC-3), Dolby Digital Plus (E-AC-3), TrueHD, DTS, DTS-HD, wielokanałowe Opus i AAC, Monkey’s Audio, DSD"
        ],
        [
            "Napisy",
            "Teletekst i DVB z nagrań TV, napisy z Blu-ray i DVD, WebVTT"
        ],
        [
            "Starsze i niedokończone pliki",
            "Przerwane nagrania z OBS Studio, RealMedia, wideo Flash i około 280 rodzajów plików nierozpoznawanych przez Windows"
        ]
    ],
    "install_title": "Jak zainstalować LibreCodec",
    "install_other_title": "Instalacja jednym poleceniem",
    "install_other": "To polecenie w PowerShell pobiera najnowszą wersję, sprawdza ją i instaluje:",
    "install_remove": "Aby odinstalować, znajdź <strong>HEVC, HEIC, &amp; More LibreCodec</strong> w sekcji <em>Ustawienia → Aplikacje</em>.",
    "limits_title": "Przed instalacją",
    "updates_title": "Aktualizacje automatyczne",
    "updates": "Raz dziennie Windows sprawdza na GitHubie dostępność nowej stabilnej wersji. Po weryfikacji instaluje ją w tle. Przy połączeniu taryfowym czeka. Funkcję można wyłączyć. Wersje starsze niż 0.15.0 trzeba raz zaktualizować ręcznie.",
    "limits": [
        "<strong>Edge</strong> odtwarza HEVC na stronach tylko z rozszerzeniem Microsoftu. Chrome i Opera mają własny dekoder. Firefox korzysta z LibreCodec, jeśli karta graficzna obsługuje HEVC.",
        "<strong>Chronione filmy</strong> z płyt Blu-ray i serwisów streamingowych nie są obsługiwane.",
        "<strong>Komputery ze Snapdragonem</strong> nie są obsługiwane. Potrzebny jest procesor Intel lub AMD.",
        "<strong>Program otwiera pliki,</strong> ale ich nie konwertuje.",
        "<strong>Do jednego filmu</strong> może wystarczyć bezpłatny VLC z własnymi kodekami."
    ],
    "faq": [
        [
            "Czy LibreCodec jest darmowy?",
            "Tak. Kod jest publiczny na licencji MIT. Nie ma reklam, konta ani płatnej wersji."
        ],
        [
            "Jak sprawdzić pochodzenie pliku?",
            "GitHub buduje wydania z publicznego kodu, a Microsoft Defender sprawdza je przed publikacją. Możesz <a href=\"{repo}#installation\">zweryfikować pobrany pakiet</a>. Brak podpisu wydawcy może wywołać ostrzeżenie systemu."
        ],
        [
            "Czy potrzebuję rozszerzeń wideo HEVC z Microsoft Store?",
            "Nie do Odtwarzacza multimedialnego, Zdjęć ani Eksploratora plików. Do filmów HEVC na stronach w Edge są potrzebne. Jeśli już je masz, Windows używa ich w pierwszej kolejności."
        ],
        [
            "Jaki system jest wymagany?",
            "64-bitowy Windows 11 lub 64-bitowy Windows 10 od wersji 1809."
        ]
    ]
}

HEVC = {
    "title": "Jak odtworzyć film HEVC (H.265) w Windows 11",
    "description": "Rozwiąż problemy z filmem z iPhone’a i błędami 0xC00D5212 lub 0xC00D36C4. Porównaj rozszerzenia Microsoftu, VLC i LibreCodec.",
    "nav": "Filmy HEVC",
    "answer": "Najpierw sprawdź, czy film rzeczywiście używa HEVC. Do pojedynczego nagrania wystarczy często VLC. W aplikacjach Windows możesz użyć rozszerzeń Microsoftu lub LibreCodec.",
    "check_link": "Sprawdź, czy film MP4 lub MOV używa HEVC",
    "h1": "Jak odtworzyć film HEVC (H.265) w Windows 11",
    "faq": [
        [
            "Dlaczego iPhone nagrywa w HEVC?",
            "W trybie wysokiej wydajności pliki zajmują mniej miejsca. W ustawieniach aparatu w sekcji Formaty można wybrać większą zgodność, o ile pozwala na to tryb nagrywania."
        ],
        [
            "Czy można przekonwertować film?",
            "Tak, np. na H.264, ale wymaga to czasu i może pogorszyć jakość. Zachowaj oryginał."
        ],
        [
            "Czy działa w Windows 10?",
            "Tak, w wersji 64-bitowej od 1809 na komputerze z procesorem Intel lub AMD."
        ]
    ],
    "sources": [
        [
            "Microsoft: kody błędów Media Foundation",
            "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"
        ],
        [
            "Microsoft: kodeki obsługiwane przez Windows",
            "https://learn.microsoft.com/pl-pl/windows/apps/develop/media-authoring-processing/supported-codecs"
        ],
        [
            "Microsoft: aplikacja Zdjęcia nie wyświetla tego typu pliku",
            "https://support.microsoft.com/pl-pl/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"
        ],
        [
            "Apple: zdjęcia HEIF i nagrania HEVC",
            "https://support.apple.com/pl-pl/116944"
        ]
    ],
    "body": """
<h2>Co oznaczają kody błędów?</h2>
<p><strong>0xC00D5212</strong> oznacza, że system nie znalazł właściwego dekodera. Nie wskazuje wprost na HEVC. Jeśli widać obraz, ale nic nie słychać, sprawdź najpierw dźwięk.</p>
<p><strong>0xC00D36C4</strong> oznacza nierozpoznany typ strumienia. Porównaj rozmiar pliku z oryginałem. Jeśli kopia jest niepełna, skopiuj plik ponownie.</p>
<h2>Porównanie trzech rozwiązań</h2>
<div class="table" role="region" aria-label="Filmy HEVC" tabindex="0"><table>
<thead><tr><th scope="col">Funkcja</th><th scope="col">Rozszerzenie Microsoftu</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
  <tr><th scope="row">Cena</th><td>Sprawdź w sklepie</td><td>Bezpłatny</td><td>Bezpłatny</td></tr>
  <tr><th scope="row">Odtwarzacz i Zdjęcia</th><td>Tak</td><td>Tylko w VLC</td><td>Tak</td></tr>
  <tr><th scope="row">Zdjęcia HEIC z iPhone’a</th><td>Z rozszerzeniem HEIF</td><td>Nie</td><td>Tak</td></tr>
  <tr><th scope="row">Miniatury w Eksploratorze</th><td>Tak</td><td>Nie</td><td>Tak</td></tr>
  <tr><th scope="row">HEVC na stronach w Edge</th><td>Tak</td><td>Nie</td><td>Nie</td></tr>
  <tr><th scope="row">DTS i ProRes</th><td>Nie</td><td>W VLC</td><td>Tak</td></tr>
  <tr><th scope="row">Podpis wydawcy</th><td>Tak</td><td>Tak</td><td>Jeszcze nie</td></tr>
</tbody>
</table></div>
<p>VLC używa własnych dekoderów i nie dodaje ich innym aplikacjom. Cena w Microsoft Store może zależeć od regionu.</p>
<h2>Jak dodać HEVC do Windows za pomocą LibreCodec</h2>
{install}
<p>Otwórz nagranie w Odtwarzaczu multimedialnym i sprawdź miniaturę w Eksploratorze plików.</p>
<h2>Gdy film 4K się zacina</h2>
<p>LibreCodec korzysta z karty graficznej, jeśli potrafi ona dekodować film. W przeciwnym razie pracę przejmuje procesor. Nie wszystkie karty obsługują nagrania 4:2:2 z kamer. Pomóc może włączona grafika zintegrowana Intela. <a href="{repo}/blob/main/docs/troubleshooting.md">Sprawdź aktywny dekoder</a>.</p>
<h2>Odtwarzanie w przeglądarce</h2>
<ul>
  <li>Chrome i Opera mają własne dekodery i korzystają ze zgodnej karty graficznej.</li>
  <li>Firefox może użyć LibreCodec, gdy karta obsługuje HEVC.</li>
  <li>Edge wymaga rozszerzenia Microsoftu do HEVC na stronach.</li>
</ul>
"""
}

HEIC = {
    "title": "Jak otworzyć zdjęcia HEIC z iPhone’a w Windows 11",
    "description": "Aplikacja Zdjęcia prosi o rozszerzenie wideo? Poznaj różnicę między HEIF i HEVC, otwórz zdjęcia HEIC lub przenieś je z iPhone’a jako JPEG.",
    "nav": "Zdjęcia HEIC",
    "answer": "Zdjęcie HEIC zwykle zawiera obraz skompresowany w HEVC w kontenerze HEIF. Aplikacja Zdjęcia potrzebuje obsługi obu formatów. Oryginału nie trzeba konwertować.",
    "check_link": "Sprawdź, czy zdjęcie jest w HEIC czy JPEG",
    "h1": "Jak otworzyć zdjęcia HEIC z iPhone’a w Windows 11",
    "faq": [
        [
            "Czym różni się HEIC od HEIF?",
            "HEIF to kontener, który może używać różnych metod kompresji. W zdjęciach HEIC zwykle jest to HEVC."
        ],
        [
            "Czy mogę zapisać zdjęcie jako JPEG?",
            "Użyj funkcji eksportu lub zapisu jako JPEG w edytorze. Sama zmiana rozszerzenia nie wystarczy."
        ],
        [
            "Czy otwieranie zdjęcia obniża jakość?",
            "Nie zmienia oryginału. Eksport do JPEG ponownie kompresuje obraz, dlatego warto zachować HEIC."
        ]
    ],
    "sources": [
        [
            "Microsoft: aplikacja Zdjęcia nie wyświetla tego typu pliku",
            "https://support.microsoft.com/pl-pl/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"
        ],
        [
            "Apple: zdjęcia HEIF i nagrania HEVC",
            "https://support.apple.com/pl-pl/116944"
        ]
    ],
    "body": """
<h2>Dlaczego do zdjęcia potrzebne jest rozszerzenie wideo?</h2>
<p>HEIF to sposób przechowywania, a HEVC odpowiada za kompresję. Microsoft oferuje osobne rozszerzenia obrazów HEIF i wideo HEVC. Mogą już być zainstalowane. Plik JPEG nie wymaga HEVC.</p>
<h2>Otwieranie plików HEIC za pomocą LibreCodec</h2>
{install}
<p>Uruchom ponownie aplikację Zdjęcia i sprawdź miniatury w Eksploratorze plików. Dotyczy to także formatów AVIF i JPEG XL.</p>
<h2>Jeśli masz tylko kilka zdjęć</h2>
<ul>
  <li>Przy kopiowaniu kablem iPhone może zamienić zdjęcia na JPEG. Wybierz tryb automatyczny przesyłania na Maca lub PC w Ustawieniach → Aplikacje → Zdjęcia.</li>
  <li>Aby robić zdjęcia JPEG, przejdź do Ustawień → Aparat → Formaty i wybierz większą zgodność. Pliki będą większe.</li>
  <li>Konwertery internetowe przesyłają zdjęcia na cudzy serwer. Pamiętaj o prywatności.</li>
</ul>
<h2>Jeśli zdjęcie nadal się nie otwiera</h2>
<ul>
  <li>Zamknij całkowicie Zdjęcia i uruchom aplikację ponownie.</li>
  <li>Wyloguj się z Windows i zaloguj jeszcze raz, zwłaszcza gdy program instalował inny użytkownik.</li>
  <li>Porównaj rozmiar z oryginałem i sprawdź, czy kopiowanie się zakończyło.</li>
</ul>
<p>Jeśli problem pozostaje, <a href="{repo}/issues">zgłoś go</a>, podając model urządzenia i treść błędu. Nie publikuj prywatnych zdjęć.</p>
"""
}

SOUND = {
    "title": "Windows 11: film MKV bez dźwięku DTS, AC-3 lub E-AC-3",
    "description": "W Windows 11 24H2 film ma obraz, ale nie ma dźwięku? Sprawdź ścieżki DTS, AC-3 i E-AC-3 w MKV oraz aktywny dekoder audio.",
    "nav": "Film bez dźwięku",
    "answer": "Jeśli widać obraz, najpierw sprawdź wybraną ścieżkę dźwiękową. Po czystej instalacji Windows 11 może brakować dekodera AC-3, który pozostał na innym komputerze po aktualizacji.",
    "h1": "Windows 11: film MKV bez dźwięku DTS, AC-3 lub E-AC-3",
    "faq": [
        [
            "Czy AC3 i EAC3 to to samo?",
            "Nie. AC3 to Dolby Digital, a EAC3 to Dolby Digital Plus. Obsługa jednego nie gwarantuje obsługi drugiego."
        ],
        [
            "Czy mogę zmienić tylko format dźwięku?",
            "Zgodne programy potrafią skopiować obraz i zmienić dźwięk np. na AAC. Zachowaj oryginał i sprawdź liczbę kanałów."
        ],
        [
            "Czy dotyczy to nagrań telewizyjnych?",
            "Tak, jeśli nagranie nie jest chronione. Sprawdź format dźwięku i spróbuj wybrać inną ścieżkę."
        ]
    ],
    "sources": [
        [
            "Microsoft: kodeki obsługiwane przez Windows",
            "https://learn.microsoft.com/pl-pl/windows/apps/develop/media-authoring-processing/supported-codecs"
        ],
        [
            "Microsoft: AC-3 w Windows 11 24H2",
            "https://support.microsoft.com/pl-pl/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"
        ],
        [
            "LibreCodec: sprawdzanie aktywnego dekodera",
            "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"
        ]
    ],
    "body": """
<h2>Jak rozpoznać format dźwięku</h2>
<p>Otwórz plik w MediaInfo. Sprawdź pole Format w sekcji Audio wybranej ścieżki, nie w sekcji Wideo. MP4 i MKV to kontenery, a nie kodeki audio.</p>
<h2>Obsługa formatów w Windows 11</h2>
<div class="table" role="region" aria-label="Film bez dźwięku" tabindex="0"><table>
<thead><tr><th scope="col">Format</th><th scope="col">Typowe źródła</th><th scope="col">Sam Windows</th><th scope="col">Z LibreCodec</th></tr></thead>
<tbody>
  <tr><th scope="row">AAC, MP3, FLAC</th><td>Telefony i muzyka</td><td>Tak</td><td>Tak</td></tr>
  <tr><th scope="row">Dolby Digital (AC-3)</th><td>Telewizja, DVD</td><td>Od 24H2 poza zestawem</td><td>Tak</td></tr>
  <tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>MKV i MP4</td><td>Zależy od dekodera</td><td>Tak</td></tr>
  <tr><th scope="row">DTS, DTS-HD</th><td>Blu-ray, MKV</td><td>Nie</td><td>Tak</td></tr>
  <tr><th scope="row">Dolby TrueHD</th><td>Blu-ray</td><td>Nie</td><td>Tak</td></tr>
</tbody>
</table></div>
<h2 id="ac3">Dlaczego ten sam film nie ma dźwięku tylko na jednym PC?</h2>
<p>Przy czystej instalacji Windows 11 od wersji 24H2 może zabraknąć AC-3. Aktualizacja do 24H2 zachowuje istniejący dekoder. Mogą go też dołączyć producenci komputerów.</p>
<p>Przykład: ścieżkę angielską AAC słychać, ale polskiej AC-3 nie. Zanim zmienisz ustawienia głośników, wybierz polską ścieżkę i sprawdź jej format.</p>
<h2>Dodaj brakujące dekodery</h2>
{install}
<h2>Jeśli nadal nic nie słychać</h2>
<ul>
  <li>Zmień ścieżkę w menu języków i napisów Odtwarzacza multimedialnego.</li>
  <li>Zamknij odtwarzacz całkowicie i uruchom go ponownie, aby wykrył dekodery.</li>
  <li>LibreCodec nie obsługuje chronionych filmów z płyt Blu-ray ani serwisów streamingowych.</li>
</ul>
<h2 id="decoder">Sprawdź aktywny dekoder po instalacji</h2>
<p>W folderze instalacji LibreCodec otwórz terminal i wpisz <code>.\\lcctl.exe status</code>. W sekcji AUDIO odszukaj wiersz ścieżki. Kreska w kolumnie dekodera oznacza, że go nie wykryto. Sama nazwa nie dowodzi, że film będzie działał.</p>
<p>Sprawdź plik poleceniem <code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code>, wpisując własną ścieżkę. Jeśli dekodowanie działa, otwórz odtwarzacz ponownie, sprawdź ścieżkę i głośność aplikacji. Narzędzie w przeglądarce rozpoznaje wideo, nie dźwięk.</p>
"""
}

CHECK = {
    "title": "Sprawdź format zdjęcia lub filmu: HEIC, HEVC czy H.264?",
    "description": "Rozpoznaj HEIC, JPEG lub AVIF i sprawdź, czy film MP4 albo MOV zawiera HEVC czy H.264. Przeglądarka sprawdza plik lokalnie, bez wysyłania.",
    "nav": "Rozpoznawanie formatu",
    "h1": "HEIC czy JPEG? HEVC czy H.264?",
    "link": "Sprawdź format zdjęcia lub filmu",
    "lead": "Wybierz zdjęcie lub film. Przeglądarka odczyta nagłówki pliku, zamiast zgadywać na podstawie nazwy lub rozszerzenia.",
    "select": "Wybierz plik",
    "drop": "lub upuść go tutaj",
    "private": "Plik zostaje na urządzeniu. Niczego nie wysyłasz ani nie instalujesz.",
    "noscript": "Do sprawdzenia pliku potrzebna jest nowoczesna przeglądarka z JavaScriptem. Przykład i poradniki nadal są dostępne.",
    "demo": "Przykład",
    "actual": "Twój plik",
    "reset": "Wyczyść",
    "examples": "Wypróbuj przykład",
    "codec": "Kodowanie",
    "tag": "Kod",
    "photo": "Obrazy",
    "video": "Wideo",
    "busy": "Odczytywanie nagłówków…",
    "unknown": "Nie rozpoznano formatu",
    "unreadable": "Nie można odczytać pliku",
    "single": "Wybierz jeden plik",
    "advice": {
        "heic": "Zdjęcie ma kontener HEIF i kompresję HEVC. Jeśli Zdjęcia go nie otwierają, sprawdź obsługę obu formatów.",
        "avif": "AVIF używa AV1, nie HEVC. Przed instalacją kodeka otwórz zdjęcie w aktualnej przeglądarce.",
        "heif": "Nagłówek wskazuje kontener HEIF, ale nie określa sposobu kompresji obrazu.",
        "image": "Ten format nie wymaga HEVC. Jeśli zdjęcie się nie otwiera, użyj innej przeglądarki zdjęć lub skopiuj oryginał ponownie.",
        "hevc": "Pierwsza ścieżka wideo używa HEVC (H.265). Jeśli nie ma obrazu, porównaj rozwiązania dla Windows.",
        "video": "Pierwsza ścieżka wideo używa kodeka innego niż HEVC. Jeśli widać obraz, lecz nic nie słychać, sprawdź dźwięk.",
        "container": "Rozpoznano kontener, ale nie kodek wideo. Plik może zawierać tylko dźwięk.",
        "unknown": "Nagłówki nie dają pewnej odpowiedzi lub format nie jest obsługiwany. To nie oznacza uszkodzenia pliku.",
        "unreadable": "Upewnij się, że plik jest dostępny na tym urządzeniu, i wybierz go ponownie.",
        "single": "Aby porównać kilka plików, wybieraj je pojedynczo."
    },
    "faq": [
        [
            "Jakie dane są odczytywane?",
            "Narzędzie czyta małe fragmenty o łącznym rozmiarze do 8 KiB w poszukiwaniu sygnatur i kodów formatów. Nie odtwarza, nie zmienia i nie zapisuje pliku."
        ],
        [
            "Dlaczego rozszerzenie nie wystarcza?",
            "Przy przenoszeniu zdjęcia z iPhone’a może powstać JPEG. MP4 i MOV to kontenery, a w środku może być HEVC, H.264 lub inny kodek. Sprawdzamy kopię otrzymaną przez przeglądarkę."
        ],
        [
            "Czy wynik oznacza, że plik się otworzy?",
            "Nie. W filmie sprawdzany jest tylko pierwszy opis pierwszej ścieżki wideo. Narzędzie nie testuje dźwięku, zainstalowanych kodeków ani integralności pliku. Nie obsługuje MKV i WebM."
        ]
    ]
}

WORKSHOP = {
    "index": "Poradniki według typu pliku",
    "version": "Od wersji LibreCodec 0.16.0",
    "how": "Sprawdź na swoim komputerze",
    "gallery": "Galeria testów LibreCodec",
    "pair": [
        "Przed instalacją: ikony plików z aparatów Canon i Fujifilm",
        "Po instalacji: miniatury zdjęć w tym samym folderze"
    ],
    "articles": {
        "raw": {
            "slug": "jak-otworzyc-zdjecia-raw-windows-11",
            "nav": "Zdjęcia RAW",
            "title": "Jak otworzyć pliki RAW w aplikacji Zdjęcia w Windows 11",
            "description": "Otwórz zdjęcia RAW z aparatów Canon, Nikon, Sony i Fujifilm w Windows 11. Sprawdź oryginał i dowiedz się, kiedy potrzebny jest program do wywoływania zdjęć.",
            "answer": "Nie musisz konwertować pliku RAW, żeby obejrzeć zdjęcie. Zdjęcia mogą wyświetlić gotowy obraz zapisany przez aparat w pliku. To nie jest wywoływanie danych z matrycy.",
            "steps": [
                "Skopiuj na komputer oryginalny plik CR3, NEF, ARW, RAF, ORF lub RW2. Zachowaj pliki towarzyszące.",
                "Kliknij zdjęcie prawym przyciskiem i wybierz Otwórz za pomocą → Zdjęcia. Jeśli działa, niczego nie zmieniaj.",
                "Jeśli aplikacja nie rozpoznaje formatu, zainstaluj LibreCodec, zamknij Zdjęcia i otwórz to samo ujęcie. Rozszerzenie RAW Microsoftu ma pierwszeństwo dla obsługiwanych formatów."
            ],
            "question": "Dlaczego w edytorze kolory są inne?",
            "reply": "Podgląd korzysta z ustawień aparatu. Program do wywoływania może zastosować inny profil. Ekspozycję i balans bieli ustawiaj na oryginale RAW.",
            "caption": "Test projektu: plik CR3 z aparatu Canon EOS R3 otwarty w aplikacji Zdjęcia.",
            "alt": "Aplikacja Zdjęcia wyświetla szarego robota na zdjęciu Canon EOS R3.cr3."
        },
        "proraw": {
            "slug": "apple-proraw-dng-iphone-windows",
            "nav": "Apple ProRAW",
            "title": "Jak otworzyć Apple ProRAW i DNG z iPhone’a w Windows 11",
            "description": "Zdjęcie ProRAW nie otwiera się na PC? Przenieś oryginalny DNG z iPhone’a i sprawdź, dlaczego kompresja JPEG XL ma znaczenie w nowszych plikach.",
            "answer": "Apple ProRAW ma rozszerzenie .dng, ale nie każdy DNG to ProRAW. Niektóre iPhone’y używają JPEG XL wewnątrz pliku DNG 1.7. Starszy czytnik może sobie z tym nie poradzić.",
            "steps": [
                "Przenieś niezmieniony oryginał z iPhone’a lub iCloud. Poczekaj na zakończenie pobierania.",
                "W Eksploratorze wybierz Widok → Pokaż → Rozszerzenia nazw plików. Jeżeli widzisz .jpg lub .heic, pobierz oryginał zamiast zmieniać nazwę kopii.",
                "Po instalacji LibreCodec otwórz DNG w Zdjęciach. Jeśli działa tylko starszy DNG, sprawdź nowy w edytorze zgodnym z ProRAW."
            ],
            "question": "Czy miniatura potwierdza, że to ProRAW?",
            "reply": "Nie. Inne telefony też zapisują zdjęcia DNG. Sprawdź format w Zdjęciach na iPhonie. Do obróbki danych ProRAW użyj zgodnego edytora.",
            "caption": "W folderze testowym są pliki DNG z iPhone’a 12 Pro i Nexusa 5X oraz osobna próbka DNG 1.7.",
            "alt": "Krajobraz z iPhone’a i klawiatura z Nexusa w środkowym rzędzie to dwa pliki DNG."
        },
        "camera": {
            "slug": "miniatury-cr3-nef-arw-eksplorator",
            "nav": "Miniatury RAW",
            "title": "Miniatury CR3, NEF i ARW w Eksploratorze plików Windows 11",
            "description": "Widzisz ikony zamiast zdjęć z aparatu Canon, Nikon lub Sony? Użyj pliku JPEG, aby odróżnić ustawienie Eksploratora od problemu z formatem RAW.",
            "answer": "Umieść JPEG i RAW w tym samym folderze lokalnym. Jeśli nie ma obu miniatur, sprawdź widok. Jeśli nie widać tylko RAW, sprawdź obsługę aparatu.",
            "steps": [
                "W Eksploratorze wybierz Widok → Duże ikony. Okienko podglądu to osobna funkcja.",
                "W Opcjach folderów na karcie Widok wyłącz opcję wyświetlania zawsze ikon zamiast miniatur. Pobierz pliki z chmury.",
                "Otwórz CR3, NEF albo ARW w Zdjęciach. Po instalacji LibreCodec otwórz ponownie folder i porównaj widoki."
            ],
            "question": "Dlaczego brakuje tylko zdjęć z jednego aparatu?",
            "reply": "Pod tym samym rozszerzeniem kryją się różne dane. Porównaj dwa oryginały, zapisz model aparatu i tryb fotografowania. Nie usuwaj zdjęć, aby odświeżyć miniatury.",
            "caption": "Ten sam folder przed testem i po nim. Pojawiają się zdjęcia Canon i Fujifilm. DNG z iPhone’a już wcześniej miał miniaturę. Wybierz obraz, aby go powiększyć."
        },
        "office": {
            "slug": "miniatury-word-excel-powerpoint-bez-office",
            "nav": "Miniatury Office",
            "title": "Miniatury Worda, Excela i PowerPointa bez pakietu Office",
            "description": "Wyświetl miniatury DOCX, XLSX i PPTX w Eksploratorze Windows 11 bez instalacji Office i sprawdź, dlaczego niektóre dokumenty nadal mają zwykłą ikonę.",
            "answer": "LibreCodec może pokazać początek dokumentu zamiast ikony. Nie musisz instalować Worda, Excela ani PowerPointa, aby rozpoznać plik w folderze.",
            "steps": [
                "Wybierz lokalny DOCX, XLSX lub PPTX bez hasła i porównaj go ze zdjęciem, które ma miniaturę.",
                "Włącz bardzo duże ikony w Eksploratorze. Szukaj pierwszej strony, pierwszych komórek lub slajdu, nie okienka podglądu.",
                "Jeśli nadal widzisz ikonę, porównaj dokument tego samego typu. Hasło lub uszkodzenie pliku może uniemożliwić wyświetlenie miniatury."
            ],
            "question": "Czy mogę przeczytać i edytować wszystkie strony?",
            "reply": "Nie. Miniatura pomaga wybrać plik. Formuły, układ oraz inne strony sprawdź w odpowiedniej aplikacji.",
            "caption": "Oryginalne dane z komórek A1:D4 skoroszytu testowego, nie zrzut ekranu. Pierwsze wiersze pomagają rozpoznać tabelę."
        },
        "cad": {
            "slug": "miniatury-cad-3d-step-stl-3mf",
            "nav": "CAD i 3D",
            "title": "Miniatury CAD i 3D dla STEP, STL i 3MF w Eksploratorze",
            "description": "Rozpoznawaj części i złożenia w Windows 11. Sprawdź, kiedy LibreCodec rysuje model, a kiedy potrzebuje podglądu zapisanego w programie CAD.",
            "answer": "Dla STEP i STL widok może powstać na podstawie geometrii. Niektóre formaty natywne, jak FCStd z FreeCAD, potrzebują obrazu osadzonego w dokumencie.",
            "steps": [
                "Pobierz model i powiązane części. Włącz bardzo duże ikony w Eksploratorze i porównaj plik .step lub .stp z .stl albo .3mf.",
                "Jeśli miniaturę ma tylko wyeksportowany model, sprawdź opcję zapisywania podglądu w ustawieniach programu CAD.",
                "Włącz zapisywanie miniatur w FreeCAD i zapisz kopię testową. Odśwież folder i porównaj pliki."
            ],
            "question": "Czy miniatura mówi, że część nadaje się do druku?",
            "reply": "Nie. Sprawdź jednostki, wymiary, ścianki i siatkę w programie CAD lub w slicerze. Osadzony obraz może być nieaktualny.",
            "caption": "Osadzone widoki części i złożeń z testu. Nie są to wizualizacje plików STEP.",
            "alt": "Siatka miniatur elementów mechanicznych, w tym dźwigni i obudowy."
        },
        "midi": {
            "slug": "midi-karaoke-kar-windows",
            "nav": "MIDI i karaoke",
            "title": "Jak odtworzyć MIDI i karaoke KAR z tekstem w Windows 11",
            "description": "Otwórz MID, MIDI, RMI i KAR w Odtwarzaczu multimedialnym. Sprawdź, dlaczego w jednych utworach pojawia się tekst, a w innych słychać tylko muzykę.",
            "answer": "MIDI zawiera nuty i instrukcje, a nie nagrany głos. LibreCodec używa instrumentów Windows i wyświetla słowa w rytm muzyki, jeśli są w pliku wraz z informacją o czasie.",
            "steps": [
                "Skopiuj plik .mid, .midi, .rmi lub .kar na komputer. Wybierz Otwórz za pomocą → Odtwarzacz multimedialny.",
                "Do próby wybierz KAR z zsynchronizowanym tekstem. Obserwuj podświetlony wiersz i kolejny wers.",
                "Przejdź do następnej zwrotki. Jeżeli słyszysz tylko muzykę, porównaj z innym plikiem KAR, który zawiera tekst."
            ],
            "question": "Czy mogę uzyskać słowa piosenki z MP3?",
            "reply": "Nie. Ta funkcja czyta zdarzenia tekstowe MIDI. Nie rozpoznaje mowy i nie oddziela śpiewu od instrumentów.",
            "caption": "Próba z utworem Fra Martino. Bieżący wers jest wyróżniony, a następne pozostają widoczne.",
            "alt": "Odtwarzacz pokazuje na żółto „Fra Martino” nad słowem „campanaro”."
        },
        "av2": {
            "slug": "jak-odtworzyc-av2-windows-11",
            "nav": "Wideo AV2",
            "title": "Jak odtworzyć wideo AV2 w Windows 11 i odróżnić je od AV1",
            "description": "Sprawdź kodek w pliku MP4, MKV lub WebM i otwórz AV2 za pomocą LibreCodec. Dowiedz się, dlaczego 10-bitowe nagranie może się zacinać.",
            "answer": "AV2 i AV1 to różne kodeki. Rozszerzenie .mp4 oznacza kontener, a nie kodek obrazu. LibreCodec dekoduje AV2 na procesorze za pomocą dav2d.",
            "steps": [
                "Otwórz plik w MediaInfo. W sekcji Wideo sprawdź format AV2, rozdzielczość, liczbę klatek na sekundę i głębię koloru.",
                "Po instalacji LibreCodec otwórz lokalną kopię w Odtwarzaczu multimedialnym. Poza MP4, MKV i WebM możesz spotkać IVF, OBU lub .av2.",
                "Jeśli obraz się zacina, porównaj mniejszy plik AV2 i obserwuj obciążenie procesora. Wysoka rozdzielczość i 10 bitów mogą wydłużyć czas obróbki klatki."
            ],
            "question": "Czy rozszerzenie AV1 wystarcza do AV2?",
            "reply": "Nie. Potrzebny jest dekoder AV2. Jeśli obraz jest płynny, ale nic nie słychać, sprawdź oddzielnie dźwięk.",
            "caption": "Próbka projektu: MP4 to kontener, AV2 to strumień wideo. 30 klatek nie jest miarą wydajności komputera."
        }
    }
}
