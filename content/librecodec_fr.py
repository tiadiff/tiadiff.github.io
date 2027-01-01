"""LibreCodec pages in French."""

LANGUAGE = {
    "code": "fr",
    "html": "fr",
    "og": "fr_FR",
    "name": "Français",
    "hint": "Cette page existe aussi en français.",
    "slugs": {
        "home": "",
        "check": "identifier-format",
        "hevc": "hevc-windows-11",
        "heic": "ouvrir-heic-windows-11",
        "sound": "video-sans-son-dts-dolby",
        "jxl": "ouvrir-jxl-windows-11",
        "av1": "av1-windows-11",
    },
}

COMMON = {
    "navigation": "Fil d’Ariane",
    "skip": "Aller au contenu",
    "guides": "Guides",
    "source": "Code source",
    "languages": "Langue",
    "download": "Télécharger LibreCodec",
    "download_short": "Télécharger",
    "download_note": "ZIP gratuit, {size} Mo, pour Windows 11 et 10 en 64 bits",
    "version": "Version {version}",
    "copy": "Copier",
    "copied": "Copié",
    "short_answer": "En bref",
    "questions": "Questions",
    "more_guides": "Autres guides",
    "checked": "Vérifié le {date}",
    "sources": "Sources",
    "footer_licence": "Logiciel libre sous licence MIT. Il contient FFmpeg, dav1d, libjxl et d'autres logiciels, chacun avec sa licence.",
    "footer_patents": "Certains formats, surtout HEVC, sont couverts par des brevets dans certains pays. LibreCodec ne comprend aucune licence de brevet : vérifiez si vous en avez besoin avant de l'intégrer à un produit.",
    "footer_trademark": "LibreCodec n'est pas lié à Microsoft, à Apple ni aux propriétaires des formats. Leurs noms servent seulement à dire avec quoi il fonctionne.",
    "footer_problem": "Signaler un fichier qui ne s'ouvre pas",
    "footer_projects": "Les autres programmes de tiadiff",
}

INSTALL = """
<div class="note"><p>LibreCodec n’est pas signé. <a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.md#installation">Vérifiez la provenance du fichier</a> avant de lancer l’installation. Si Windows bloque le programme, laissez les protections activées.</p></div>
<ol class="steps">
  <li><strong>Téléchargez le ZIP</strong> et choisissez <em>Extraire tout</em>.</li>
  <li><strong>Lancez <code>install.cmd</code></strong> dans le nouveau dossier et autorisez les modifications.</li>
  <li><strong>Fermez puis rouvrez les applications</strong> qui doivent utiliser les nouveaux formats.</li>
</ol>
"""

HOME = {
    "title": "LibreCodec : codecs HEVC, HEIC et AV1 gratuits pour Windows",
    "description": "Ouvrez les vidéos HEVC, les photos HEIC, l'AV1, le DTS et des centaines d'autres formats dans vos applications Windows. Gratuit, libre, et il se met à jour seul.",
    "h1": "HEVC, HEIC et AV1 dans les applications Windows que vous utilisez déjà",
    "lead": "LibreCodec ajoute les décodeurs qui manquent à Windows. Lecteur multimédia, Photos et l'Explorateur de fichiers ouvrent alors les photos d'iPhone, les vidéos 4K et les films qui restaient muets. Il est gratuit et libre, et il se met à jour tout seul.",
    "demo_label": "Les mêmes fichiers, avant et après",
    "demo_alone": "Windows seul",
    "demo_with": "Avec LibreCodec",
    "demo": [
        ("IMG_4021.HEIC", "Photo HEIC", "Extension requise", "S'ouvre"),
        ("drone-4k.mp4", "Vidéo HEVC", "Codec manquant", "Se lit"),
        ("film.mkv", "Son DTS", "Aucun son", "Avec le son"),
        ("A001_C003.mov", "Apple ProRes", "Codec manquant", "Se lit"),
        ("poster.jxl", "JPEG XL", "Extension requise", "S'ouvre"),
        ("tv.ts", "Enregistrement TV", "Sans sous-titres", "Avec sous-titres"),
    ],
    "demo_note": "Sur un PC sans codecs supplémentaires. Certains fabricants en fournissent quelques-uns.",
    "proof_title": "Combien de fichiers en plus",
    "proof_text": "Les développeurs de FFmpeg conservent une collection de fichiers difficiles et rares. Le moteur du Lecteur multimédia de Windows 11 a été essayé avec 3 912 d'entre eux, vidéos et sons.",
    "proof_alone": "Windows seul",
    "proof_with": "Avec LibreCodec 0.15.0",
    "proof_note": "Avec les fichiers d'un ordinateur ordinaire, Windows seul s'en sort bien mieux. <a href=\"{repo}/blob/main/CHANGELOG.md\">La méthode de mesure</a> (en anglais).",
    "sound_link": "Vérifier la piste audio d’une vidéo muette",
    "formats_title": "Ce qu'il ouvre",
    "formats": [
        ("Vidéo", "HEVC (H.265) et AV1, aussi en HDR, VVC, VP9, MPEG-2, VC-1, H.264 en 10 bits"),
        ("Caméras et montage", "ProRes, DNxHD et DNxHR, CineForm, HEVC et H.264 en 4:2:2, fichiers MXF"),
        ("Photos et images", "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG et d'autres, avec les miniatures dans l'Explorateur de fichiers"),
        ("Son", "Dolby Digital (AC-3), Dolby Digital Plus (E-AC-3), TrueHD, DTS et DTS-HD, Opus et AAC multicanal, Monkey's Audio, DSD"),
        ("Sous-titres", "Télétexte et DVB des enregistrements TV, Blu-ray et DVD, WebVTT"),
        ("Fichiers interrompus ou anciens", "Enregistrements interrompus d'OBS Studio, RealMedia, vidéo Flash et environ 280 types de fichiers que Windows ne connaît pas"),
    ],
    "install_title": "L'installer",
    "install_other_title": "Ou avec une seule commande",
    "install_other": "Dans PowerShell, cette commande télécharge la dernière version, la vérifie et l'installe :",
    "install_remove": "Pour le retirer, cherchez <strong>HEVC, HEIC, &amp; More LibreCodec</strong> dans <em>Paramètres &gt; Applications</em>. Il ne laisse rien derrière lui.",
    "limits_title": "À savoir avant de l'installer",
    "limits": [
        "<strong>Edge</strong> ne lit le HEVC des pages web qu'avec l'extension de Microsoft. Chrome et Opera ont leur propre décodeur. Firefox utilise LibreCodec, si votre carte graphique sait décoder le HEVC.",
        "<strong>Les films protégés</strong> des Blu-ray et des services de streaming ne se lisent pas.",
        "<strong>Les PC avec Snapdragon</strong> ne sont pas pris en charge. Il faut un processeur Intel ou AMD.",
        "<strong>Il ouvre les fichiers, il ne les convertit pas.</strong>",
        "<strong>Pour un seul film,</strong> vous n'en avez peut-être pas besoin : VLC est gratuit lui aussi, et il a ses propres codecs.",
    ],
    "updates_title": "Il se met à jour tout seul",
    "updates": "Une fois par jour, Windows cherche une nouvelle version stable sur GitHub, la vérifie et l'installe, sans fenêtre ni question. Si votre connexion est limitée, il attend, et vous pouvez désactiver cette fonction. Les versions antérieures à la 0.15.0 ne savent pas encore le faire : installez la nouvelle par-dessus, une seule fois.",
    "faq": [
        ("LibreCodec est-il vraiment gratuit ?", "Oui. Le code source est public, sous licence MIT. Pas de publicité, pas de compte, pas de version payante."),
        ("Est-ce sûr ?", "GitHub compile chaque version à partir du code public, et Microsoft Defender la vérifie avant sa publication. Chacun peut <a href=\"{repo}#installation\">contrôler qu'un téléchargement vient bien de là</a> (en anglais). Il n'est pas encore signé par une entreprise, c'est pourquoi Windows affiche un avertissement."),
        ("Ai-je encore besoin des Extensions vidéo HEVC du Microsoft Store ?", "Pas pour Lecteur multimédia, Photos et l'Explorateur de fichiers. Il vous les faut pour les vidéos HEVC des pages web dans Edge. Si elles sont installées, Windows continue de les utiliser en premier."),
        ("Quelle version de Windows faut-il ?", "Windows 11 en 64 bits, ou Windows 10 à partir de la version 1809."),
    ],
}

HEVC = {
    "title": "Lire les vidéos HEVC (H.265) sur Windows 11 gratuitement",
    "description": "Un MP4 ou MOV ne se lit pas sous Windows 11 ? Vérifiez si la vidéo utilise HEVC, distinguez les erreurs 0xC00D5212 et 0xC00D36C4 et comparez trois solutions.",
    "nav": "Lire les vidéos HEVC",
    "h1": "Lire les vidéos HEVC (H.265) sur Windows 11",
    "answer": "MP4 et MOV sont des conteneurs. La vidéo peut utiliser HEVC (H.265) ou H.264. Lancez d’abord la lecture. Si elle fonctionne, inutile d’installer quoi que ce soit. Sinon, pour une vidéo HEVC, essayez VLC ou ajoutez un décodeur aux applications Windows.",
    "check_link": "Vérifiez si votre vidéo MP4 ou MOV utilise HEVC ou H.264",
    "body": """
<h2>Que signifient les erreurs 0xC00D5212 et 0xC00D36C4 ?</h2>
<p><code>0xC00D5212</code> · Windows ne trouve pas de décodeur adapté. Ce code ne permet pas à lui seul de conclure que la vidéo utilise HEVC. Si vous voyez l’image sans entendre le son, vérifiez la <a href="/librecodec/fr/video-sans-son-dts-dolby/">piste audio</a>.</p>
<p><code>0xC00D36C4</code> · Windows ne reconnaît pas le type de flux. Comparez la taille avec celle du fichier original et recopiez-le si le transfert est incomplet. Sinon, consultez les <a href="{home}#formats">formats pris en charge</a>.</p>

<h2>Trois solutions comparées</h2>
<div class="table"><table>
<thead><tr><th></th><th>Extension de Microsoft</th><th>VLC</th><th>LibreCodec</th></tr></thead>
<tbody>
<tr><th>Prix</th><td>Voir le prix dans le Store</td><td>Gratuit</td><td>Gratuit</td></tr>
<tr><th>Marche dans Lecteur multimédia et Photos</th><td>Oui</td><td>Non, dans VLC</td><td>Oui</td></tr>
<tr><th>Ouvre les photos d'iPhone dans Photos</th><td>Oui, avec l'extension HEIF gratuite</td><td>Non</td><td>Oui</td></tr>
<tr><th>Miniatures dans l'Explorateur de fichiers</th><td>Oui</td><td>Non</td><td>Oui</td></tr>
<tr><th>HEVC des pages web dans Edge</th><td>Oui</td><td>Non</td><td>Non</td></tr>
<tr><th>Son DTS, ProRes et autres</th><td>Non</td><td>Oui, dans VLC</td><td>Oui</td></tr>
<tr><th>Signé par une entreprise connue</th><td>Oui</td><td>Oui</td><td>Pas encore</td></tr>
</tbody></table></div>
<p>Pour une seule vidéo, essayez <a href="https://www.videolan.org/vlc/">VLC</a>, qui utilise ses propres décodeurs. Pour les applications Windows, comparez les <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">extensions de Microsoft</a> à LibreCodec. Le prix dans le Store peut varier.</p>

<h2>Ajouter le HEVC à Windows avec LibreCodec</h2>
{install}
<p>Un double-clic lit maintenant la vidéo dans Lecteur multimédia, et l'Explorateur de fichiers affiche sa miniature.</p>

<h2>Si une vidéo 4K saccade</h2>
<p>LibreCodec utilise la carte graphique quand elle sait décoder la vidéo, et le processeur sinon. Presque toutes les cartes de ces dernières années connaissent le HEVC des téléphones et des drones. Les caméras, elles, enregistrent souvent en 4:2:2, que beaucoup de cartes NVIDIA et AMD ne connaissent pas. La partie graphique d'un processeur Intel peut alors s'en charger, si elle est activée. La page <a href="{repo}/blob/main/docs/troubleshooting.md">Troubleshooting</a>, en anglais, explique comment le savoir.</p>

<h2>Le HEVC dans les pages web</h2>
<ul>
<li><strong>Chrome et Opera</strong> le lisent d'eux-mêmes, si votre carte graphique sait le décoder.</li>
<li><strong>Firefox</strong> le lit avec LibreCodec, à la même condition.</li>
<li><strong>Edge</strong> n'accepte que l'extension de Microsoft.</li>
</ul>
""",
    "faq": [
        ("Pourquoi mon iPhone enregistre-t-il en HEVC ?", "Parce que les fichiers sont plus petits à qualité égale. Pour enregistrer désormais en H.264, ouvrez sur l'iPhone <em>Réglages &gt; Appareil photo &gt; Formats</em> et choisissez <em>Le plus compatible</em>."),
        ("Puis-je plutôt convertir les vidéos ?", "Oui. HandBrake, qui est gratuit, les transforme en H.264. Cela prend du temps, et un peu de qualité se perd."),
        ("Est-ce que cela marche sur Windows 10 ?", "Oui, à partir de la version 1809, en 64 bits."),
    ],
    "sources": [
        ("Microsoft : codes d’erreur de Media Foundation (en anglais)", "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"),
        ("Microsoft : les codecs inclus dans Windows (en anglais)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft : Photos ne peut pas afficher ce type de fichier (en anglais)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple : fichiers HEIF et HEVC sur les appareils Apple", "https://support.apple.com/fr-fr/116944"),
    ],
}

HEIC = {
    "title": "Ouvrir les photos HEIC sur Windows 11 et 10 gratuitement",
    "description": "Ouvrez les photos HEIC de votre iPhone sous Windows 11 ou 10. Vérifiez si la copie est déjà en JPEG et quelles extensions utilise Photos.",
    "nav": "Ouvrir les photos HEIC",
    "h1": "Ouvrir les photos HEIC sur Windows 11 et 10",
    "answer": "Ouvrez une image dans Photos sous Windows. Si elle s’affiche, vous n’avez rien à ajouter. Si Photos réclame une extension, vérifiez le format de la copie sur le PC : l’iPhone a pu la convertir en JPEG pendant le transfert.",
    "check_link": "Vérifiez si votre photo est au format HEIC, JPEG ou AVIF",
    "body": """
<h2>Pourquoi Photos demande-t-il une extension vidéo pour une image ?</h2>
<p>Un fichier HEIC contient une image compressée en HEVC dans un conteneur HEIF. Microsoft indique donc <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">deux extensions, HEIF et HEVC</a>. Elles sont peut-être déjà installées. Pour un JPEG, ajouter HEVC ne résoudra pas le problème.</p>

<h2>Ouvrir les photos HEIC avec LibreCodec</h2>
{install}
<p>Les photos HEIC s'ouvrent maintenant dans Photos, et l'Explorateur de fichiers affiche leurs miniatures. C'est aussi vrai pour l'AVIF et le JPEG XL, que de plus en plus de sites utilisent.</p>

<h2>Si vous n'avez que quelques photos</h2>
<ul>
<li><strong>Copiez-les avec le câble.</strong> L'iPhone peut les convertir en JPEG au passage. Il le fait quand <em>Automatique</em> est choisi tout en bas de <em>Réglages &gt; Apps &gt; Photos</em>.</li>
<li><strong>Prenez désormais vos photos en JPEG.</strong> Sur l'iPhone, ouvrez <em>Réglages &gt; Appareil photo &gt; Formats</em> et choisissez <em>Le plus compatible</em>. Les fichiers sont plus gros.</li>
<li><strong>Attention aux convertisseurs en ligne.</strong> Ils marchent, mais vos photos partent sur le serveur de quelqu'un d'autre.</li>
</ul>

<h2>Si une photo ne s'ouvre toujours pas</h2>
<ul>
<li>Fermez complètement Photos et rouvrez-la.</li>
<li>Déconnectez-vous de Windows puis reconnectez-vous, surtout si quelqu'un d'autre a installé LibreCodec sur ce PC.</li>
<li>Vérifiez le fichier : une photo copiée à moitié ne s'ouvre nulle part.</li>
</ul>
<p>Si elle reste fermée malgré tout, <a href="{repo}/issues">dites-le-nous</a>. Sur 466 photos HEIC et AVIF de téléphones, d'appareils photo et de collections de test, seules sept ne s'ouvrent pas, et elles sont abîmées exprès.</p>
""",
    "faq": [
        ("Quelle est la différence entre HEIC et HEIF ?", "HEIF est le conteneur, comme une boîte pour des images. Un fichier HEIC est une de ces boîtes avec des images en HEVC. Un fichier AVIF, c'est la même idée avec AV1."),
        ("Puis-je enregistrer une photo HEIC en JPEG ?", "Oui. Ouvrez-la dans Photos et utilisez <em>Enregistrer sous</em>. LibreCodec ouvre les fichiers, il ne les enregistre pas."),
        ("Perd-on de la qualité ?", "Non. La photo est seulement lue, et le fichier reste tel quel."),
    ],
    "sources": [
        ("Microsoft : Photos ne peut pas afficher ce type de fichier (en anglais)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple : fichiers HEIF et HEVC sur les appareils Apple", "https://support.apple.com/fr-fr/116944"),
    ],
}

SOUND = {
    "title": "Vidéo sans son sous Windows 11 : AC-3, E-AC-3 et DTS",
    "description": "Votre vidéo MKV ou MP4 reste muette ? Vérifiez la piste AC-3, E-AC-3 ou DTS et découvrez pourquoi Dolby Digital peut manquer sous Windows 11 24H2.",
    "nav": "Vidéo sans son",
    "h1": "La vidéo se lit sur Windows 11, mais sans le son",
    "answer": "Si la musique est également muette, vérifiez le volume et la sortie audio. Si une seule vidéo est concernée, essayez une autre piste. L’absence de décodeur n’est qu’une des causes possibles.",
    "body": """
<h2>Comment identifier la piste audio</h2>
<p>Ouvrez le fichier dans <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a>. Consultez le champ <em>Format</em> dans la section <em>Audio</em> de la piste sélectionnée et non dans la section Vidéo. MP4 et MKV sont des conteneurs, pas des codecs audio.</p>

<h2>Les sons que connaît Windows 11</h2>
<div class="table" role="region" aria-label="Vidéo sans son" tabindex="0"><table>
<thead><tr><th scope="col">Format</th><th scope="col">Où on le trouve</th><th scope="col">Windows 11 seul</th><th scope="col">Avec LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">AAC, MP3, FLAC</th><td>Télé&shy;phones, web, musique</td><td>Oui</td><td>Oui</td></tr>
<tr><th scope="row">Dolby Digital (AC-3)</th><td>Enregis&shy;trements TV, DVD, films</td><td>Absent par défaut depuis 24H2</td><td>Oui</td></tr>
<tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>Fichiers MKV et MP4</td><td>Selon les décodeurs installés</td><td>Oui</td></tr>
<tr><th scope="row">DTS, DTS-HD</th><td>Films Blu-ray, fichiers <code>.mkv</code></td><td>Non</td><td>Oui</td></tr>
<tr><th scope="row">Dolby TrueHD</th><td>Films Blu-ray</td><td>Non</td><td>Oui</td></tr>
</tbody></table></div>

<h2 id="ac3">Pourquoi le même film reste-t-il muet sur un seul PC ?</h2>
<p>Depuis Windows 11 24H2, le décodeur AC-3 peut manquer après une nouvelle installation. Une mise à niveau vers 24H2 le conserve s’il était déjà présent. Certains fabricants de PC le préinstallent aussi.</p>
<p>Exemple : la piste anglaise d’un film est en AAC et la piste française en AC-3. Si vous entendez la version anglaise, les haut-parleurs fonctionnent. Choisissez la piste française et vérifiez son format avant de modifier les réglages.</p>

<h2>Ajouter les décodeurs manquants</h2>
{install}
<p>Rouvrez le film dans Lecteur multimédia. Le son devrait être là.</p>

<h2>S'il reste muet</h2>
<ul>
<li><strong>Choisissez une autre piste sonore.</strong> Les films en plusieurs langues en ont plusieurs : cherchez le bouton des langues et des sous-titres dans Lecteur multimédia.</li>
<li><strong>Fermez complètement le lecteur</strong> et rouvrez-le. Il ne cherche les nouveaux décodeurs qu'à ce moment-là.</li>
<li><strong>Les films protégés</strong> des Blu-ray et des services de streaming ne marchent pas avec LibreCodec.</li>
</ul>

<h2 id="decoder">Vérifier le décodeur actif après l’installation</h2>
<p>Ouvrez un terminal dans le dossier d’installation de LibreCodec et lancez <code>.\\lcctl.exe status</code>. Dans <strong>AUDIO</strong>, cherchez le format de la piste. Un tiret dans la colonne du décodeur indique que l’outil n’en a trouvé aucun. La présence d’un décodeur ne garantit pas la lecture de ce fichier.</p>
<p>Testez le fichier avec <code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code> en remplaçant le chemin par le vôtre. Si le son est décodé, relancez le lecteur et vérifiez la piste et le volume de l’application. L’outil du navigateur reconnaît le format vidéo, pas les pistes audio.</p>
""",
    "faq": [
        ("AC3 et EAC3 désignent-ils le même format ?", "Non. AC3 ou AC-3 désigne Dolby Digital. EAC3, E-AC-3 ou DD+ désigne Dolby Digital Plus. LibreCodec décode les deux. L’extension du fichier n’indique pas quelle piste est sélectionnée."),
        ("Puis-je plutôt convertir le son ?", "Oui. HandBrake, qui est gratuit, peut créer une copie du film avec le son en AAC. Il faut du temps pour chaque film."),
        ("Est-ce que cela marche avec les enregistrements TV ?", "Oui. LibreCodec affiche même leurs sous-titres, télétexte compris, que Windows laisse de côté."),
    ],
    "sources": [
        ("Microsoft : les codecs inclus dans Windows (en anglais)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft : AC-3 et Windows 11 24H2", "https://support.microsoft.com/fr-fr/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("LibreCodec : identifier le décodeur actif (en anglais)", "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"),
    ],
}

JXL = {
    "title": "Ouvrir les fichiers JXL (JPEG XL) sur Windows 11 et 10",
    "description": "Une image .jxl ne s’ouvre pas sous Windows ? Voyez quels navigateurs l’affichent, quand l’extension gratuite de Microsoft suffit et que faire sous Windows 10.",
    "nav": "Ouvrir les images JXL",
    "h1": "Ouvrir les fichiers JXL (JPEG XL) sur Windows 11 et 10",
    "answer": "Pour voir une seule image, faites-la glisser dans Chrome 155 ou Firefox 158, ou dans une version plus récente. Pour Photos et l’Explorateur de fichiers, l’extension gratuite de Microsoft suffit à partir de Windows 11 24H2. Elle ne s’installe ni sur Windows 10 ni sur les versions antérieures de Windows 11. Là, c’est LibreCodec qui ajoute le JPEG XL.",
    "check_link": "Vérifiez si une image est au format JPEG XL, JPEG ou HEIC",
    "body": """
<h2>Trois solutions comparées</h2>
<div class="table" role="region" aria-label="Ouvrir les images JXL" tabindex="0"><table>
<thead><tr><th scope="col">Votre besoin</th><th scope="col">Chrome ou Firefox</th><th scope="col">Extension de Microsoft</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Prix</th><td>Gratuit</td><td>Gratuit</td><td>Gratuit</td></tr>
<tr><th scope="row">Windows 11 24H2 et suivants</th><td>Oui</td><td>Oui</td><td>Oui</td></tr>
<tr><th scope="row">Windows 10 et Windows 11 jusqu’à 23H2</th><td>Oui</td><td>Non</td><td>Oui</td></tr>
<tr><th scope="row">Ouvre les images dans Photos</th><td>Non, dans le navigateur</td><td>Oui</td><td>Oui</td></tr>
<tr><th scope="row">Miniatures dans l’Explorateur de fichiers</th><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><th scope="row">Ajoute aussi HEIC, HEVC et DTS</th><td>Non</td><td>Non</td><td>Oui</td></tr>
<tr><th scope="row">Signé par une entreprise connue</th><td>Oui</td><td>Oui</td><td>Pas encore</td></tr>
</tbody></table></div>
<p>Edge n’affiche pas encore le JPEG XL. La version 159 télécharge le fichier au lieu de l’ouvrir.</p>

<h2>À partir de Windows 11 24H2, commencez par Microsoft</h2>
<p>Appuyez sur <em>Win + R</em>, tapez <code>winver</code> et lisez la version. À partir de la 24H2, installez <a href="https://apps.microsoft.com/detail/9mzprth5c0tb">JPEG XL Image Extension</a>, puis fermez Photos et rouvrez l’application. Si vos images s’affichent, vous n’avez besoin de rien d’autre.</p>

<h2>Sur Windows 10 ou un Windows 11 plus ancien, ajoutez LibreCodec</h2>
{install}
<p>Ouvrez l’image dans Photos et cherchez sa miniature dans l’Explorateur de fichiers. Les tests automatiques tournent sur Windows 11 et Windows Server. Si une image ne s’ouvre pas sur Windows 10, <a href="{repo}/issues">dites-le-nous</a>.</p>

<h2>Si l’image ne s’ouvre toujours pas</h2>
<ul>
<li><strong>Ne la renommez pas en <code>.jpg</code>.</strong> Le nom change, pas le format qu’elle contient.</li>
<li><strong>Vérifiez ce que c’est.</strong> L’<a href="{check}">outil d’identification</a> reconnaît le JPEG XL dans le navigateur, sans envoyer l’image.</li>
<li><strong>Fermez votre session Windows et rouvrez-la</strong> si les miniatures manquent juste après l’installation.</li>
</ul>
""",
    "faq": [
        ("Le JXL est-il la même chose que le JPEG ?", "Non. Le JPEG XL est un format plus récent. Un JPEG peut être placé dans un fichier JXL sans rien perdre, mais les programmes qui ne connaissent que le JPEG ne savent pas le lire."),
        ("Puis-je convertir une image JXL en JPEG ?", "Oui. Ouvrez-la dans Photos et utilisez <em>Enregistrer sous</em>. LibreCodec ouvre les fichiers, il ne les enregistre pas."),
        ("J’ai déjà l’extension de Microsoft. Ai-je besoin de LibreCodec ?", "Pas pour le JPEG XL. Il sert pour ce que cette extension n’apporte pas, comme les photos HEIC, les vidéos HEVC et le son DTS."),
    ],
    "sources": [
        ("Microsoft Store : JPEG XL Image Extension", "https://apps.microsoft.com/detail/9mzprth5c0tb"),
        ("Chrome for Developers : le JPEG XL dans Chrome (en anglais)", "https://developer.chrome.com/blog/jpeg-xl-in-chrome"),
        ("Firefox 158 : notes de version (en anglais)", "https://www.firefox.com/en-US/firefox/158.0/releasenotes/"),
        ("JPEG XL : actualités sur Windows, Chrome et Firefox (en anglais)", "https://jpegxl.com/news/"),
    ],
}

AV1 = {
    "title": "Lire les vidéos AV1 sur Windows 11 et 10 gratuitement",
    "description": "Une vidéo AV1 ne se lit pas sous Windows ? Vérifiez le codec, comparez l’extension de Microsoft, VLC et LibreCodec, et voyez si votre carte graphique la décode.",
    "nav": "Lire les vidéos AV1",
    "h1": "Lire les vidéos AV1 sur Windows 11 et 10",
    "answer": "Essayez d’abord d’ouvrir la vidéo : certains PC ont déjà un décodeur AV1. S’il manque, l’extension gratuite de Microsoft l’ajoute depuis le Store, et VLC a le sien. LibreCodec ajoute l’AV1 sans passer par le Store, avec le HEVC et le DTS.",
    "check_link": "Vérifiez si votre vidéo MP4 ou MOV utilise AV1 ou HEVC",
    "body": """
<h2>Est-ce vraiment de l’AV1 ?</h2>
<p>L’extension du fichier ne le dit pas. Un <code>.mp4</code>, un <code>.mkv</code> ou un <code>.webm</code> peut contenir de l’AV1, du HEVC, du VP9 ou du H.264. L’<a href="{check}">outil d’identification</a> lit les MP4 et MOV dans le navigateur. Pour les MKV et WebM, ouvrez le fichier dans <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a> et consultez le champ <em>Format</em> de la section <em>Vidéo</em>.</p>

<h2>Trois solutions comparées</h2>
<div class="table" role="region" aria-label="Lire les vidéos AV1" tabindex="0"><table>
<thead><tr><th scope="col">Votre besoin</th><th scope="col">Extension de Microsoft</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Prix</th><td>Gratuit</td><td>Gratuit</td><td>Gratuit</td></tr>
<tr><th scope="row">Marche dans Lecteur multimédia et Photos</th><td>Oui</td><td>Non, dans VLC</td><td>Oui</td></tr>
<tr><th scope="row">Miniatures dans l’Explorateur de fichiers</th><td>Oui</td><td>Non</td><td>Oui</td></tr>
<tr><th scope="row">S’installe sans le Microsoft Store</th><td>Non</td><td>Oui</td><td>Oui</td></tr>
<tr><th scope="row">HEVC, DTS, ProRes et autres</th><td>Non</td><td>Oui, dans VLC</td><td>Oui</td></tr>
<tr><th scope="row">Signé par une entreprise connue</th><td>Oui</td><td>Oui</td><td>Pas encore</td></tr>
</tbody></table></div>
<p>S’il ne vous manque que l’AV1, commencez par <a href="https://apps.microsoft.com/detail/9mvzqvxjbq9v">AV1 Video Extension</a>. Pour une seule vidéo, <a href="https://www.videolan.org/vlc/">VLC</a> suffit.</p>

<h2>Ajouter l’AV1 à Windows avec LibreCodec</h2>
{install}
<p>Fermez Lecteur multimédia, puis rouvrez la vidéo.</p>

<h2 id="graphics-card">Les cartes graphiques qui décodent l’AV1</h2>
<p>Avec l’une d’elles, la vidéo se lit sans charger le processeur :</p>
<ul>
<li><strong>Intel :</strong> la partie graphique des processeurs Core à partir de la 11e génération et les cartes Arc.</li>
<li><strong>NVIDIA :</strong> GeForce RTX série 30 et suivantes.</li>
<li><strong>AMD :</strong> Radeon RX série 6000 et suivantes, sauf les RX 6400 et RX 6500 XT.</li>
</ul>
<p>LibreCodec peut aussi vous dire ce que sait faire votre PC. Ouvrez un terminal dans son dossier d’installation, lancez <code>.\\lcctl.exe status</code> et cherchez <code>av1</code> sous <strong>GPU DECODING</strong>.</p>

<h2>Si la vidéo saccade</h2>
<p>Sans carte adaptée, c’est le processeur qui travaille. La 4K à 60 images par seconde peut être trop lourde pour un modèle ancien : cherchez une version en 1080p. Si la carte convient, mettez d’abord son pilote à jour.</p>
""",
    "faq": [
        ("AV1 et AVIF, est-ce la même chose ?", "Ils sont apparentés. L’AV1 compresse la vidéo, l’AVIF est un format d’image qui utilise la même méthode. LibreCodec ouvre les deux."),
        ("LibreCodec aide-t-il pour l’AV1 des pages web ?", "Dans Firefox, oui : si votre carte graphique connaît l’AV1, elle fait le travail à la place du processeur. Chrome a son propre décodeur."),
        ("Puis-je plutôt convertir la vidéo ?", "Oui. HandBrake, qui est gratuit, la transforme en H.264. Cela prend du temps, et un peu de qualité se perd."),
    ],
    "sources": [
        ("Microsoft : les codecs inclus dans Windows (en anglais)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft : d’autres codecs dans le Store (en anglais)", "https://support.microsoft.com/en-us/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("Intel : l’AV1 à partir de la 11e génération (en anglais)", "https://www.intel.com/content/www/us/en/support/articles/000092831/graphics.html"),
        ("NVIDIA : l’AV1 sur GeForce RTX 30 (en anglais)", "https://www.nvidia.com/en-us/geforce/news/rtx-30-series-av1-decoding/"),
        ("AMD : Radeon RX 6500 XT, sans décodage AV1 (en anglais)", "https://www.amd.com/en/products/graphics/desktops/radeon/6000-series/amd-radeon-rx-6500-xt.html"),
    ],
}


# The file format checker runs locally in the browser.
CHECK = {
    "title": "Identifier le format d’une photo ou vidéo : HEIC, HEVC ou H.264",
    "description": "Votre vidéo MP4 ou MOV utilise-t-elle AV1, HEVC ou H.264 ? Distinguez aussi JPEG XL, JPEG, HEIC et AVIF dans votre navigateur, sans envoyer le fichier.",
    "nav": "Identifier le format",
    "h1": "HEIC ou JPEG ? HEVC ou H.264 ?",
    "link": "Vérifier le format d’une photo ou vidéo",
    "lead": "Choisissez une photo ou une vidéo. Le navigateur lit les en-têtes du fichier sans se fier au nom ni à l’extension.",
    "select": "Choisir un fichier",
    "drop": "ou le déposer ici",
    "private": "Le fichier reste sur votre appareil. Rien à envoyer ni à installer.",
    "noscript": "La vérification nécessite JavaScript dans un navigateur récent. L’exemple et les guides restent disponibles sans JavaScript.",
    "demo": "Exemple",
    "actual": "Votre fichier",
    "reset": "Effacer",
    "examples": "Voir un exemple",
    "codec": "Encodage",
    "tag": "Code",
    "photo": "Images",
    "video": "Vidéos",
    "busy": "Lecture des en-têtes…",
    "unknown": "Format non reconnu",
    "unreadable": "Lecture impossible",
    "single": "Choisissez un seul fichier",
    "advice": {
        "av1": "La première piste vidéo utilise AV1. Son code est av01, avec un zéro. À ne pas confondre avec avc1, qui désigne H.264.",
        "jxl": "Cette image est au format JPEG XL. Remplacer l’extension .jxl par .jpg ne la convertit pas en JPEG.",
        "heic": "Cette image HEIF utilise HEVC. Si l’application Photos de Windows ne l’ouvre pas, vérifiez la prise en charge des deux formats.",
        "avif": "AVIF utilise AV1 et non HEVC. Essayez d’ouvrir la photo dans un navigateur à jour avant d’installer un codec.",
        "heif": "Le code indique un conteneur HEIF, sans préciser la compression utilisée pour l’image.",
        "image": "Ce format ne nécessite pas HEVC. Si l’image ne s’ouvre pas, essayez une autre visionneuse ou recopiez l’original.",
        "hevc": "La première piste vidéo utilise HEVC, aussi appelé H.265. Si l’image ne s’affiche pas, comparez les solutions pour Windows.",
        "video": "La première piste vidéo utilise un autre codec que HEVC. Si vous voyez l’image mais n’entendez rien, vérifiez le son.",
        "container": "Le conteneur a été reconnu, mais aucun codec vidéo n’a été identifié. Le fichier ne contient peut-être que du son.",
        "unknown": "Les en-têtes ne suffisent pas ou le format n’est pas pris en charge. Le fichier n’est pas forcément endommagé.",
        "unreadable": "Vérifiez que le fichier est disponible sur cet appareil, puis sélectionnez-le de nouveau.",
        "single": "Pour comparer plusieurs fichiers, sélectionnez-les un par un."
    },
    "faq": [
        [
            "Que lit cette page ?",
            "Elle lit au maximum 8 Kio par petits blocs pour repérer les signatures des images et les codes de format. Elle ne lit pas la vidéo, ne modifie pas le fichier et ne le conserve pas."
        ],
        [
            "Pourquoi ne pas se fier à l’extension ?",
            "Une photo de l’iPhone peut être convertie en JPEG lors du transfert. MP4 et MOV sont des conteneurs : la vidéo peut utiliser HEVC, H.264 ou un autre codec. La vérification porte sur la copie reçue par le navigateur."
        ],
        [
            "Le résultat garantit-il que le fichier va s’ouvrir ?",
            "Non. Pour une vidéo, seule la première description de la première piste vidéo est lue. L’outil ne vérifie ni le son, ni les codecs installés, ni l’intégrité du fichier. Il ne traite pas les fichiers MKV et WebM."
        ]
    ]
}

WORKSHOP = {
    "index": "Guides par type de fichier",
    "version": "À partir de LibreCodec 0.16.0",
    "how": "Essai sur votre PC",
    "gallery": "Galerie de tests de LibreCodec",
    "pair": [
        "Avant : icônes génériques pour les fichiers Canon et Fujifilm",
        "Après : miniatures des photos dans le même dossier"
    ],
    "articles": {
        "raw": {
            "slug": "ouvrir-photos-raw-windows-11",
            "nav": "Photos RAW",
            "title": "Ouvrir des images RAW dans Photos sous Windows 11",
            "description": "Affichez les photos RAW de Canon, Nikon, Sony et Fujifilm sous Windows 11. Vérifiez le fichier original et voyez quand utiliser un logiciel de développement.",
            "answer": "Vous pouvez afficher un RAW sans le convertir. Photos peut montrer l’image que l’appareil a enregistrée dans le fichier. Ce n’est pas un développement des données du capteur.",
            "steps": [
                "Copiez un original CR3, NEF, ARW, RAF, ORF ou RW2 sur le PC. Conservez les fichiers annexes.",
                "Cliquez avec le bouton droit sur l’image et choisissez Ouvrir avec → Photos. Si elle s’ouvre, ne changez rien.",
                "Si le format est inconnu, installez LibreCodec, fermez Photos et rouvrez le même cliché. L’extension RAW de Microsoft reste prioritaire pour les formats qu’elle prend en charge."
            ],
            "question": "Pourquoi les couleurs changent-elles dans mon éditeur ?",
            "reply": "L’aperçu reprend les réglages de l’appareil. Le logiciel de développement peut appliquer un autre profil. Réglez la balance des blancs et l’exposition sur le RAW d’origine.",
            "caption": "Essai du projet : un fichier CR3 issu d’un Canon EOS R3 ouvert dans Photos.",
            "alt": "Photos affiche un robot gris dans le cliché Canon EOS R3.cr3."
        },
        "proraw": {
            "slug": "ouvrir-apple-proraw-dng-windows",
            "nav": "Apple ProRAW",
            "title": "Ouvrir les photos Apple ProRAW et DNG d’un iPhone sous Windows 11",
            "description": "Une photo ProRAW ne s’ouvre pas sur le PC ? Transférez le DNG d’origine et vérifiez le rôle de JPEG XL dans les fichiers DNG récents.",
            "answer": "Apple ProRAW utilise l’extension .dng, mais tous les DNG ne sont pas des ProRAW. Certains iPhone enregistrent du JPEG XL dans un DNG 1.7. Un lecteur plus ancien peut échouer.",
            "steps": [
                "Transférez l’original non modifié depuis l’iPhone ou iCloud. Attendez la fin du téléchargement avant d’ouvrir Photos.",
                "Dans l’Explorateur, choisissez Afficher → Afficher → Extensions de noms de fichiers. Si le fichier finit par .jpg ou .heic, récupérez l’original au lieu de le renommer.",
                "Ouvrez le DNG dans Photos après avoir installé LibreCodec. Si seul un ancien DNG s’ouvre, essayez le nouveau dans un éditeur compatible ProRAW."
            ],
            "question": "La miniature prouve-t-elle qu’il s’agit d’un ProRAW ?",
            "reply": "Non. D’autres téléphones créent des DNG. Vérifiez le format dans Photos sur l’iPhone. Pour retoucher les données ProRAW, utilisez un éditeur compatible.",
            "caption": "Le dossier contient un DNG d’iPhone 12 Pro, un DNG de Nexus 5X et un exemple DNG 1.7 distinct.",
            "alt": "Au milieu, le paysage de l’iPhone et le clavier du Nexus sont deux DNG."
        },
        "camera": {
            "slug": "miniatures-cr3-nef-arw-explorateur",
            "nav": "Miniatures RAW",
            "title": "Miniatures CR3, NEF et ARW dans l’Explorateur de Windows 11",
            "description": "Des icônes au lieu des photos Canon, Nikon ou Sony ? Un JPEG permet de distinguer un réglage d’affichage d’un problème de format RAW.",
            "answer": "Placez un JPEG et un RAW dans le même dossier local. Si les deux miniatures manquent, vérifiez l’affichage. Si seul le RAW manque, vérifiez la prise en charge de l’appareil.",
            "steps": [
                "Dans l’Explorateur, choisissez Afficher → Grandes icônes. Le volet de visualisation est une autre fonction.",
                "Dans Options des dossiers → Affichage, décochez l’option qui affiche toujours les icônes et jamais les miniatures. Téléchargez les fichiers si nécessaire.",
                "Essayez le CR3, NEF ou ARW dans Photos. Après l’installation de LibreCodec, ouvrez de nouveau le dossier et comparez."
            ],
            "question": "Pourquoi un seul appareil est-il concerné ?",
            "reply": "Pour une même extension, les données varient selon le modèle. Comparez deux originaux et notez le modèle et le mode de prise de vue. Ne supprimez pas les fichiers.",
            "caption": "Même dossier avant et après le test. Les images Canon et Fujifilm apparaissent, le DNG de l’iPhone avait déjà sa miniature. Sélectionnez une capture pour l’agrandir."
        },
        "office": {
            "slug": "miniatures-word-excel-powerpoint-sans-office",
            "nav": "Miniatures Office",
            "title": "Miniatures Word, Excel et PowerPoint sans installer Office",
            "description": "Affichez les miniatures DOCX, XLSX et PPTX dans l’Explorateur de Windows 11 sans Office et identifiez les documents qui restent sous forme d’icônes.",
            "answer": "LibreCodec peut afficher le début d’un document à la place de l’icône. Pas besoin de Word, Excel ou PowerPoint pour reconnaître le fichier dans un dossier.",
            "steps": [
                "Choisissez un DOCX, XLSX ou PPTX local sans mot de passe. Comparez-le à une photo dont la miniature apparaît déjà.",
                "Activez les très grandes icônes. Cherchez la première page, les premières cellules ou la première diapositive, et non le volet de visualisation.",
                "Si l’icône persiste, essayez un autre document du même type. Un fichier endommagé ou protégé peut rester sans miniature."
            ],
            "question": "Puis-je lire et modifier toutes les pages ?",
            "reply": "Non. La miniature aide à choisir. Pour vérifier les formules, la mise en page et les autres pages, ouvrez le fichier dans une application compatible.",
            "caption": "Cellules A1:D4 du classeur de test, et non une capture d’écran. Les premières lignes permettent de reconnaître le tableau."
        },
        "cad": {
            "slug": "miniatures-cao-3d-step-stl-3mf",
            "nav": "CAO et 3D",
            "title": "Miniatures CAO et 3D pour STEP, STL et 3MF dans l’Explorateur",
            "description": "Repérez les pièces et assemblages sous Windows 11. Quand LibreCodec dessine-t-il le modèle et quand faut-il un aperçu enregistré par le logiciel de CAO ?",
            "answer": "Pour STEP et STL, la géométrie permet de produire une vue. Certains formats natifs, comme FCStd de FreeCAD, nécessitent une image intégrée au document.",
            "steps": [
                "Téléchargez le modèle et les pièces liées. Avec de très grandes icônes dans l’Explorateur, comparez un .step ou .stp à un .stl ou .3mf.",
                "Si seul l’export a une miniature, vérifiez si le logiciel de CAO enregistre un aperçu dans le document.",
                "Dans FreeCAD, activez l’enregistrement de la miniature et enregistrez une copie. Actualisez le dossier et comparez les fichiers."
            ],
            "question": "La miniature indique-t-elle si la pièce est imprimable ?",
            "reply": "Non. Vérifiez unités, cotes, parois et maillage dans le logiciel de CAO ou le trancheur. Une image intégrée peut être ancienne.",
            "caption": "Aperçus intégrés de pièces et d’assemblages du jeu de test. Il ne s’agit pas de rendus STEP.",
            "alt": "Grille de pièces mécaniques avec un levier et un boîtier."
        },
        "midi": {
            "slug": "lire-midi-karaoke-kar-windows",
            "nav": "MIDI et karaoké",
            "title": "Lire les fichiers MIDI et KAR avec paroles sous Windows 11",
            "description": "Ouvrez les fichiers MID, MIDI, RMI et KAR dans le Lecteur multimédia. Découvrez pourquoi seules certaines chansons affichent les paroles en rythme.",
            "answer": "Un MIDI contient des notes et des instructions, pas une voix enregistrée. LibreCodec joue les instruments de Windows et affiche les paroles synchronisées si le fichier en contient.",
            "steps": [
                "Copiez un fichier .mid, .midi, .rmi ou .kar sur le PC. Choisissez Ouvrir avec → Lecteur multimédia.",
                "Essayez un KAR avec des paroles synchronisées. Observez la ligne en surbrillance et celle qui suit.",
                "Passez à un autre couplet. S’il n’y a que la musique, comparez avec un KAR dont vous connaissez les paroles intégrées."
            ],
            "question": "Puis-je obtenir les paroles d’un MP3 ?",
            "reply": "Non. Cette fonction lit les événements de texte du MIDI. Elle ne transcrit pas le son et n’isole pas la voix.",
            "caption": "Essai avec Fra Martino : la ligne en cours ressort et les suivantes restent visibles.",
            "alt": "Le Lecteur multimédia affiche « Fra Martino » en jaune au-dessus de « campanaro »."
        },
        "av2": {
            "slug": "lire-video-av2-windows-11",
            "nav": "Vidéo AV2",
            "title": "Lire une vidéo AV2 sous Windows 11 et la distinguer de l’AV1",
            "description": "Identifiez le codec d’un MP4, MKV ou WebM, lisez une vidéo AV2 avec LibreCodec et recherchez la cause des saccades en haute définition ou en 10 bits.",
            "answer": "AV2 et AV1 sont des codecs différents. L’extension .mp4 indique le conteneur, pas le codec vidéo. LibreCodec décode l’AV2 sur le processeur avec dav2d.",
            "steps": [
                "Ouvrez le fichier dans MediaInfo. Dans Vidéo, vérifiez la mention AV2 et relevez la définition, la cadence et la profondeur de couleur.",
                "Après avoir installé LibreCodec, ouvrez une copie locale dans le Lecteur multimédia. Outre MP4, MKV et WebM, on trouve aussi IVF, OBU et .av2.",
                "En cas de saccades, comparez avec une vidéo AV2 plus petite et surveillez le processeur. La haute définition et les 10 bits peuvent demander plus de temps par image."
            ],
            "question": "L’extension AV1 suffit-elle pour l’AV2 ?",
            "reply": "Non. Il faut un décodeur AV2. Si l’image est fluide mais muette, vérifiez séparément la piste audio.",
            "caption": "Exemple du projet : MP4 est le conteneur et AV2 le flux vidéo. Ces 30 images ne mesurent pas les performances du PC."
        }
    }
}
