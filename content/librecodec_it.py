"""LibreCodec pages in Italian."""

LANGUAGE = {
    "code": "it",
    "html": "it",
    "og": "it_IT",
    "name": "Italiano",
    "hint": "Questa pagina c'è anche in italiano.",
    "slugs": {
        "home": "",
        "check": "riconosci-formato",
        "hevc": "hevc-windows-11",
        "heic": "aprire-heic-windows-11",
        "sound": "video-senza-audio-dts-dolby",
    },
}

COMMON = {
    "navigation": "Percorso",
    "skip": "Vai al contenuto",
    "guides": "Guide",
    "source": "Codice sorgente",
    "languages": "Lingua",
    "download": "Scarica LibreCodec",
    "download_short": "Scarica",
    "download_note": "ZIP gratuito, {size} MB, per Windows 11 e 10 a 64 bit",
    "version": "Versione {version}",
    "copy": "Copia",
    "copied": "Copiato",
    "short_answer": "In breve",
    "questions": "Domande",
    "more_guides": "Altre guide",
    "checked": "Verificato il {date}",
    "sources": "Fonti",
    "footer_licence": "Open source con licenza MIT. Contiene FFmpeg, dav1d, libjxl e altri programmi, ognuno con la sua licenza.",
    "footer_patents": "Alcuni formati, soprattutto HEVC, sono coperti da brevetti in certi paesi. LibreCodec non comprende licenze sui brevetti: verifica se te ne serve una prima di inserirlo in un prodotto.",
    "footer_trademark": "LibreCodec non è legato a Microsoft, ad Apple o ai proprietari dei formati. I loro nomi servono solo a dire con che cosa funziona.",
    "footer_problem": "Segnala un file che non si apre",
    "footer_projects": "Gli altri programmi di tiadiff",
}

INSTALL = """
<div class="note"><p>LibreCodec non è firmato. Prima di avviare il programma, <a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.it.md#installazione">verifica la provenienza del pacchetto</a>. Se Windows ne blocca l’esecuzione, non disattivare le protezioni.</p></div>
<ol class="steps">
  <li><strong>Scarica lo ZIP</strong> e scegli <em>Estrai tutto</em>.</li>
  <li><strong>Avvia <code>install.cmd</code></strong> nella nuova cartella e consenti le modifiche.</li>
  <li><strong>Chiudi e riapri le app</strong> che devono usare i nuovi formati.</li>
</ol>
"""

HOME = {
    "title": "LibreCodec: codec HEVC, HEIC e AV1 gratis per Windows 11 e 10",
    "description": "Apri video HEVC, foto HEIC, AV1, DTS e centinaia di altri formati nelle app di Windows che usi già. Gratuito, open source, e si aggiorna da solo.",
    "h1": "HEVC, HEIC e AV1 nelle app di Windows che usi già",
    "lead": "LibreCodec aggiunge i decoder che mancano a Windows. Così Lettore multimediale, Foto ed Esplora file aprono le foto dell'iPhone, i video in 4K e i film che restavano muti. È gratuito e open source, e si tiene aggiornato da solo.",
    "demo_label": "Gli stessi file, prima e dopo",
    "demo_alone": "Windows da solo",
    "demo_with": "Con LibreCodec",
    "demo": [
        ("IMG_4021.HEIC", "Foto HEIC", "Serve un'estensione", "Si apre"),
        ("drone-4k.mp4", "Video HEVC", "Manca il codec", "Si vede"),
        ("film.mkv", "Audio DTS", "Nessun suono", "Si sente"),
        ("A001_C003.mov", "Apple ProRes", "Manca il codec", "Si vede"),
        ("poster.jxl", "JPEG XL", "Serve un'estensione", "Si apre"),
        ("tv.ts", "Registrazione TV", "Niente sottotitoli", "Con i sottotitoli"),
    ],
    "demo_note": "Su un PC senza codec aggiuntivi. Alcuni produttori ne includono qualcuno.",
    "proof_title": "Quanti file in più",
    "proof_text": "Gli sviluppatori di FFmpeg conservano una raccolta di file difficili e rari. Il motore del Lettore multimediale di Windows 11 è stato provato con 3.912 di questi, tra filmati e suoni.",
    "proof_alone": "Windows da solo",
    "proof_with": "Con LibreCodec 0.15.0",
    "proof_note": "Con i file di un computer normale, Windows da solo va molto meglio di così. <a href=\"{repo}/blob/main/CHANGELOG.md\">Come è stato misurato</a>.",
    "sound_link": "Controlla la traccia audio se il video è muto",
    "formats_title": "Che cosa apre",
    "formats": [
        ("Video", "HEVC (H.265) e AV1, anche in HDR, VVC, VP9, MPEG-2, VC-1, H.264 a 10 bit"),
        ("Da videocamere e montaggio", "ProRes, DNxHD e DNxHR, CineForm, HEVC e H.264 in 4:2:2, file MXF"),
        ("Foto e immagini", "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG e altre, con le miniature in Esplora file"),
        ("Audio", "Dolby Digital (AC-3), Dolby Digital Plus (E-AC-3), TrueHD, DTS e DTS-HD, Opus e AAC multicanale, Monkey's Audio, DSD"),
        ("Sottotitoli", "Televideo e DVB delle registrazioni TV, compresa la pagina 777 di Rai e Mediaset, Blu-ray, DVD e WebVTT"),
        ("File interrotti e vecchi", "Registrazioni interrotte di OBS Studio, RealMedia, video Flash e circa 280 tipi di file che Windows non conosce"),
    ],
    "install_title": "Installalo",
    "install_other_title": "Oppure con un solo comando",
    "install_other": "In PowerShell, questo comando scarica l'ultima versione, la controlla e la installa:",
    "install_remove": "Per toglierlo, cerca <strong>HEVC, HEIC, &amp; More LibreCodec</strong> in <em>Impostazioni &gt; App</em>. Non lascia niente.",
    "limits_title": "Da sapere prima di installarlo",
    "limits": [
        "<strong>Edge</strong> riproduce HEVC nelle pagine web solo con l'estensione di Microsoft. Chrome e Opera hanno il loro decoder. Firefox usa LibreCodec, se la scheda grafica sa decodificare HEVC.",
        "<strong>I film protetti</strong> dei Blu-ray e dei servizi di streaming non si vedono.",
        "<strong>I PC con Snapdragon</strong> non sono supportati. Serve un processore Intel o AMD.",
        "<strong>Apre i file, non li converte.</strong>",
        "<strong>Per un solo film</strong> forse non ti serve: anche VLC è gratuito, e ha i suoi codec.",
    ],
    "updates_title": "Si tiene aggiornato da solo",
    "updates": "Una volta al giorno Windows cerca su GitHub una nuova versione stabile, la controlla e la installa, senza finestre né domande. Se la connessione ha un limite di dati aspetta, e puoi anche disattivarlo. Le versioni prima della 0.15.0 non sanno ancora farlo: installaci sopra quella nuova, una volta sola.",
    "faq": [
        ("LibreCodec è davvero gratuito?", "Sì. Il codice sorgente è pubblico, con licenza MIT. Niente pubblicità, niente account e nessuna versione a pagamento."),
        ("È sicuro?", "Ogni versione la compila GitHub dal codice sorgente pubblico, e Microsoft Defender la controlla prima che esca. Chiunque può <a href=\"{repo}/blob/main/README.it.md#installazione\">verificare che un download venga da lì</a>. Non ha ancora la firma di un'azienda, perciò Windows mostra un avviso."),
        ("Mi servono ancora le Estensioni video HEVC del Microsoft Store?", "Non per Lettore multimediale, Foto ed Esplora file. Ti servono per i video HEVC nelle pagine web con Edge. Se sono installate, Windows continua a usare prima quelle."),
        ("Quale Windows serve?", "Windows 11 a 64 bit, oppure Windows 10 dalla versione 1809."),
    ],
}

HEVC = {
    "title": "Come vedere i video HEVC (H.265) su Windows 11 gratis",
    "description": "Un video MP4 o MOV non si apre su Windows 11? Verifica se usa HEVC, interpreta gli errori 0xC00D5212 e 0xC00D36C4 e confronta tre soluzioni.",
    "nav": "Vedere i video HEVC",
    "h1": "Come vedere i video HEVC (H.265) su Windows 11",
    "answer": "MP4 e MOV sono contenitori: il video potrebbe usare HEVC (H.265) oppure H.264. Se è HEVC, prova prima a riprodurlo. Se funziona già, non installare nulla. Altrimenti puoi usare VLC per quel video oppure aggiungere un decoder alle app di Windows.",
    "check_link": "Scopri se il tuo MP4 o MOV usa HEVC o H.264",
    "body": """
<h2>Errori 0xC00D5212 e 0xC00D36C4: qual è la differenza?</h2>
<p><code>0xC00D5212</code> · Durante la riproduzione Windows non trova un decoder adatto. Il codice da solo non identifica HEVC. Se il video si vede ma è muto, controlla prima la <a href="/librecodec/it/video-senza-audio-dts-dolby/">traccia audio</a>.</p>
<p><code>0xC00D36C4</code> · Windows non riconosce il tipo di flusso. Confronta la dimensione con l’originale e, se la copia è incompleta, ripetila. Se il file è integro, verifica i <a href="{home}#formats">formati supportati</a>.</p>

<h2>Tre modi a confronto</h2>
<div class="table"><table>
<thead><tr><th></th><th>Estensione di Microsoft</th><th>VLC</th><th>LibreCodec</th></tr></thead>
<tbody>
<tr><th>Prezzo</th><td>Prezzo sullo Store</td><td>Gratis</td><td>Gratis</td></tr>
<tr><th>Funziona in Lettore multimediale e Foto</th><td>Sì</td><td>No, in VLC</td><td>Sì</td></tr>
<tr><th>Apre le foto dell'iPhone in Foto</th><td>Sì, con l'estensione HEIF gratuita</td><td>No</td><td>Sì</td></tr>
<tr><th>Miniature in Esplora file</th><td>Sì</td><td>No</td><td>Sì</td></tr>
<tr><th>HEVC nelle pagine web con Edge</th><td>Sì</td><td>No</td><td>No</td></tr>
<tr><th>Audio DTS, ProRes e altri</th><td>No</td><td>Sì, in VLC</td><td>Sì</td></tr>
<tr><th>Firmato da un'azienda conosciuta</th><td>Sì</td><td>Sì</td><td>Non ancora</td></tr>
</tbody></table></div>
<p>Per un singolo filmato puoi provare <a href="https://www.videolan.org/vlc/">VLC</a>, che usa i suoi decoder. Per aprire gli stessi file nelle app di Windows, confronta le <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">estensioni Microsoft</a> con LibreCodec. Il prezzo dello Store può variare.</p>

<h2>Aggiungi HEVC a Windows con LibreCodec</h2>
{install}
<p>Adesso un doppio clic riproduce il video nel Lettore multimediale, ed Esplora file ne mostra la miniatura.</p>

<h2>Se un video in 4K va a scatti</h2>
<p>LibreCodec usa la scheda grafica quando questa sa decodificare il video, e il processore quando non lo sa fare. Quasi tutte le schede degli ultimi anni conoscono l'HEVC di telefoni e droni. Le videocamere invece registrano spesso in 4:2:2, che molte schede NVIDIA e AMD non conoscono. In quel caso può pensarci la grafica integrata di un processore Intel, se è attiva. La pagina <a href="{repo}/blob/main/docs/troubleshooting.md">Troubleshooting</a>, in inglese, spiega come scoprirlo.</p>

<h2>HEVC nelle pagine web</h2>
<ul>
<li><strong>Chrome e Opera</strong> lo riproducono da soli, se la scheda grafica sa decodificarlo.</li>
<li><strong>Firefox</strong> lo riproduce con LibreCodec, alla stessa condizione.</li>
<li><strong>Edge</strong> accetta solo l'estensione di Microsoft.</li>
</ul>
""",
    "faq": [
        ("Perché l'iPhone registra in HEVC?", "Perché i file sono più piccoli a parità di qualità. Per registrare in H.264 da ora in poi, sull'iPhone apri <em>Impostazioni &gt; Fotocamera &gt; Formati</em> e scegli <em>Più compatibile</em>."),
        ("Posso convertire i video?", "Sì. HandBrake, che è gratuito, li trasforma in H.264. Ci vuole tempo, e si perde un po' di qualità."),
        ("Funziona su Windows 10?", "Sì, dalla versione 1809, a 64 bit."),
    ],
    "sources": [
        ("Microsoft: codici di errore di Media Foundation (in inglese)", "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"),
        ("Microsoft: i codec inclusi in Windows (in inglese)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: Foto non può visualizzare questo tipo di file (in inglese)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: file HEIF e HEVC sui dispositivi Apple", "https://support.apple.com/it-it/116944"),
    ],
}

HEIC = {
    "title": "Come aprire le foto HEIC su Windows 11 e 10 gratis",
    "description": "Come aprire le foto HEIC dell’iPhone su Windows 11 o 10. Distingui HEIC da JPEG, verifica le estensioni di Foto e conserva l’originale.",
    "nav": "Aprire le foto HEIC",
    "h1": "Come aprire le foto HEIC su Windows 11 e 10",
    "answer": "Apri una foto con l’app Foto. Se si vede, non serve altro. Se compare una richiesta di estensione, controlla il formato della copia sul PC: durante il trasferimento l’iPhone può averla convertita in JPEG.",
    "check_link": "Controlla se una foto è HEIC, JPEG o AVIF",
    "body": """
<h2>Perché Foto chiede un’estensione video per una foto?</h2>
<p>In un file HEIC il contenitore è HEIF e l’immagine è compressa con HEVC. Per questo Microsoft indica <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">due estensioni, HEIF e HEVC</a>. Potresti averle già. Se il file è JPEG, installare HEVC non risolve il problema.</p>

<h2>Apri le foto HEIC con LibreCodec</h2>
{install}
<p>Ora le foto HEIC si aprono in Foto, ed Esplora file ne mostra le miniature. Lo stesso vale per AVIF e JPEG XL, che sempre più siti usano.</p>

<h2>Se hai solo poche foto</h2>
<ul>
<li><strong>Copiale con il cavo.</strong> L'iPhone può trasformarle in JPEG durante la copia. Lo fa quando in fondo a <em>Impostazioni &gt; App &gt; Foto</em> è scelto <em>Automatico</em>.</li>
<li><strong>Scatta in JPEG da ora in poi.</strong> Sull'iPhone apri <em>Impostazioni &gt; Fotocamera &gt; Formati</em> e scegli <em>Più compatibile</em>. I file sono più grandi.</li>
<li><strong>Attento ai convertitori online.</strong> Funzionano, ma le tue foto finiscono sul server di qualcun altro.</li>
</ul>

<h2>Se una foto non si apre ancora</h2>
<ul>
<li>Chiudi del tutto Foto e riaprila.</li>
<li>Esci da Windows e rientra, soprattutto se LibreCodec lo ha installato un altro utente del PC.</li>
<li>Controlla il file: una foto copiata a metà non si apre da nessuna parte.</li>
</ul>
<p>Se resta chiusa anche così, <a href="{repo}/issues">segnalacelo</a>. Di 466 foto HEIC e AVIF di telefoni, fotocamere e raccolte di prova non se ne aprono solo sette, rovinate apposta.</p>
""",
    "faq": [
        ("Che differenza c'è tra HEIC e HEIF?", "HEIF è il contenitore, come una scatola per immagini. Un file HEIC è una di queste scatole con immagini in HEVC. Un file AVIF è la stessa idea con AV1."),
        ("Posso salvare una foto HEIC in JPEG?", "Sì. Aprila in Foto e usa <em>Salva con nome</em>. LibreCodec apre i file, ma non li salva."),
        ("Si perde qualità?", "No. La foto viene solo letta, e il file resta com'è."),
    ],
    "sources": [
        ("Microsoft: Foto non può visualizzare questo tipo di file (in inglese)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: file HEIF e HEVC sui dispositivi Apple", "https://support.apple.com/it-it/116944"),
    ],
}

SOUND = {
    "title": "Video senza audio su Windows 11: AC-3, E-AC-3 e DTS",
    "description": "Il video MKV o MP4 si vede ma non si sente? Verifica la traccia AC-3, E-AC-3 o DTS e scopri perché Dolby Digital può mancare su Windows 11 24H2.",
    "nav": "Video senza audio",
    "h1": "Il video si vede su Windows 11, ma non si sente",
    "answer": "Se anche la musica è muta, controlla volume e uscita audio. Se succede solo con un filmato, prova un’altra traccia. Un decoder mancante è una possibilità, non l’unica causa.",
    "body": """
<h2>Come riconoscere la traccia audio</h2>
<p>Apri il file in <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a>. Nella sezione <em>Audio</em> leggi il campo <em>Formato</em> della traccia selezionata, non quello della sezione Video. MP4 e MKV indicano il contenitore, non il codec audio.</p>

<h2>Quale audio conosce Windows 11</h2>
<div class="table" role="region" aria-label="Video senza audio" tabindex="0"><table>
<thead><tr><th scope="col">Formato</th><th scope="col">Dove si trova</th><th scope="col">Windows 11 da solo</th><th scope="col">Con LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">AAC, MP3, FLAC</th><td>Telefoni, web, musica</td><td>Sì</td><td>Sì</td></tr>
<tr><th scope="row">Dolby Digital (AC-3)</th><td>Registrazioni TV, DVD, film</td><td>Non di serie dalla 24H2</td><td>Sì</td></tr>
<tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>File MKV e MP4</td><td>Dipende dai decoder installati</td><td>Sì</td></tr>
<tr><th scope="row">DTS, DTS-HD</th><td>Film da Blu-ray, file <code>.mkv</code></td><td>No</td><td>Sì</td></tr>
<tr><th scope="row">Dolby TrueHD</th><td>Film da Blu-ray</td><td>No</td><td>Sì</td></tr>
</tbody></table></div>

<h2 id="ac3">Perché lo stesso video è muto solo su un PC?</h2>
<p>Da Windows 11 24H2, in un’installazione pulita può mancare il decoder AC-3. L’aggiornamento alla 24H2 lo conserva se era già presente. Anche il produttore del PC può averlo preinstallato.</p>
<p>Un esempio: un film ha una traccia inglese in AAC e una italiana in AC-3. Se senti quella inglese, gli altoparlanti funzionano. Seleziona quella italiana e controllane il formato prima di cambiare le impostazioni.</p>

<h2>Aggiungi i decoder che mancano</h2>
{install}
<p>Riapri il film nel Lettore multimediale. Adesso l'audio dovrebbe esserci.</p>

<h2>Se è ancora muto</h2>
<ul>
<li><strong>Scegli un'altra traccia audio.</strong> I film in più lingue ne hanno diverse: cerca il pulsante per lingue e sottotitoli nel Lettore multimediale.</li>
<li><strong>Chiudi del tutto il lettore</strong> e riaprilo. Cerca i nuovi decoder solo in quel momento.</li>
<li><strong>I film protetti</strong> dei Blu-ray e dei servizi di streaming non funzionano con LibreCodec.</li>
</ul>

<h2 id="decoder">Controlla il decoder attivo dopo l’installazione</h2>
<p>Apri il terminale nella cartella di installazione di LibreCodec ed esegui <code>.\\lcctl.exe status</code>. Sotto <strong>AUDIO</strong> cerca la riga della traccia. Un trattino nella colonna del decoder indica che lo strumento non ne ha trovato uno. Un nome, da solo, non garantisce che il file si apra.</p>
<p>Per provare il file, esegui <code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code> sostituendo il percorso con il tuo. Se l’audio viene decodificato, riapri il lettore e verifica la traccia e il volume dell’app. Il riconoscitore nel browser identifica il video, non le tracce audio.</p>
""",
    "faq": [
        ("AC3 ed EAC3 sono la stessa cosa?", "No. AC3 o AC-3 indica Dolby Digital. EAC3, E-AC-3 o DD+ indica Dolby Digital Plus. LibreCodec decodifica entrambi. L’estensione del file non dice quale traccia hai selezionato."),
        ("Posso convertire l'audio?", "Sì. HandBrake, che è gratuito, può creare una copia del film con l'audio in AAC. Ci vuole tempo per ogni film."),
        ("Funziona anche con le registrazioni TV?", "Sì. LibreCodec ne mostra anche i sottotitoli, televideo compreso, che Windows tralascia."),
    ],
    "sources": [
        ("Microsoft: i codec inclusi in Windows (in inglese)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: AC-3 e Windows 11 24H2", "https://support.microsoft.com/it-it/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("LibreCodec: come identificare il decoder attivo (in inglese)", "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"),
    ],
}


# The file format checker runs locally in the browser.
CHECK = {
    "title": "Riconosci il formato di foto e video: HEIC, HEVC o H.264?",
    "description": "Scopri se una foto è HEIC, JPEG o AVIF e se il tuo MP4 o MOV usa HEVC o H.264. Il controllo avviene nel browser, senza inviare il file.",
    "nav": "Riconosci il formato",
    "h1": "HEIC o JPEG? HEVC o H.264?",
    "link": "Controlla il formato di una foto o di un video",
    "lead": "Scegli una foto o un video. Il browser legge le intestazioni del file, non si affida al nome o all’estensione.",
    "select": "Scegli un file",
    "drop": "oppure trascinalo qui",
    "private": "Il file resta sul dispositivo. Nessun invio, nessuna installazione.",
    "noscript": "Per controllare un file serve JavaScript in un browser recente. Puoi comunque leggere l’esempio e le guide.",
    "demo": "Esempio",
    "actual": "Il tuo file",
    "reset": "Azzera",
    "examples": "Prova un esempio",
    "codec": "Codifica",
    "tag": "Sigla",
    "photo": "Immagini",
    "video": "Video",
    "busy": "Lettura in corso…",
    "unknown": "Formato non riconosciuto",
    "unreadable": "Lettura non riuscita",
    "single": "Scegli un solo file",
    "advice": {
        "heic": "La foto usa il contenitore HEIF e la codifica HEVC. Se Foto di Windows non la apre, controlla che supporti entrambi.",
        "avif": "AVIF usa AV1, non HEVC. Prova ad aprire la foto con un browser aggiornato prima di installare un codec.",
        "heif": "La sigla indica il contenitore HEIF, ma non basta per stabilire come è compressa l’immagine.",
        "image": "Per questo formato non serve HEVC. Se l’immagine non si apre, prova un altro visualizzatore o ricopia l’originale.",
        "hevc": "La prima traccia video usa HEVC, detto anche H.265. Se non vedi le immagini, confronta le opzioni per Windows.",
        "video": "La prima traccia video indica una codifica diversa da HEVC. Se vedi le immagini ma non senti nulla, controlla l’audio.",
        "container": "Il contenitore è noto, ma il codec video non è identificabile. Il file potrebbe contenere solo audio.",
        "unknown": "Le intestazioni non bastano o il formato non è supportato. Questo non significa che il file sia danneggiato.",
        "unreadable": "Controlla che il file sia disponibile sul dispositivo e selezionalo di nuovo.",
        "single": "Per confrontare più file selezionali uno alla volta."
    },
    "faq": [
        [
            "Cosa viene letto?",
            "La pagina legge al massimo 8 KiB a piccoli blocchi. Cerca le firme delle immagini e le sigle dei formati. Non riproduce il contenuto, non lo modifica e non conserva il file."
        ],
        [
            "Perché non basta l’estensione?",
            "Una foto dell’iPhone può diventare JPEG durante il trasferimento. MP4 e MOV sono contenitori: il video può usare HEVC, H.264 o altri codec. Il controllo riguarda la copia ricevuta dal browser."
        ],
        [
            "Il risultato mi dice se il file si aprirà?",
            "No. Per i video viene letta solo la prima descrizione della prima traccia video. Il controllo non verifica l’audio, i codec installati o l’integrità del file. MKV e WebM non sono inclusi."
        ]
    ]
}

WORKSHOP = {
    "index": "Guide per tipo di file",
    "version": "Da LibreCodec 0.16.0",
    "how": "Prova sul tuo PC",
    "gallery": "Galleria delle prove di LibreCodec",
    "pair": [
        "Prima: icone generiche per i file Canon e Fujifilm",
        "Dopo: miniature delle foto nella stessa cartella"
    ],
    "articles": {
        "raw": {
            "slug": "aprire-foto-raw-windows-11",
            "nav": "Foto RAW",
            "title": "Come aprire le foto RAW in Windows 11 con Foto",
            "description": "Apri foto RAW di Canon, Nikon, Sony e Fujifilm in Foto su Windows 11. Verifica il file originale e scopri quando serve un programma di sviluppo.",
            "answer": "Per guardare un RAW non devi convertirlo. Foto può mostrare l’immagine che la fotocamera ha salvato dentro il file. Non è lo stesso che sviluppare i dati del sensore.",
            "steps": [
                "Copia sul PC un originale, per esempio CR3, NEF, ARW, RAF, ORF o RW2. Conserva anche gli eventuali file associati.",
                "Fai clic destro sulla foto e scegli Apri con → Foto. Se si apre già, non devi sostituire il componente che funziona.",
                "Se il formato non è riconosciuto, installa LibreCodec, chiudi Foto e riapri lo stesso scatto. L’estensione RAW di Microsoft mantiene la precedenza sui formati che conosce."
            ],
            "question": "Perché i colori sono diversi da quelli dell’editor?",
            "reply": "L’anteprima incorpora le scelte della fotocamera. Il programma di sviluppo può applicare un altro profilo. Per regolare esposizione e bilanciamento del bianco lavora sul RAW originale.",
            "caption": "Prova del progetto: un file CR3 della Canon EOS R3 aperto in Foto.",
            "alt": "Foto mostra un robot grigio nello scatto Canon EOS R3.cr3."
        },
        "proraw": {
            "slug": "aprire-apple-proraw-dng-windows",
            "nav": "Apple ProRAW",
            "title": "Come aprire Apple ProRAW e DNG di iPhone su Windows 11",
            "description": "Una foto ProRAW non si apre sul PC? Trasferisci il DNG originale da iPhone e distingui il formato dalla compressione JPEG XL dei DNG recenti.",
            "answer": "Apple ProRAW usa l’estensione .dng, ma non tutti i DNG sono ProRAW. Alcuni iPhone usano JPEG XL all’interno di un DNG 1.7: un lettore per DNG meno recenti può non bastare.",
            "steps": [
                "Trasferisci l’originale non modificato dall’iPhone o da iCloud. Attendi il download completo prima di provare Foto.",
                "In Esplora file scegli Visualizza → Mostra → Estensioni nomi file. Se vedi .jpg o .heic, recupera l’originale anziché rinominare la copia.",
                "Apri il DNG in Foto con LibreCodec installato. Se un vecchio DNG funziona e quello nuovo no, prova lo stesso originale in un editor compatibile con ProRAW."
            ],
            "question": "La miniatura conferma che il file è ProRAW?",
            "reply": "No. Anche altri telefoni creano DNG. Verifica il formato indicato in Foto sull’iPhone. Per modificare i dati ProRAW usa un editor che li supporti.",
            "caption": "Nella cartella di prova convivono un DNG di iPhone 12 Pro, uno del Nexus 5X e un campione DNG 1.7: sono file diversi.",
            "alt": "Riga centrale di Esplora file: paesaggio dell’iPhone e tastiera del Nexus, entrambi DNG."
        },
        "camera": {
            "slug": "miniature-cr3-nef-arw-esplora-file",
            "nav": "Miniature RAW",
            "title": "Miniature CR3, NEF e ARW in Esplora file su Windows 11",
            "description": "Vedi solo icone per gli scatti Canon, Nikon o Sony? Distingui un’impostazione di Esplora file da un problema di formato usando una foto JPEG.",
            "answer": "Metti un JPEG e un RAW nella stessa cartella locale. Se mancano entrambe le miniature, controlla prima la visualizzazione; se manca solo il RAW, verifica il supporto della fotocamera.",
            "steps": [
                "In Esplora file scegli Visualizza → Icone grandi. Il riquadro di anteprima laterale è un comando diverso.",
                "In Opzioni → Visualizzazione disattiva l’opzione che mostra sempre le icone e mai le anteprime. Verifica che le foto siano scaricate.",
                "Prova ad aprire il CR3, NEF o ARW in Foto. Dopo l’installazione di LibreCodec riapri la cartella e confrontala con la precedente."
            ],
            "question": "Perché mancano solo le foto di una fotocamera?",
            "reply": "La stessa estensione può contenere dati diversi a seconda del modello. Confronta due originali, annota modello e modalità di scatto e non cancellare i file per rigenerare le miniature.",
            "caption": "Prima e dopo nella stessa cartella di prova: cambiano le foto Canon e Fujifilm. Il DNG di iPhone aveva già una miniatura. Seleziona una schermata per ingrandirla."
        },
        "office": {
            "slug": "miniature-word-excel-powerpoint-senza-office",
            "nav": "Miniature Office",
            "title": "Miniature di Word, Excel e PowerPoint senza Office su Windows 11",
            "description": "Visualizza le miniature DOCX, XLSX e PPTX in Esplora file senza installare Office. Distingui una miniatura da un documento aperto in lettura.",
            "answer": "LibreCodec può mostrare il contenuto iniziale di un documento al posto dell’icona generica. Non è necessario installare Word, Excel o PowerPoint per riconoscere il file nella cartella.",
            "steps": [
                "Scegli un DOCX, XLSX o PPTX locale non protetto. Confrontalo con una foto che mostra già la miniatura.",
                "In Esplora file attiva le icone molto grandi. Cerca la prima pagina, le prime celle o la prima diapositiva, non il riquadro di anteprima.",
                "Se vedi ancora un’icona, confronta un secondo documento dello stesso tipo. Un file danneggiato o protetto da password può non mostrare nulla."
            ],
            "question": "Posso leggere e modificare tutte le pagine?",
            "reply": "No. La miniatura serve a scegliere il file. Per controllare formule, impaginazione e altre pagine aprilo in un’applicazione compatibile.",
            "caption": "Dati reali del foglio di prova, non una schermata: le celle A1:D4 aiutano a riconoscere la tabella anche a colpo d’occhio."
        },
        "cad": {
            "slug": "miniature-cad-step-stl-3mf-windows",
            "nav": "CAD e modelli 3D",
            "title": "Miniature CAD e 3D: STEP, STL e 3MF in Esplora file",
            "description": "Riconosci parti e assiemi su Windows 11. Capisci quando LibreCodec disegna il modello e quando legge una miniatura salvata dal programma CAD.",
            "answer": "Per un file STEP o STL si può ricavare la vista dalla geometria. Per alcuni formati nativi, come FCStd di FreeCAD, occorre invece un’immagine salvata nel documento.",
            "steps": [
                "Scarica il modello e le eventuali parti collegate. In Esplora file scegli Icone molto grandi e confronta un file .step o .stp con un .stl o .3mf.",
                "Se l’esportazione ha una miniatura ma il file nativo no, controlla nelle preferenze del CAD se salva l’anteprima nel documento.",
                "In FreeCAD attiva il salvataggio della miniatura e salva una copia di prova. Aggiorna la cartella e confronta le due versioni."
            ],
            "question": "La miniatura basta per decidere se il pezzo è stampabile?",
            "reply": "No. Verifica unità, quote, pareti e integrità del modello nel CAD o nello slicer. Una vista incorporata può anche risalire a un salvataggio precedente.",
            "caption": "Componenti e assiemi del test con immagini incorporate. Non sono rendering STEP.",
            "alt": "Griglia di miniature con un braccio, un involucro e diversi componenti meccanici."
        },
        "midi": {
            "slug": "riprodurre-midi-karaoke-kar-windows",
            "nav": "MIDI e karaoke",
            "title": "Riprodurre MIDI e karaoke KAR in Windows 11 con testo a tempo",
            "description": "Apri file MID, MIDI, RMI e KAR in Lettore multimediale. Scopri perché alcuni brani mostrano le parole sincronizzate e altri solo la musica.",
            "answer": "Un MIDI contiene note e istruzioni, non una voce registrata. LibreCodec usa gli strumenti di Windows e mostra le parole a tempo se sono presenti nel file.",
            "steps": [
                "Copia un file .mid, .midi, .rmi o .kar sul PC e scegli Apri con → Lettore multimediale.",
                "Per provare il karaoke scegli un KAR con testo sincronizzato. Osserva la riga evidenziata e quella che viene dopo.",
                "Sposta il cursore a un’altra strofa. Se la musica continua senza testo, confronta il brano con un KAR di cui conosci il contenuto."
            ],
            "question": "Posso ottenere il testo di una canzone MP3?",
            "reply": "No. Questa funzione legge gli eventi di testo nel file MIDI. Non trascrive l’audio e non separa la voce dagli strumenti.",
            "caption": "Prova con Fra Martino: la prima riga è evidenziata, quelle successive restano visibili.",
            "alt": "In Lettore multimediale, «Fra Martino» è in giallo sopra «campanaro»."
        },
        "av2": {
            "slug": "riprodurre-video-av2-windows-11",
            "nav": "Video AV2",
            "title": "Come riprodurre video AV2 su Windows 11 e distinguerli da AV1",
            "description": "Controlla il codec di un MP4, MKV o WebM e apri un video AV2 con LibreCodec. Verifica perché la riproduzione a 10 bit può andare a scatti.",
            "answer": "AV2 è un codec diverso da AV1. L’estensione .mp4 indica il contenitore, non il codec video. LibreCodec decodifica AV2 via software con dav2d.",
            "steps": [
                "Apri il file in MediaInfo e leggi la sezione Video. Controlla che il formato sia AV2 e annota risoluzione, fotogrammi al secondo e profondità di colore.",
                "Prova una copia locale con Lettore multimediale dopo aver installato LibreCodec. Oltre a MP4, MKV e WebM puoi incontrare IVF, OBU e .av2.",
                "Se il video scatta, confronta un campione AV2 più piccolo e osserva il carico della CPU. Risoluzioni elevate e 10 bit possono richiedere più tempo per fotogramma."
            ],
            "question": "L’estensione AV1 basta anche per AV2?",
            "reply": "No. Serve un decoder AV2. Se il filmato è fluido ma muto, controlla separatamente il formato della traccia audio.",
            "caption": "Campione di prova del progetto: il contenitore è MP4, il flusso video è AV2. I 30 fotogrammi non sono un test di velocità del PC."
        }
    }
}
