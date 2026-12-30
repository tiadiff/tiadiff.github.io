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
<ol class="steps">
  <li><strong>Scarica lo ZIP</strong> e scegli <em>Estrai tutto</em>.</li>
  <li><strong>Avvia <code>install.cmd</code></strong> nella nuova cartella e consenti le modifiche.</li>
  <li><strong>Chiudi e riapri le app</strong> che devono usare i nuovi formati.</li>
</ol>
<div class="note">
  <p><strong>Windows ti avviserà,</strong> perché LibreCodec non è ancora firmato. Scegli <em>Ulteriori informazioni</em> e poi <em>Esegui comunque</em>.</p>
  <p>Se è attivo il <em>Controllo intelligente delle app</em>, LibreCodec viene bloccato. Lascia attiva quella protezione e usa uno degli altri modi.</p>
</div>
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
    "formats_title": "Che cosa apre",
    "formats": [
        ("Video", "HEVC (H.265) e AV1, anche in HDR, VVC, VP9, MPEG-2, VC-1, H.264 a 10 bit"),
        ("Da videocamere e montaggio", "ProRes, DNxHD e DNxHR, CineForm, HEVC e H.264 in 4:2:2, file MXF"),
        ("Foto e immagini", "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG e altre, con le miniature in Esplora file"),
        ("Audio", "Dolby Digital, TrueHD, DTS e DTS-HD, Opus e AAC multicanale, Monkey's Audio, DSD"),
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
    "description": "Windows 11 dice che il formato non è supportato, 0xC00D5212? Perché i video HEVC non si vedono e tre modi per aprirli. Due sono gratuiti.",
    "nav": "Vedere i video HEVC",
    "h1": "Come vedere i video HEVC (H.265) su Windows 11",
    "answer": "Windows non ha un decoder per HEVC, il formato che iPhone, droni e action cam usano per il 4K. Puoi comprare l'estensione di Microsoft a circa un euro, usare un lettore con i suoi codec come VLC, oppure installare LibreCodec, che è gratuito e aggiunge HEVC a Windows stesso.",
    "body": """
<h2>Che cosa significa l'errore</h2>
<p>Il Lettore multimediale dice che l'elemento è codificato in un formato non supportato, con il codice <code>0xC00D5212</code>. Foto chiede un'estensione. Il file è quasi certamente a posto: Windows lo ha aperto, ma non ha un decoder per il video che c'è dentro.</p>
<p>Il codice <code>0xC00D36C4</code> è un altro caso. Windows non ha proprio riconosciuto il tipo di file. LibreCodec aiuta anche qui, se è uno dei <a href="{home}#formats">circa 280 tipi che conosce</a>. Altrimenti il download potrebbe essere incompleto.</p>

<h2>Tre modi a confronto</h2>
<div class="table"><table>
<thead><tr><th></th><th>Estensione di Microsoft</th><th>VLC</th><th>LibreCodec</th></tr></thead>
<tbody>
<tr><th>Prezzo</th><td>Circa 1 euro</td><td>Gratis</td><td>Gratis</td></tr>
<tr><th>Funziona in Lettore multimediale e Foto</th><td>Sì</td><td>No, in VLC</td><td>Sì</td></tr>
<tr><th>Apre le foto dell'iPhone in Foto</th><td>Sì, con l'estensione HEIF gratuita</td><td>No</td><td>Sì</td></tr>
<tr><th>Miniature in Esplora file</th><td>Sì</td><td>No</td><td>Sì</td></tr>
<tr><th>HEVC nelle pagine web con Edge</th><td>Sì</td><td>No</td><td>No</td></tr>
<tr><th>Audio DTS, ProRes e altri</th><td>No</td><td>Sì, in VLC</td><td>Sì</td></tr>
<tr><th>Firmato da un'azienda conosciuta</th><td>Sì</td><td>Sì</td><td>Non ancora</td></tr>
</tbody></table></div>
<p><strong>Per un solo video, subito,</strong> VLC è il più rapido. <strong>Per tutti i video e le foto del telefono</strong> è più comodo un decoder dentro Windows, perché lo può usare ogni app.</p>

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
        ("Microsoft: i codec inclusi in Windows (in inglese)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: Foto non può visualizzare questo tipo di file (in inglese)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: file HEIF e HEVC sui dispositivi Apple", "https://support.apple.com/it-it/116944"),
    ],
}

HEIC = {
    "title": "Come aprire le foto HEIC su Windows 11 e 10 gratis",
    "description": "Le foto dell'iPhone non si aprono sul PC? Perché Windows chiede un'estensione, come aprire i file HEIC gratis e come avere foto in JPEG dall'iPhone.",
    "nav": "Aprire le foto HEIC",
    "h1": "Come aprire le foto HEIC su Windows 11 e 10",
    "answer": "HEIC è il formato in cui l'iPhone salva le foto. L'immagine dentro è compressa con HEVC, perciò a Foto servono due pezzi: le Estensioni per immagini HEIF di Microsoft, gratuite, e un decoder per HEVC, che Microsoft vende a circa un euro. LibreCodec sostituisce gratis il pezzo a pagamento, e funziona anche senza l'altro.",
    "body": """
<h2>Prima di tutto, prova</h2>
<p>Fai doppio clic su una foto. Alcuni PC hanno già tutti e due i pezzi, perché li ha inclusi il produttore. Se Foto chiede un'estensione o mostra un errore, continua a leggere.</p>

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
    "title": "Video senza audio su Windows 11: DTS, Dolby Digital e TrueHD",
    "description": "Il video si vede ma non si sente? Windows 11 non ha decoder per DTS e TrueHD, e dalla versione 24H2 nemmeno per Dolby Digital. Come risolvere gratis.",
    "nav": "Video senza audio",
    "h1": "Il video si vede su Windows 11, ma non si sente",
    "answer": "L'audio di molti film è in DTS, Dolby TrueHD o Dolby Digital (AC-3). Windows non ha un decoder per i primi due, e dalla versione 24H2 di Windows 11 non include più quello per Dolby Digital. LibreCodec li aggiunge tutti e tre, gratis. Li riproduce anche un lettore con i suoi codec, come VLC.",
    "body": """
<h2>Assicurati che sia il codec</h2>
<p>Prova un altro video, o della musica. Se non si sentono nemmeno quelli, guarda il volume e il dispositivo di uscita. Se è muto solo questo file, manca un decoder. Il programma gratuito MediaInfo dice quale: guarda <em>Formato</em> nella sezione <em>Audio</em>.</p>

<h2>Quale audio conosce Windows 11</h2>
<div class="table"><table>
<thead><tr><th>Formato</th><th>Dove si trova</th><th>Windows 11 da solo</th><th>Con LibreCodec</th></tr></thead>
<tbody>
<tr><th>AAC, MP3, FLAC</th><td>Telefoni, web, musica</td><td>Sì</td><td>Sì</td></tr>
<tr><th>Dolby Digital (AC-3)</th><td>Registrazioni TV, DVD, film</td><td>Non incluso dalla 24H2</td><td>Sì</td></tr>
<tr><th>DTS, DTS-HD</th><td>Film da Blu-ray, file <code>.mkv</code></td><td>No</td><td>Sì</td></tr>
<tr><th>Dolby TrueHD</th><td>Film da Blu-ray</td><td>No</td><td>Sì</td></tr>
</tbody></table></div>
<p>Microsoft spiega che molti produttori di PC aggiungono da soli il decoder per Dolby Digital. Per questo un film può sentirsi su un PC e restare muto su un altro con lo stesso Windows.</p>

<h2>Aggiungi i decoder che mancano</h2>
{install}
<p>Riapri il film nel Lettore multimediale. Adesso l'audio dovrebbe esserci.</p>

<h2>Se è ancora muto</h2>
<ul>
<li><strong>Scegli un'altra traccia audio.</strong> I film in più lingue ne hanno diverse: cerca il pulsante per lingue e sottotitoli nel Lettore multimediale.</li>
<li><strong>Chiudi del tutto il lettore</strong> e riaprilo. Cerca i nuovi decoder solo in quel momento.</li>
<li><strong>I film protetti</strong> dei Blu-ray e dei servizi di streaming non funzionano con LibreCodec.</li>
</ul>
""",
    "faq": [
        ("Perché prima di reinstallare Windows si sentiva?", "I PC aggiornati alla versione 24H2 di solito conservano il decoder per Dolby Digital. Una nuova installazione non lo ha."),
        ("Posso convertire l'audio?", "Sì. HandBrake, che è gratuito, può creare una copia del film con l'audio in AAC. Ci vuole tempo per ogni film."),
        ("Funziona anche con le registrazioni TV?", "Sì. LibreCodec ne mostra anche i sottotitoli, televideo compreso, che Windows tralascia."),
    ],
    "sources": [
        ("Microsoft: i codec inclusi in Windows (in inglese)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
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
