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
    },
}

COMMON = {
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
<ol class="steps">
  <li><strong>Téléchargez le ZIP</strong> et choisissez <em>Extraire tout</em>.</li>
  <li><strong>Lancez <code>install.cmd</code></strong> dans le nouveau dossier et autorisez les modifications.</li>
  <li><strong>Fermez puis rouvrez les applications</strong> qui doivent utiliser les nouveaux formats.</li>
</ol>
<div class="note">
  <p><strong>Windows vous avertira,</strong> car LibreCodec n'est pas encore signé. Choisissez <em>Informations complémentaires</em>, puis <em>Exécuter quand même</em>.</p>
  <p>Si <em>Smart App Control</em> est activé, il bloque LibreCodec. Gardez cette protection et prenez une des autres solutions.</p>
</div>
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
    "formats_title": "Ce qu'il ouvre",
    "formats": [
        ("Vidéo", "HEVC (H.265) et AV1, aussi en HDR, VVC, VP9, MPEG-2, VC-1, H.264 en 10 bits"),
        ("Caméras et montage", "ProRes, DNxHD et DNxHR, CineForm, HEVC et H.264 en 4:2:2, fichiers MXF"),
        ("Photos et images", "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG et d'autres, avec les miniatures dans l'Explorateur de fichiers"),
        ("Son", "Dolby Digital, TrueHD, DTS et DTS-HD, Opus et AAC multicanal, Monkey's Audio, DSD"),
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
    "description": "Windows 11 dit que le format n'est pas pris en charge, 0xC00D5212 ? Pourquoi les vidéos HEVC ne se lisent pas, et trois façons de les ouvrir. Deux sont gratuites.",
    "nav": "Lire les vidéos HEVC",
    "h1": "Lire les vidéos HEVC (H.265) sur Windows 11",
    "answer": "Windows n'a pas de décodeur pour le HEVC, le format que les iPhone, les drones et les caméras d'action utilisent en 4K. Vous pouvez acheter l'extension de Microsoft pour environ un euro, prendre un lecteur avec ses propres codecs, comme VLC, ou installer LibreCodec, qui est gratuit et ajoute le HEVC à Windows lui-même.",
    "body": """
<h2>Ce que signifie l'erreur</h2>
<p>Lecteur multimédia dit que l'élément est encodé dans un format non pris en charge, avec le code <code>0xC00D5212</code>. Photos demande une extension. Votre fichier est presque sûrement en bon état : Windows l'a ouvert, mais il n'a pas de décodeur pour la vidéo qu'il contient.</p>
<p>Le code <code>0xC00D36C4</code> est un autre cas. Windows n'a pas du tout reconnu le type de fichier. LibreCodec aide là aussi, si c'est un des <a href="{home}#formats">280 types environ qu'il connaît</a>. Sinon, le téléchargement est peut-être incomplet.</p>

<h2>Trois solutions comparées</h2>
<div class="table"><table>
<thead><tr><th></th><th>Extension de Microsoft</th><th>VLC</th><th>LibreCodec</th></tr></thead>
<tbody>
<tr><th>Prix</th><td>Environ 1 euro</td><td>Gratuit</td><td>Gratuit</td></tr>
<tr><th>Marche dans Lecteur multimédia et Photos</th><td>Oui</td><td>Non, dans VLC</td><td>Oui</td></tr>
<tr><th>Ouvre les photos d'iPhone dans Photos</th><td>Oui, avec l'extension HEIF gratuite</td><td>Non</td><td>Oui</td></tr>
<tr><th>Miniatures dans l'Explorateur de fichiers</th><td>Oui</td><td>Non</td><td>Oui</td></tr>
<tr><th>HEVC des pages web dans Edge</th><td>Oui</td><td>Non</td><td>Non</td></tr>
<tr><th>Son DTS, ProRes et autres</th><td>Non</td><td>Oui, dans VLC</td><td>Oui</td></tr>
<tr><th>Signé par une entreprise connue</th><td>Oui</td><td>Oui</td><td>Pas encore</td></tr>
</tbody></table></div>
<p><strong>Pour une seule vidéo, tout de suite,</strong> VLC est le plus rapide. <strong>Pour toutes les vidéos et photos du téléphone,</strong> un décodeur dans Windows est plus pratique, car toutes les applications peuvent s'en servir.</p>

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
        ("Microsoft : les codecs inclus dans Windows (en anglais)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft : Photos ne peut pas afficher ce type de fichier (en anglais)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple : fichiers HEIF et HEVC sur les appareils Apple", "https://support.apple.com/fr-fr/116944"),
    ],
}

HEIC = {
    "title": "Ouvrir les photos HEIC sur Windows 11 et 10 gratuitement",
    "description": "Les photos d'iPhone ne s'ouvrent pas sur votre PC ? Pourquoi Windows demande une extension, comment ouvrir un HEIC gratuitement et obtenir des JPEG de l'iPhone.",
    "nav": "Ouvrir les photos HEIC",
    "h1": "Ouvrir les photos HEIC sur Windows 11 et 10",
    "answer": "HEIC est le format dans lequel l'iPhone enregistre les photos. L'image qu'il contient est compressée en HEVC, il faut donc deux éléments à Photos : les Extensions d'images HEIF de Microsoft, gratuites, et un décodeur HEVC, que Microsoft vend environ un euro. LibreCodec remplace gratuitement l'élément payant, et marche aussi sans l'autre.",
    "body": """
<h2>D'abord, essayez</h2>
<p>Double-cliquez sur une photo. Certains PC ont déjà les deux éléments, parce que le fabricant les a inclus. Si Photos demande une extension ou affiche une erreur, lisez la suite.</p>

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
    "title": "Vidéo sans son sur Windows 11 : DTS, Dolby Digital et TrueHD",
    "description": "L'image défile, mais il n'y a pas de son ? Windows 11 n'a pas de décodeur DTS ni TrueHD, et depuis la version 24H2 plus de Dolby Digital. La solution gratuite.",
    "nav": "Vidéo sans son",
    "h1": "La vidéo se lit sur Windows 11, mais sans le son",
    "answer": "Le son de nombreux films est en DTS, en Dolby TrueHD ou en Dolby Digital (AC-3). Windows n'a pas de décodeur pour les deux premiers, et depuis la version 24H2 de Windows 11 celui du Dolby Digital n'est plus fourni. LibreCodec ajoute les trois gratuitement. Un lecteur avec ses propres codecs, comme VLC, les lit aussi.",
    "body": """
<h2>Assurez-vous que c'est bien le codec</h2>
<p>Lisez une autre vidéo ou de la musique. Si elle est muette aussi, regardez le volume et le périphérique de sortie. Si seul ce fichier est muet, il manque un décodeur. Le programme gratuit MediaInfo dit lequel : regardez <em>Format</em> dans la partie <em>Audio</em>.</p>

<h2>Les sons que connaît Windows 11</h2>
<div class="table"><table>
<thead><tr><th>Format</th><th>Où on le trouve</th><th>Windows 11 seul</th><th>Avec LibreCodec</th></tr></thead>
<tbody>
<tr><th>AAC, MP3, FLAC</th><td>Télé&shy;phones, web, musique</td><td>Oui</td><td>Oui</td></tr>
<tr><th>Dolby Digital (AC-3)</th><td>Enregis&shy;trements TV, DVD, films</td><td>Plus fourni depuis la 24H2</td><td>Oui</td></tr>
<tr><th>DTS, DTS-HD</th><td>Films Blu-ray, fichiers <code>.mkv</code></td><td>Non</td><td>Oui</td></tr>
<tr><th>Dolby TrueHD</th><td>Films Blu-ray</td><td>Non</td><td>Oui</td></tr>
</tbody></table></div>
<p>Microsoft précise que beaucoup de fabricants de PC ajoutent eux-mêmes le décodeur Dolby Digital. C'est pourquoi un film peut avoir du son sur un PC et rester muet sur un autre avec le même Windows.</p>

<h2>Ajouter les décodeurs manquants</h2>
{install}
<p>Rouvrez le film dans Lecteur multimédia. Le son devrait être là.</p>

<h2>S'il reste muet</h2>
<ul>
<li><strong>Choisissez une autre piste sonore.</strong> Les films en plusieurs langues en ont plusieurs : cherchez le bouton des langues et des sous-titres dans Lecteur multimédia.</li>
<li><strong>Fermez complètement le lecteur</strong> et rouvrez-le. Il ne cherche les nouveaux décodeurs qu'à ce moment-là.</li>
<li><strong>Les films protégés</strong> des Blu-ray et des services de streaming ne marchent pas avec LibreCodec.</li>
</ul>
""",
    "faq": [
        ("Pourquoi y avait-il du son avant la réinstallation de Windows ?", "Les PC mis à jour vers la version 24H2 gardent en général le décodeur Dolby Digital. Une nouvelle installation ne l'a pas."),
        ("Puis-je plutôt convertir le son ?", "Oui. HandBrake, qui est gratuit, peut créer une copie du film avec le son en AAC. Il faut du temps pour chaque film."),
        ("Est-ce que cela marche avec les enregistrements TV ?", "Oui. LibreCodec affiche même leurs sous-titres, télétexte compris, que Windows laisse de côté."),
    ],
    "sources": [
        ("Microsoft : les codecs inclus dans Windows (en anglais)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
    ],
}


# The file format checker runs locally in the browser.
CHECK = {
    "title": "Identifier le format d’une photo ou vidéo : HEIC, HEVC ou H.264",
    "description": "Votre photo est-elle en HEIC, JPEG ou AVIF ? Votre vidéo MP4 ou MOV utilise-t-elle HEVC ou H.264 ? Vérifiez dans le navigateur, sans envoyer le fichier.",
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
