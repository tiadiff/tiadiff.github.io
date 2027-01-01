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
        "sound": "mkv-bez-dzwieku-dts-dolby",
        "jxl": "jak-otworzyc-jxl-windows-11",
        "av1": "av1-windows-11",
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

JXL = {
    "title": "Jak otworzyć pliki JXL (JPEG XL) w Windows 11 i 10",
    "description": "Obraz .jxl nie otwiera się w Windows? Sprawdź, które przeglądarki pokazują JPEG XL, kiedy wystarczy darmowe rozszerzenie Microsoftu i co działa w Windows 10.",
    "nav": "Obrazy JXL",
    "h1": "Jak otworzyć pliki JXL (JPEG XL) w Windows 11 i 10",
    "answer": "Aby obejrzeć jeden obraz, przeciągnij go do Chrome 155, Firefoksa 158 lub nowszej wersji. W aplikacji Zdjęcia i Eksploratorze plików od Windows 11 24H2 wystarczy darmowe rozszerzenie Microsoftu. W Windows 10 i starszych wersjach Windows 11 nie da się go zainstalować. Tam obsługę JPEG XL dodaje LibreCodec.",
    "check_link": "Sprawdź, czy obraz jest w JPEG XL, JPEG czy HEIC",
    "body": """
<h2>Porównanie trzech rozwiązań</h2>
<div class="table" role="region" aria-label="Obrazy JXL" tabindex="0"><table>
<thead><tr><th scope="col">Funkcja</th><th scope="col">Chrome lub Firefox</th><th scope="col">Rozszerzenie Microsoftu</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Cena</th><td>Bezpłatnie</td><td>Bezpłatnie</td><td>Bezpłatnie</td></tr>
<tr><th scope="row">Windows 11 24H2 i nowsze</th><td>Tak</td><td>Tak</td><td>Tak</td></tr>
<tr><th scope="row">Windows 10 i Windows 11 do 23H2</th><td>Tak</td><td>Nie</td><td>Tak</td></tr>
<tr><th scope="row">Otwieranie w aplikacji Zdjęcia</th><td>Nie, w przeglądarce</td><td>Tak</td><td>Tak</td></tr>
<tr><th scope="row">Miniatury w Eksploratorze</th><td>Nie</td><td>Tak</td><td>Tak</td></tr>
<tr><th scope="row">Dodaje też HEIC, HEVC i DTS</th><td>Nie</td><td>Nie</td><td>Tak</td></tr>
<tr><th scope="row">Podpis wydawcy</th><td>Tak</td><td>Tak</td><td>Jeszcze nie</td></tr>
</tbody></table></div>
<p>Edge nie pokazuje jeszcze JPEG XL. Wersja 159 pobiera plik, zamiast go otworzyć.</p>

<h2>Od Windows 11 24H2 zacznij od rozszerzenia Microsoftu</h2>
<p>Naciśnij <em>Win + R</em>, wpisz <code>winver</code> i sprawdź wersję. Od 24H2 zainstaluj <a href="https://apps.microsoft.com/detail/9mzprth5c0tb">JPEG XL Image Extension</a>, zamknij Zdjęcia i otwórz je ponownie. Jeśli obrazy się wyświetlają, nie potrzebujesz niczego więcej.</p>

<h2>W Windows 10 lub starszym Windows 11 dodaj LibreCodec</h2>
{install}
<p>Otwórz obraz w aplikacji Zdjęcia i sprawdź miniaturę w Eksploratorze plików. Testy automatyczne działają w Windows 11 i Windows Server. Jeśli w Windows 10 jakiś obraz się nie otwiera, <a href="{repo}/issues">daj nam znać</a>.</p>

<h2>Jeśli obraz nadal się nie otwiera</h2>
<ul>
<li><strong>Nie zmieniaj rozszerzenia na <code>.jpg</code>.</strong> Zmieni się nazwa, ale nie format pliku.</li>
<li><strong>Sprawdź, co to za plik.</strong> <a href="{check}">Narzędzie do rozpoznawania formatu</a> wykrywa JPEG XL w przeglądarce, bez wysyłania obrazu.</li>
<li><strong>Wyloguj się z Windows i zaloguj ponownie,</strong> jeśli zaraz po instalacji brakuje miniatur.</li>
</ul>
""",
    "faq": [
        ("Czy JXL to to samo co JPEG?", "Nie. JPEG XL to nowszy format. Plik JPEG można zapisać w JXL bez żadnych strat, ale programy, które znają tylko JPEG, go nie odczytają."),
        ("Czy mogę zamienić obraz JXL na JPEG?", "Tak. Otwórz go w aplikacji Zdjęcia i użyj polecenia <em>Zapisz jako</em>. LibreCodec tylko otwiera pliki, nie zapisuje ich."),
        ("Mam już rozszerzenie Microsoftu. Czy potrzebuję LibreCodec?", "Do JPEG XL nie. Przyda się do tego, czego rozszerzenie nie obejmuje, np. zdjęć HEIC, filmów HEVC i dźwięku DTS."),
    ],
    "sources": [
        ("Microsoft Store: JPEG XL Image Extension", "https://apps.microsoft.com/detail/9mzprth5c0tb"),
        ("Chrome for Developers: JPEG XL w Chrome (po angielsku)", "https://developer.chrome.com/blog/jpeg-xl-in-chrome"),
        ("Firefox 158: informacje o wydaniu (po angielsku)", "https://www.firefox.com/en-US/firefox/158.0/releasenotes/"),
        ("JPEG XL: nowości o Windows, Chrome i Firefoksie (po angielsku)", "https://jpegxl.com/news/"),
    ],
}

AV1 = {
    "title": "Jak odtworzyć film AV1 w Windows 11 i 10",
    "description": "Film AV1 nie działa w Windows? Sprawdź kodek, porównaj rozszerzenie Microsoftu, VLC i LibreCodec oraz dowiedz się, czy Twoja karta graficzna dekoduje AV1.",
    "nav": "Filmy AV1",
    "h1": "Jak odtworzyć film AV1 w Windows 11 i 10",
    "answer": "Najpierw spróbuj otworzyć film, bo niektóre komputery mają już dekoder AV1. Jeśli go brakuje, doda go darmowe rozszerzenie Microsoftu ze sklepu, a VLC ma własny. LibreCodec dodaje AV1 bez użycia sklepu, razem z HEVC i DTS.",
    "check_link": "Sprawdź, czy film MP4 lub MOV używa AV1 czy HEVC",
    "body": """
<h2>Czy to na pewno AV1?</h2>
<p>Rozszerzenie pliku tego nie mówi. Plik <code>.mp4</code>, <code>.mkv</code> lub <code>.webm</code> może zawierać AV1, HEVC, VP9 albo H.264. <a href="{check}">Narzędzie do rozpoznawania formatu</a> odczytuje w przeglądarce pliki MP4 i MOV. Pliki MKV i WebM otwórz w programie <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a> i sprawdź pole <em>Format</em> w sekcji <em>Wideo</em>.</p>

<h2>Porównanie trzech rozwiązań</h2>
<div class="table" role="region" aria-label="Filmy AV1" tabindex="0"><table>
<thead><tr><th scope="col">Funkcja</th><th scope="col">Rozszerzenie Microsoftu</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Cena</th><td>Bezpłatnie</td><td>Bezpłatnie</td><td>Bezpłatnie</td></tr>
<tr><th scope="row">Odtwarzacz i Zdjęcia</th><td>Tak</td><td>Tylko w VLC</td><td>Tak</td></tr>
<tr><th scope="row">Miniatury w Eksploratorze</th><td>Tak</td><td>Nie</td><td>Tak</td></tr>
<tr><th scope="row">Instalacja bez Microsoft Store</th><td>Nie</td><td>Tak</td><td>Tak</td></tr>
<tr><th scope="row">HEVC, DTS, ProRes i inne</th><td>Nie</td><td>W VLC</td><td>Tak</td></tr>
<tr><th scope="row">Podpis wydawcy</th><td>Tak</td><td>Tak</td><td>Jeszcze nie</td></tr>
</tbody></table></div>
<p>Jeśli brakuje Ci tylko AV1, zacznij od <a href="https://apps.microsoft.com/detail/9mvzqvxjbq9v">AV1 Video Extension</a>. Do jednego filmu wystarczy <a href="https://www.videolan.org/vlc/">VLC</a>.</p>

<h2>Jak dodać AV1 do Windows za pomocą LibreCodec</h2>
{install}
<p>Zamknij Odtwarzacz multimedialny i otwórz film ponownie.</p>

<h2 id="graphics-card">Które karty graficzne dekodują AV1</h2>
<p>Z jedną z nich film nie obciąża procesora:</p>
<ul>
<li><strong>Intel:</strong> grafika zintegrowana procesorów Core od 11. generacji oraz karty Arc.</li>
<li><strong>NVIDIA:</strong> GeForce RTX serii 30 i nowsze.</li>
<li><strong>AMD:</strong> Radeon RX serii 6000 i nowsze, z wyjątkiem RX 6400 i RX 6500 XT.</li>
</ul>
<p>LibreCodec pokaże też, co potrafi Twój komputer. W folderze instalacji otwórz terminal, wpisz <code>.\\lcctl.exe status</code> i poszukaj <code>av1</code> w sekcji <strong>GPU DECODING</strong>.</p>

<h2>Gdy film się zacina</h2>
<p>Bez odpowiedniej karty pracuje procesor. Film 4K z 60 klatkami na sekundę może być za trudny dla starszego modelu: poszukaj wersji 1080p. Jeśli karta jest odpowiednia, najpierw zaktualizuj jej sterownik.</p>
""",
    "faq": [
        ("Czy AV1 i AVIF to to samo?", "To spokrewnione formaty. AV1 kompresuje wideo, a AVIF to format obrazów oparty na tej samej metodzie. LibreCodec otwiera oba."),
        ("Czy LibreCodec pomaga przy AV1 na stronach internetowych?", "W Firefoksie tak: jeśli karta graficzna zna AV1, to ona pracuje zamiast procesora. Chrome ma własny dekoder."),
        ("Czy można przekonwertować film?", "Tak. Darmowy HandBrake zapisze go w H.264. Zajmuje to czas i nieco obniża jakość, więc zachowaj oryginał."),
    ],
    "sources": [
        ("Microsoft: kodeki obsługiwane przez Windows (po angielsku)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: dodatkowe kodeki ze sklepu (po angielsku)", "https://support.microsoft.com/en-us/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("Intel: AV1 od 11. generacji (po angielsku)", "https://www.intel.com/content/www/us/en/support/articles/000092831/graphics.html"),
        ("NVIDIA: AV1 w GeForce RTX 30 (po angielsku)", "https://www.nvidia.com/en-us/geforce/news/rtx-30-series-av1-decoding/"),
        ("AMD: Radeon RX 6500 XT, bez dekodowania AV1 (po angielsku)", "https://www.amd.com/en/products/graphics/desktops/radeon/6000-series/amd-radeon-rx-6500-xt.html"),
    ],
}

CHECK = {
    "title": "Sprawdź format zdjęcia lub filmu: HEIC, HEVC czy H.264?",
    "description": "Czy plik MP4 lub MOV zawiera wideo w formacie AV1, HEVC czy H.264? Rozpoznaj też JPEG XL, JPEG, HEIC i AVIF w przeglądarce, bez wysyłania pliku.",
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
        "av1": "Pierwsza ścieżka wideo używa kodeka AV1. Jego oznaczenie to av01 z cyfrą zero. Podobne oznaczenie avc1 wskazuje na H.264.",
        "jxl": "To obraz w formacie JPEG XL. Zmiana rozszerzenia z .jxl na .jpg nie przekształci go w plik JPEG.",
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
