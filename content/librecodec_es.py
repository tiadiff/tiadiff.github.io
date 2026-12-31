"""LibreCodec pages in Spanish."""

LANGUAGE = {
    "code": "es",
    "html": "es",
    "og": "es_ES",
    "name": "Español",
    "hint": "Esta página también está en español.",
    "slugs": {
        "home": "",
        "check": "identificar-formato",
        "hevc": "hevc-windows-11",
        "heic": "abrir-heic-windows-11",
        "sound": "video-sin-sonido-dts-dolby",
    },
}

COMMON = {
    "navigation": "Ruta de navegación",
    "skip": "Ir al contenido",
    "guides": "Guías",
    "source": "Código fuente",
    "languages": "Idioma",
    "download": "Descargar LibreCodec",
    "download_short": "Descargar",
    "download_note": "ZIP gratuito, {size} MB, para Windows 11 y 10 de 64 bits",
    "version": "Versión {version}",
    "copy": "Copiar",
    "copied": "Copiado",
    "short_answer": "En resumen",
    "questions": "Preguntas",
    "more_guides": "Más guías",
    "checked": "Comprobado el {date}",
    "sources": "Fuentes",
    "footer_licence": "Código abierto con licencia MIT. Contiene FFmpeg, dav1d, libjxl y otros programas con sus propias licencias.",
    "footer_patents": "Algunos formatos, sobre todo HEVC, están cubiertos por patentes en ciertos países. LibreCodec no incluye ninguna licencia de patentes: averigua si la necesitas antes de usarlo en un producto.",
    "footer_trademark": "LibreCodec no tiene relación con Microsoft, Apple ni los dueños de los formatos. Sus nombres solo indican con qué funciona.",
    "footer_problem": "Avisar de un archivo que no se abre",
    "footer_projects": "Otros programas de tiadiff",
}

INSTALL = """
<div class="note"><p>LibreCodec no está firmado. Antes de ejecutar el instalador, <a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.md#installation">comprueba el origen del paquete</a>. Si Windows lo bloquea, mantén activadas las protecciones.</p></div>
<ol class="steps">
  <li><strong>Descarga el ZIP</strong> y elige <em>Extraer todo</em>.</li>
  <li><strong>Abre <code>install.cmd</code></strong> en la carpeta nueva y permite los cambios.</li>
  <li><strong>Cierra y vuelve a abrir las aplicaciones</strong> que deban usar los nuevos formatos.</li>
</ol>
"""

HOME = {
    "title": "LibreCodec: códecs HEVC, HEIC y AV1 gratis para Windows 11 y 10",
    "description": "Abre vídeos HEVC, fotos HEIC, AV1, DTS y cientos de formatos más en las aplicaciones de Windows que ya usas. Gratis, de código abierto y se actualiza solo.",
    "h1": "HEVC, HEIC y AV1 en las aplicaciones de Windows que ya usas",
    "lead": "LibreCodec añade los descodificadores que le faltan a Windows. Así, Reproductor multimedia, Fotos y el Explorador de archivos abren las fotos del iPhone, los vídeos en 4K y las películas que se quedaban mudas. Es gratis y de código abierto, y se mantiene al día solo.",
    "demo_label": "Los mismos archivos, antes y después",
    "demo_alone": "Solo Windows",
    "demo_with": "Con LibreCodec",
    "demo": [
        ("IMG_4021.HEIC", "Foto HEIC", "Falta una extensión", "Se abre"),
        ("drone-4k.mp4", "Vídeo HEVC", "Falta el códec", "Se ve"),
        ("film.mkv", "Audio DTS", "Sin sonido", "Se oye"),
        ("A001_C003.mov", "Apple ProRes", "Falta el códec", "Se ve"),
        ("poster.jxl", "JPEG XL", "Falta una extensión", "Se abre"),
        ("tv.ts", "Grabación de TV", "Sin subtítulos", "Con subtítulos"),
    ],
    "demo_note": "En un PC sin códecs añadidos. Algunos fabricantes incluyen varios de ellos.",
    "proof_title": "Cuántos archivos más se reproducen",
    "proof_text": "Los desarrolladores de FFmpeg guardan una colección de archivos difíciles y raros. El motor del Reproductor multimedia de Windows 11 se probó con 3912 de ellos, entre vídeos y sonidos.",
    "proof_alone": "Solo Windows",
    "proof_with": "Con LibreCodec 0.15.0",
    "proof_note": "Con los archivos de un ordenador normal, Windows solo lo hace mucho mejor. <a href=\"{repo}/blob/main/CHANGELOG.md\">Cómo se midió</a> (en inglés).",
    "sound_link": "Comprueba la pista si el vídeo no se oye",
    "formats_title": "Qué abre",
    "formats": [
        ("Vídeo", "HEVC (H.265) y AV1, también en HDR, VVC, VP9, MPEG-2, VC-1, H.264 de 10 bits"),
        ("De cámaras y edición", "ProRes, DNxHD y DNxHR, CineForm, HEVC y H.264 en 4:2:2, archivos MXF"),
        ("Fotos e imágenes", "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG y más, con miniaturas en el Explorador de archivos"),
        ("Sonido", "Dolby Digital (AC-3), Dolby Digital Plus (E-AC-3), TrueHD, DTS y DTS-HD, Opus y AAC multicanal, Monkey's Audio, DSD"),
        ("Subtítulos", "Teletexto y DVB de grabaciones de TV, Blu-ray y DVD, WebVTT"),
        ("Archivos a medias y antiguos", "Grabaciones interrumpidas de OBS Studio, RealMedia, vídeo Flash y unos 280 tipos de archivo que Windows no conoce"),
    ],
    "install_title": "Instálalo",
    "install_other_title": "O con una sola orden",
    "install_other": "En PowerShell, esta orden descarga la última versión, la comprueba y la instala:",
    "install_remove": "Para quitarlo, busca <strong>HEVC, HEIC, &amp; More LibreCodec</strong> en <em>Configuración &gt; Aplicaciones</em>. No deja nada.",
    "limits_title": "Lo que conviene saber antes de instalarlo",
    "limits": [
        "<strong>Edge</strong> reproduce HEVC en las páginas web solo con la extensión de Microsoft. Chrome y Opera tienen su propio descodificador. Firefox usa LibreCodec si tu tarjeta gráfica sabe descodificar HEVC.",
        "<strong>Las películas protegidas</strong> de los Blu-ray y de los servicios de streaming no se reproducen.",
        "<strong>Los PC con Snapdragon</strong> no son compatibles. Hace falta un procesador de Intel o AMD.",
        "<strong>Abre archivos, no los convierte.</strong>",
        "<strong>Para una sola película</strong> quizá no lo necesites: VLC también es gratis y trae sus propios códecs.",
    ],
    "updates_title": "Se mantiene al día solo",
    "updates": "Una vez al día, Windows busca en GitHub una nueva versión estable, la comprueba y la instala, sin ventanas ni preguntas. Si tu conexión tiene límite de datos, espera, y puedes desactivarlo. Las versiones anteriores a la 0.15.0 aún no saben hacerlo: instala la nueva encima una vez.",
    "faq": [
        ("¿LibreCodec es gratis de verdad?", "Sí. El código fuente es público, con licencia MIT. No hay publicidad, ni cuenta, ni versión de pago."),
        ("¿Es seguro?", "GitHub compila cada versión a partir del código público, y Microsoft Defender la revisa antes de publicarla. Cualquiera puede <a href=\"{repo}#installation\">comprobar que una descarga viene de ahí</a> (en inglés). Todavía no lleva la firma de una empresa, por eso Windows muestra un aviso."),
        ("¿Sigo necesitando las Extensiones de vídeo HEVC de Microsoft Store?", "No para Reproductor multimedia, Fotos y el Explorador de archivos. Las necesitas para los vídeos HEVC de las páginas web en Edge. Si están instaladas, Windows sigue usándolas primero."),
        ("¿Qué versión de Windows hace falta?", "Windows 11 de 64 bits, o Windows 10 desde la versión 1809."),
    ],
}

HEVC = {
    "title": "Cómo reproducir vídeos HEVC (H.265) en Windows 11 gratis",
    "description": "¿No se abre un MP4 o MOV en Windows 11? Comprueba si usa HEVC, distingue los errores 0xC00D5212 y 0xC00D36C4 y compara tres opciones de reproducción.",
    "nav": "Reproducir vídeos HEVC",
    "h1": "Cómo reproducir vídeos HEVC (H.265) en Windows 11",
    "answer": "MP4 y MOV son contenedores. El vídeo puede usar HEVC (H.265) o H.264. Prueba a reproducirlo primero. Si funciona, no necesitas instalar nada. Si usa HEVC y no se abre, prueba VLC o añade un descodificador a las aplicaciones de Windows.",
    "check_link": "Comprueba si tu vídeo MP4 o MOV usa HEVC o H.264",
    "body": """
<h2>¿Qué significan los errores 0xC00D5212 y 0xC00D36C4?</h2>
<p><code>0xC00D5212</code> · Windows no ha encontrado un descodificador adecuado para la reproducción. El código no identifica HEVC por sí solo. Si ves la imagen pero no oyes nada, comprueba la <a href="/librecodec/es/video-sin-sonido-dts-dolby/">pista de audio</a>.</p>
<p><code>0xC00D36C4</code> · Windows no reconoce el tipo de flujo. Compara el tamaño con el original y vuelve a copiarlo si está incompleto. Si está completo, consulta los <a href="{home}#formats">formatos compatibles</a>.</p>

<h2>Tres opciones, comparadas</h2>
<div class="table"><table>
<thead><tr><th></th><th>Extensión de Microsoft</th><th>VLC</th><th>LibreCodec</th></tr></thead>
<tbody>
<tr><th>Precio</th><td>Consulta la tienda</td><td>Gratis</td><td>Gratis</td></tr>
<tr><th>Funciona en Reproductor multimedia y Fotos</th><td>Sí</td><td>No, en VLC</td><td>Sí</td></tr>
<tr><th>Abre las fotos del iPhone en Fotos</th><td>Sí, con la extensión HEIF gratuita</td><td>No</td><td>Sí</td></tr>
<tr><th>Miniaturas en el Explorador de archivos</th><td>Sí</td><td>No</td><td>Sí</td></tr>
<tr><th>HEVC en páginas web con Edge</th><td>Sí</td><td>No</td><td>No</td></tr>
<tr><th>Audio DTS, ProRes y otros</th><td>No</td><td>Sí, en VLC</td><td>Sí</td></tr>
<tr><th>Firmado por una empresa conocida</th><td>Sí</td><td>Sí</td><td>Todavía no</td></tr>
</tbody></table></div>
<p>Para un solo vídeo puedes usar <a href="https://www.videolan.org/vlc/">VLC</a>, que incluye sus propios descodificadores. Para las aplicaciones de Windows, compara las <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">extensiones de Microsoft</a> con LibreCodec. El precio de la tienda puede variar.</p>

<h2>Añade HEVC a Windows con LibreCodec</h2>
{install}
<p>Ahora, con un doble clic, el vídeo se reproduce en Reproductor multimedia, y el Explorador de archivos muestra su miniatura.</p>

<h2>Si un vídeo en 4K va a tirones</h2>
<p>LibreCodec usa la tarjeta gráfica cuando esta sabe descodificar el vídeo, y el procesador cuando no. Casi todas las tarjetas de los últimos años conocen el HEVC de los teléfonos y los drones. Las cámaras, en cambio, graban a menudo en 4:2:2, que muchas tarjetas de NVIDIA y AMD no conocen. Entonces puede encargarse la gráfica integrada de un procesador Intel, si está activada. La página <a href="{repo}/blob/main/docs/troubleshooting.md">Troubleshooting</a>, en inglés, explica cómo averiguarlo.</p>

<h2>HEVC en las páginas web</h2>
<ul>
<li><strong>Chrome y Opera</strong> lo reproducen por sí mismos, si tu tarjeta gráfica sabe descodificarlo.</li>
<li><strong>Firefox</strong> lo reproduce con LibreCodec, con la misma condición.</li>
<li><strong>Edge</strong> solo acepta la extensión de Microsoft.</li>
</ul>
""",
    "faq": [
        ("¿Por qué mi iPhone graba en HEVC?", "Porque los archivos ocupan menos con la misma calidad. Para grabar en H.264 a partir de ahora, abre en el iPhone <em>Ajustes &gt; Cámara &gt; Formatos</em> y elige <em>El Más Compatible</em>."),
        ("¿Puedo convertir los vídeos?", "Sí. HandBrake, que es gratis, los pasa a H.264. Lleva tiempo y se pierde un poco de calidad."),
        ("¿Funciona en Windows 10?", "Sí, desde la versión 1809, de 64 bits."),
    ],
    "sources": [
        ("Microsoft: códigos de error de Media Foundation (en inglés)", "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"),
        ("Microsoft: códecs incluidos en Windows (en inglés)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: Fotos no puede ver este tipo de archivo (en inglés)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: archivos HEIF y HEVC en dispositivos Apple", "https://support.apple.com/es-es/116944"),
    ],
}

HEIC = {
    "title": "Cómo abrir fotos HEIC en Windows 11 y 10 gratis",
    "description": "Abre las fotos HEIC del iPhone en Windows 11 y 10. Comprueba si tu copia ya está en JPEG y qué extensiones necesita Fotos, sin cambiar el original.",
    "nav": "Abrir fotos HEIC",
    "h1": "Cómo abrir fotos HEIC en Windows 11 y 10",
    "answer": "Abre una foto en Fotos de Windows. Si se ve bien, no necesitas nada más. Si te pide una extensión, comprueba la copia del PC: el iPhone puede haberla convertido a JPEG durante la transferencia.",
    "check_link": "Comprueba si la foto es HEIC, JPEG o AVIF",
    "body": """
<h2>¿Por qué Fotos pide una extensión de vídeo para una imagen?</h2>
<p>Un archivo HEIC contiene una imagen comprimida con HEVC en un contenedor HEIF. Por eso Microsoft indica <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">dos extensiones: HEIF y HEVC</a>. Puede que ya las tengas. Si el archivo es JPEG, instalar HEVC no resolverá el problema.</p>

<h2>Abre las fotos HEIC con LibreCodec</h2>
{install}
<p>Ahora las fotos HEIC se abren en Fotos, y el Explorador de archivos muestra sus miniaturas. Lo mismo pasa con AVIF y JPEG XL, que cada vez usan más páginas web.</p>

<h2>Si solo tienes unas pocas fotos</h2>
<ul>
<li><strong>Cópialas con el cable.</strong> El iPhone puede convertirlas a JPEG al copiarlas. Lo hace cuando, al final de <em>Ajustes &gt; Apps &gt; Fotos</em>, está elegido <em>Automático</em>.</li>
<li><strong>Haz fotos en JPEG a partir de ahora.</strong> En el iPhone, abre <em>Ajustes &gt; Cámara &gt; Formatos</em> y elige <em>El Más Compatible</em>. Los archivos ocupan más.</li>
<li><strong>Cuidado con los convertidores en línea.</strong> Funcionan, pero tus fotos acaban en el servidor de otra persona.</li>
</ul>

<h2>Si una foto sigue sin abrirse</h2>
<ul>
<li>Cierra Fotos por completo y vuelve a abrirla.</li>
<li>Cierra la sesión de Windows y vuelve a entrar, sobre todo si otra persona instaló LibreCodec en este PC.</li>
<li>Comprueba el archivo: una foto copiada a medias no se abre en ningún sitio.</li>
</ul>
<p>Si aun así no se abre, <a href="{repo}/issues">avísanos</a>. De 466 fotos HEIC y AVIF de teléfonos, cámaras y colecciones de prueba, solo siete no se abren, y están dañadas a propósito.</p>
""",
    "faq": [
        ("¿Qué diferencia hay entre HEIC y HEIF?", "HEIF es el contenedor, como una caja para imágenes. Un archivo HEIC es una de esas cajas con imágenes en HEVC. Un archivo AVIF es la misma idea con AV1."),
        ("¿Puedo guardar una foto HEIC como JPEG?", "Sí. Ábrela en Fotos y usa <em>Guardar como</em>. LibreCodec solo abre archivos, no los guarda."),
        ("¿Se pierde calidad?", "No. La foto solo se lee, y el archivo queda como está."),
    ],
    "sources": [
        ("Microsoft: Fotos no puede ver este tipo de archivo (en inglés)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: archivos HEIF y HEVC en dispositivos Apple", "https://support.apple.com/es-es/116944"),
    ],
}

SOUND = {
    "title": "Vídeo sin sonido en Windows 11: AC-3, E-AC-3 y DTS",
    "description": "¿Ves la imagen del MKV o MP4 pero no oyes nada? Identifica la pista AC-3, E-AC-3 o DTS y averigua por qué puede faltar Dolby Digital en Windows 11 24H2.",
    "nav": "Vídeo sin sonido",
    "h1": "El vídeo se ve en Windows 11, pero no se oye",
    "answer": "Si tampoco se oye la música, comprueba el volumen y el dispositivo de salida. Si solo falla un vídeo, prueba otra pista de audio. La falta de un descodificador no es la única causa posible.",
    "body": """
<h2>Cómo identificar la pista de audio</h2>
<p>Abre el archivo en <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a>. Busca el campo <em>Formato</em> en la sección <em>Audio</em> de la pista seleccionada, no en Vídeo. MP4 y MKV son contenedores, no códecs de audio.</p>

<h2>Qué sonido conoce Windows 11</h2>
<div class="table" role="region" aria-label="Vídeo sin sonido" tabindex="0"><table>
<thead><tr><th scope="col">Formato</th><th scope="col">Dónde se encuentra</th><th scope="col">Solo Windows 11</th><th scope="col">Con LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">AAC, MP3, FLAC</th><td>Teléfonos, internet, música</td><td>Sí</td><td>Sí</td></tr>
<tr><th scope="row">Dolby Digital (AC-3)</th><td>Grabaciones de TV, DVD, películas</td><td>No viene de serie desde 24H2</td><td>Sí</td></tr>
<tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>Archivos MKV y MP4</td><td>Depende de los descodificadores instalados</td><td>Sí</td></tr>
<tr><th scope="row">DTS, DTS-HD</th><td>Películas Blu-ray, archivos <code>.mkv</code></td><td>No</td><td>Sí</td></tr>
<tr><th scope="row">Dolby TrueHD</th><td>Películas Blu-ray</td><td>No</td><td>Sí</td></tr>
</tbody></table></div>

<h2 id="ac3">¿Por qué el mismo vídeo solo se queda sin sonido en un PC?</h2>
<p>Desde Windows 11 24H2, una instalación limpia puede no incluir el descodificador AC-3. Al actualizar a 24H2 se conserva si ya estaba instalado. Algunos fabricantes de PC también lo preinstalan.</p>
<p>Por ejemplo, una película tiene una pista en inglés en AAC y otra en español en AC-3. Si oyes la inglesa, los altavoces funcionan. Selecciona la pista en español y comprueba su formato antes de cambiar la configuración.</p>

<h2>Añade los descodificadores que faltan</h2>
{install}
<p>Vuelve a abrir la película en Reproductor multimedia. Ahora debería oírse.</p>

<h2>Si sigue sin sonar</h2>
<ul>
<li><strong>Elige otra pista de audio.</strong> Las películas en varios idiomas tienen más de una: busca el botón de idiomas y subtítulos en Reproductor multimedia.</li>
<li><strong>Cierra el reproductor por completo</strong> y vuelve a abrirlo. Solo entonces busca los descodificadores nuevos.</li>
<li><strong>Las películas protegidas</strong> de los Blu-ray y de los servicios de streaming no funcionan con LibreCodec.</li>
</ul>

<h2 id="decoder">Comprueba el descodificador activo tras la instalación</h2>
<p>Abre un terminal en la carpeta de instalación de LibreCodec y ejecuta <code>.\\lcctl.exe status</code>. En <strong>AUDIO</strong>, busca el formato de la pista. Un guion en la columna del descodificador indica que no se ha encontrado ninguno. Que aparezca un nombre no garantiza que se reproduzca ese archivo.</p>
<p>Prueba el archivo con <code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code> y sustituye la ruta por la tuya. Si se descodifica el audio, vuelve a abrir el reproductor y comprueba la pista y el volumen de la aplicación. El comprobador del navegador identifica el vídeo, no las pistas de audio.</p>
""",
    "faq": [
        ("¿Son lo mismo AC3 y EAC3?", "No. AC3 o AC-3 es Dolby Digital. EAC3, E-AC-3 o DD+ es Dolby Digital Plus. LibreCodec descodifica ambos. La extensión del archivo no indica qué pista está seleccionada."),
        ("¿Puedo convertir el sonido?", "Sí. HandBrake, que es gratis, puede crear una copia de la película con el sonido en AAC. Lleva su tiempo con cada película."),
        ("¿Funciona también con grabaciones de TV?", "Sí. LibreCodec muestra además sus subtítulos, incluido el teletexto, que Windows omite."),
    ],
    "sources": [
        ("Microsoft: códecs incluidos en Windows (en inglés)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: AC-3 y Windows 11 24H2", "https://support.microsoft.com/es-es/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("LibreCodec: identificar el descodificador activo (en inglés)", "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"),
    ],
}


# The file format checker runs locally in the browser.
CHECK = {
    "title": "Identifica el formato de fotos y vídeos: HEIC, HEVC o H.264",
    "description": "Comprueba si una foto es HEIC, JPEG o AVIF y si un vídeo MP4 o MOV usa HEVC o H.264. El análisis se hace en tu navegador sin subir el archivo.",
    "nav": "Identificar el formato",
    "h1": "¿HEIC o JPEG? ¿HEVC o H.264?",
    "link": "Comprueba el formato de una foto o un vídeo",
    "lead": "Elige una foto o un vídeo. El navegador lee las cabeceras del archivo sin depender del nombre ni de la extensión.",
    "select": "Elegir un archivo",
    "drop": "o arrástralo aquí",
    "private": "El archivo se queda en tu dispositivo. No hay que subir ni instalar nada.",
    "noscript": "Para analizar un archivo necesitas JavaScript en un navegador reciente. Puedes consultar el ejemplo y las guías sin activarlo.",
    "demo": "Ejemplo",
    "actual": "Tu archivo",
    "reset": "Borrar resultado",
    "examples": "Prueba un ejemplo",
    "codec": "Codificación",
    "tag": "Código",
    "photo": "Imágenes",
    "video": "Vídeos",
    "busy": "Leyendo cabeceras…",
    "unknown": "Formato no reconocido",
    "unreadable": "No se pudo leer",
    "single": "Elige un solo archivo",
    "advice": {
        "heic": "La imagen está en formato HEIF y usa HEVC. Si Fotos de Windows no la abre, comprueba la compatibilidad con ambos formatos.",
        "avif": "AVIF usa AV1, no HEVC. Intenta abrir la foto en un navegador actualizado antes de instalar un códec.",
        "heif": "El código identifica el contenedor HEIF, pero no basta para saber cómo se comprimió la imagen.",
        "image": "Este formato no necesita HEVC. Si la imagen no se abre, prueba otro visor o vuelve a copiar el original.",
        "hevc": "La primera pista de vídeo usa HEVC, también llamado H.265. Si no ves la imagen, compara las opciones para Windows.",
        "video": "La primera pista de vídeo usa un códec distinto de HEVC. Si ves la imagen pero no oyes nada, comprueba el audio.",
        "container": "Se ha identificado el contenedor, pero no el códec de vídeo. Puede que el archivo solo contenga audio.",
        "unknown": "Las cabeceras no son concluyentes o el formato no es compatible. Eso no significa que el archivo esté dañado.",
        "unreadable": "Comprueba que el archivo esté disponible en este dispositivo y vuelve a seleccionarlo.",
        "single": "Para comparar varios archivos, selecciónalos de uno en uno."
    },
    "faq": [
        [
            "¿Qué lee la página?",
            "Lee hasta 8 KiB en pequeños bloques para identificar las firmas de las imágenes y los códigos de formato. No reproduce, modifica ni conserva el archivo."
        ],
        [
            "¿Por qué no basta con la extensión?",
            "Una foto del iPhone puede convertirse a JPEG durante la transferencia. MP4 y MOV son contenedores: el vídeo puede usar HEVC, H.264 u otro códec. Se analiza la copia que recibe el navegador."
        ],
        [
            "¿El resultado indica si se podrá abrir el archivo?",
            "No. En los vídeos solo se lee la primera descripción de la primera pista de vídeo. No se comprueban el audio, los códecs instalados ni la integridad del archivo. MKV y WebM no son compatibles con esta herramienta."
        ]
    ]
}
