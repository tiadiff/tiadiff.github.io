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
        "jxl": "abrir-jxl-windows-11",
        "av1": "av1-windows-11",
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

JXL = {
    "title": "Cómo abrir archivos JXL (JPEG XL) en Windows 11 y 10",
    "description": "¿Una imagen .jxl no se abre en Windows? Mira qué navegadores muestran JPEG XL, cuándo basta la extensión gratuita de Microsoft y qué usar en Windows 10.",
    "nav": "Abrir imágenes JXL",
    "h1": "Cómo abrir archivos JXL (JPEG XL) en Windows 11 y 10",
    "answer": "Para ver una sola imagen, arrástrala a Chrome 155 o Firefox 158, o a una versión posterior. Para Fotos y el Explorador de archivos, desde Windows 11 24H2 existe la extensión gratuita de Microsoft. En Windows 10 y en versiones anteriores de Windows 11 no se puede instalar: ahí es LibreCodec quien añade JPEG XL.",
    "check_link": "Comprueba si una imagen es JPEG XL, JPEG o HEIC",
    "body": """
<h2>Tres opciones, comparadas</h2>
<div class="table" role="region" aria-label="Abrir imágenes JXL" tabindex="0"><table>
<thead><tr><th scope="col">Qué necesitas</th><th scope="col">Chrome o Firefox</th><th scope="col">Extensión de Microsoft</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Precio</th><td>Gratis</td><td>Gratis</td><td>Gratis</td></tr>
<tr><th scope="row">Windows 11 24H2 y posteriores</th><td>Sí</td><td>Sí</td><td>Sí</td></tr>
<tr><th scope="row">Windows 10 y Windows 11 hasta 23H2</th><td>Sí</td><td>No</td><td>Sí</td></tr>
<tr><th scope="row">Abre las imágenes en Fotos</th><td>No, en el navegador</td><td>Sí</td><td>Sí</td></tr>
<tr><th scope="row">Miniaturas en el Explorador de archivos</th><td>No</td><td>Sí</td><td>Sí</td></tr>
<tr><th scope="row">Añade también HEIC, HEVC y DTS</th><td>No</td><td>No</td><td>Sí</td></tr>
<tr><th scope="row">Firmado por una empresa conocida</th><td>Sí</td><td>Sí</td><td>Todavía no</td></tr>
</tbody></table></div>
<p>Edge todavía no muestra JPEG XL. La versión 159 descarga el archivo en vez de abrirlo.</p>

<h2>Desde Windows 11 24H2, prueba primero la de Microsoft</h2>
<p>Pulsa <em>Win + R</em>, escribe <code>winver</code> y mira la versión. A partir de la 24H2, instala <a href="https://apps.microsoft.com/detail/9mzprth5c0tb">JPEG XL Image Extension</a>, cierra Fotos y vuelve a abrirla. Si las imágenes se ven, no necesitas nada más.</p>

<h2>En Windows 10 o un Windows 11 anterior, añade LibreCodec</h2>
{install}
<p>Abre la imagen en Fotos y busca su miniatura en el Explorador de archivos. Las pruebas automáticas se hacen en Windows 11 y Windows Server. Si una imagen no se abre en Windows 10, <a href="{repo}/issues">cuéntanoslo</a>.</p>

<h2>Si la imagen sigue sin abrirse</h2>
<ul>
<li><strong>No le pongas la extensión <code>.jpg</code>.</strong> Cambia el nombre, no el formato que hay dentro.</li>
<li><strong>Comprueba qué es.</strong> El <a href="{check}">comprobador de formatos</a> reconoce JPEG XL en el navegador, sin subir la imagen.</li>
<li><strong>Cierra la sesión de Windows y vuelve a entrar</strong> si faltan las miniaturas justo después de la instalación.</li>
</ul>
""",
    "faq": [
        ("¿JXL es lo mismo que JPEG?", "No. JPEG XL es un formato más nuevo. Un JPEG se puede guardar dentro de un archivo JXL sin perder nada, pero los programas que solo conocen JPEG no pueden leerlo."),
        ("¿Puedo pasar una imagen JXL a JPEG?", "Sí. Ábrela en Fotos y usa <em>Guardar como</em>. LibreCodec solo abre archivos, no los guarda."),
        ("Ya tengo la extensión de Microsoft. ¿Necesito LibreCodec?", "Para JPEG XL, no. Sirve para lo que esa extensión no incluye, como las fotos HEIC, los vídeos HEVC y el sonido DTS."),
    ],
    "sources": [
        ("Microsoft Store: JPEG XL Image Extension", "https://apps.microsoft.com/detail/9mzprth5c0tb"),
        ("Chrome for Developers: JPEG XL en Chrome (en inglés)", "https://developer.chrome.com/blog/jpeg-xl-in-chrome"),
        ("Firefox 158: notas de la versión (en inglés)", "https://www.firefox.com/en-US/firefox/158.0/releasenotes/"),
        ("JPEG XL: novedades sobre Windows, Chrome y Firefox (en inglés)", "https://jpegxl.com/news/"),
    ],
}

AV1 = {
    "title": "Cómo reproducir vídeos AV1 en Windows 11 y 10 gratis",
    "description": "¿Un vídeo AV1 no se reproduce en Windows? Comprueba el códec, compara la extensión de Microsoft, VLC y LibreCodec y mira si tu tarjeta gráfica lo descodifica.",
    "nav": "Reproducir vídeos AV1",
    "h1": "Cómo reproducir vídeos AV1 en Windows 11 y 10",
    "answer": "Prueba primero a abrir el vídeo: algunos PC ya tienen un descodificador de AV1. Si falta, lo añade la extensión gratuita de Microsoft desde la tienda, y VLC trae el suyo. LibreCodec añade AV1 sin pasar por la tienda, junto con HEVC y DTS.",
    "check_link": "Comprueba si tu vídeo MP4 o MOV usa AV1 o HEVC",
    "body": """
<h2>¿Es realmente AV1?</h2>
<p>La extensión del archivo no lo dice. Un <code>.mp4</code>, <code>.mkv</code> o <code>.webm</code> puede contener AV1, HEVC, VP9 o H.264. El <a href="{check}">comprobador de formatos</a> lee MP4 y MOV en el navegador. Para MKV y WebM, abre el archivo en <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a> y mira <em>Formato</em> en la sección <em>Vídeo</em>.</p>

<h2>Tres opciones, comparadas</h2>
<div class="table" role="region" aria-label="Reproducir vídeos AV1" tabindex="0"><table>
<thead><tr><th scope="col">Qué necesitas</th><th scope="col">Extensión de Microsoft</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Precio</th><td>Gratis</td><td>Gratis</td><td>Gratis</td></tr>
<tr><th scope="row">Funciona en Reproductor multimedia y Fotos</th><td>Sí</td><td>No, en VLC</td><td>Sí</td></tr>
<tr><th scope="row">Miniaturas en el Explorador de archivos</th><td>Sí</td><td>No</td><td>Sí</td></tr>
<tr><th scope="row">Se instala sin Microsoft Store</th><td>No</td><td>Sí</td><td>Sí</td></tr>
<tr><th scope="row">HEVC, DTS, ProRes y otros</th><td>No</td><td>Sí, en VLC</td><td>Sí</td></tr>
<tr><th scope="row">Firmado por una empresa conocida</th><td>Sí</td><td>Sí</td><td>Todavía no</td></tr>
</tbody></table></div>
<p>Si solo te falta AV1, empieza por <a href="https://apps.microsoft.com/detail/9mvzqvxjbq9v">AV1 Video Extension</a>. Para un único vídeo basta con <a href="https://www.videolan.org/vlc/">VLC</a>.</p>

<h2>Añade AV1 a Windows con LibreCodec</h2>
{install}
<p>Cierra Reproductor multimedia y vuelve a abrir el vídeo.</p>

<h2 id="graphics-card">Qué tarjetas gráficas descodifican AV1</h2>
<p>Con una de estas, el vídeo se reproduce sin cargar el procesador:</p>
<ul>
<li><strong>Intel:</strong> la gráfica de los procesadores Core desde la 11.ª generación y las tarjetas Arc.</li>
<li><strong>NVIDIA:</strong> GeForce RTX serie 30 y posteriores.</li>
<li><strong>AMD:</strong> Radeon RX serie 6000 y posteriores, excepto RX 6400 y RX 6500 XT.</li>
</ul>
<p>LibreCodec también puede decirte qué sabe hacer tu PC. Abre un terminal en su carpeta de instalación, ejecuta <code>.\\lcctl.exe status</code> y busca <code>av1</code> en <strong>GPU DECODING</strong>.</p>

<h2>Si el vídeo va a tirones</h2>
<p>Sin una tarjeta adecuada trabaja el procesador. El 4K a 60 fotogramas por segundo puede ser demasiado para uno antiguo: busca una versión en 1080p. Si la tarjeta es adecuada, actualiza primero su controlador.</p>
""",
    "faq": [
        ("¿AV1 y AVIF son lo mismo?", "Son parientes. AV1 comprime vídeo y AVIF es un formato de imagen que usa el mismo método. LibreCodec abre los dos."),
        ("¿LibreCodec ayuda con el AV1 de las páginas web?", "En Firefox, sí: si tu tarjeta gráfica conoce AV1, hace ella el trabajo en lugar del procesador. Chrome tiene su propio descodificador."),
        ("¿Puedo convertir el vídeo?", "Sí. HandBrake, que es gratis, lo pasa a H.264. Lleva tiempo y se pierde un poco de calidad."),
    ],
    "sources": [
        ("Microsoft: códecs incluidos en Windows (en inglés)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: más códecs desde la tienda (en inglés)", "https://support.microsoft.com/en-us/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("Intel: AV1 desde la 11.ª generación (en inglés)", "https://www.intel.com/content/www/us/en/support/articles/000092831/graphics.html"),
        ("NVIDIA: AV1 en GeForce RTX 30 (en inglés)", "https://www.nvidia.com/en-us/geforce/news/rtx-30-series-av1-decoding/"),
        ("AMD: Radeon RX 6500 XT, sin descodificación de AV1 (en inglés)", "https://www.amd.com/en/products/graphics/desktops/radeon/6000-series/amd-radeon-rx-6500-xt.html"),
    ],
}


# The file format checker runs locally in the browser.
CHECK = {
    "title": "Identifica el formato de fotos y vídeos: HEIC, HEVC o H.264",
    "description": "¿Tu vídeo MP4 o MOV usa AV1, HEVC o H.264? También puedes distinguir JPEG XL de JPEG, HEIC y AVIF. Compruébalo en el navegador sin subir el archivo.",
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
        "av1": "La primera pista de vídeo usa AV1. Su código es av01, con un cero. No lo confundas con avc1, que indica H.264.",
        "jxl": "La imagen está en formato JPEG XL. Cambiar la extensión de .jxl a .jpg no la convierte en JPEG.",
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

WORKSHOP = {
    "index": "Guías por tipo de archivo",
    "version": "A partir de LibreCodec 0.16.0",
    "how": "Pruébalo en tu equipo",
    "gallery": "Galería de pruebas de LibreCodec",
    "pair": [
        "Antes: iconos genéricos para las fotos de Canon y Fujifilm",
        "Después: miniaturas en la misma carpeta"
    ],
    "articles": {
        "raw": {
            "slug": "abrir-fotos-raw-windows-11",
            "nav": "Fotos RAW",
            "title": "Cómo abrir imágenes RAW en Fotos de Windows 11",
            "description": "Abre fotos RAW de Canon, Nikon, Sony y Fujifilm en Windows 11. Comprueba el archivo original y descubre cuándo necesitas un programa de revelado.",
            "answer": "Para ver un RAW no hace falta convertirlo. Fotos puede mostrar la imagen que la cámara guardó dentro del archivo. No es lo mismo que revelar los datos del sensor.",
            "steps": [
                "Copia al equipo un original CR3, NEF, ARW, RAF, ORF o RW2. Conserva también los archivos auxiliares.",
                "Haz clic con el botón derecho en la imagen y elige Abrir con → Fotos. Si ya funciona, no tienes que cambiar nada.",
                "Si Fotos no reconoce el formato, instala LibreCodec, cierra Fotos y abre de nuevo la misma imagen. La extensión RAW de Microsoft conserva la prioridad para los formatos que reconoce."
            ],
            "question": "¿Por qué cambian los colores en el editor?",
            "reply": "La cámara crea la vista previa con sus propios ajustes. El programa de revelado puede aplicar otro perfil. Ajusta el balance de blancos y la exposición en el RAW original.",
            "caption": "Prueba del proyecto: un archivo CR3 de una Canon EOS R3 abierto en Fotos.",
            "alt": "Fotos muestra un robot gris en la imagen Canon EOS R3.cr3."
        },
        "proraw": {
            "slug": "abrir-apple-proraw-dng-windows",
            "nav": "Apple ProRAW",
            "title": "Abrir fotos Apple ProRAW y DNG del iPhone en Windows 11",
            "description": "¿No puedes abrir una foto ProRAW en el PC? Transfiere el DNG original del iPhone y comprueba qué cambia con JPEG XL en los DNG recientes.",
            "answer": "Apple ProRAW usa la extensión .dng, pero no todos los DNG son ProRAW. Algunos iPhone guardan JPEG XL en un DNG 1.7. Un lector de versiones anteriores puede no admitirlo.",
            "steps": [
                "Transfiere el original sin modificar desde el iPhone o iCloud. Espera a que termine la descarga antes de abrir Fotos.",
                "En el Explorador de archivos elige Ver → Mostrar → Extensiones de nombre de archivo. Si ves .jpg o .heic, busca el original en vez de cambiar el nombre de la copia.",
                "Abre el DNG en Fotos con LibreCodec instalado. Si solo se abre un DNG antiguo, prueba el nuevo en un editor compatible con ProRAW."
            ],
            "question": "¿La miniatura confirma que es ProRAW?",
            "reply": "No. Otros teléfonos también crean DNG. Comprueba el formato en Fotos en el iPhone. Para editar los datos ProRAW usa un editor compatible.",
            "caption": "En la carpeta hay un DNG de un iPhone 12 Pro, otro de un Nexus 5X y un archivo DNG 1.7 de prueba independiente.",
            "alt": "El paisaje del iPhone y el teclado del Nexus en la fila central son archivos DNG."
        },
        "camera": {
            "slug": "miniaturas-cr3-nef-arw-explorador",
            "nav": "Miniaturas RAW",
            "title": "Miniaturas CR3, NEF y ARW en el Explorador de Windows 11",
            "description": "¿Solo ves iconos en las fotos de Canon, Nikon o Sony? Usa un JPEG para distinguir un ajuste del Explorador de un problema con el formato RAW.",
            "answer": "Coloca un JPEG y un RAW en la misma carpeta local. Si faltan ambas miniaturas, revisa primero la vista. Si solo falta la del RAW, comprueba la compatibilidad con la cámara.",
            "steps": [
                "Elige Ver → Iconos grandes en el Explorador. El panel de vista previa es otra función.",
                "En Opciones de carpeta → Ver, desmarca Mostrar siempre iconos, nunca vistas en miniatura. Descarga los archivos que aún estén en la nube.",
                "Prueba el CR3, NEF o ARW en Fotos. Tras instalar LibreCodec, vuelve a abrir la carpeta y compara el resultado."
            ],
            "question": "¿Por qué solo faltan imágenes de una cámara?",
            "reply": "Una misma extensión puede contener datos distintos según el modelo. Compara dos originales y anota el modelo y el modo de captura. No borres las fotos para regenerar miniaturas.",
            "caption": "La misma carpeta antes y después. Cambian las fotos de Canon y Fujifilm; el DNG del iPhone ya tenía miniatura. Selecciona una imagen para ampliarla."
        },
        "office": {
            "slug": "miniaturas-word-excel-powerpoint-sin-office",
            "nav": "Miniaturas de Office",
            "title": "Miniaturas de Word, Excel y PowerPoint sin instalar Office",
            "description": "Muestra miniaturas DOCX, XLSX y PPTX en el Explorador de Windows 11 sin Office. Averigua por qué algunos documentos siguen mostrando solo un icono.",
            "answer": "LibreCodec puede mostrar el principio de un documento en lugar del icono genérico. Para identificarlo en una carpeta no necesitas Word, Excel ni PowerPoint.",
            "steps": [
                "Elige un DOCX, XLSX o PPTX local sin contraseña. Compáralo con una foto que ya tenga miniatura.",
                "Activa los iconos muy grandes en el Explorador. Busca la primera página, las primeras celdas o la primera diapositiva, no el panel de vista previa.",
                "Si aún aparece un icono, prueba otro documento del mismo tipo. Un archivo dañado o protegido con contraseña puede no tener miniatura."
            ],
            "question": "¿Puedo leer y editar todas las páginas?",
            "reply": "No. La miniatura sirve para elegir el archivo. Para comprobar fórmulas, diseño y otras páginas, ábrelo en una aplicación compatible.",
            "caption": "Celdas A1:D4 del libro de prueba, no una captura de pantalla. Las primeras filas permiten reconocer la tabla."
        },
        "cad": {
            "slug": "miniaturas-cad-3d-step-stl-3mf",
            "nav": "CAD y 3D",
            "title": "Miniaturas CAD y 3D de STEP, STL y 3MF en el Explorador",
            "description": "Identifica piezas y conjuntos en Windows 11. Descubre cuándo LibreCodec dibuja el modelo y cuándo necesita una imagen guardada por el programa CAD.",
            "answer": "Para STEP y STL se puede generar una vista a partir de la geometría. Algunos formatos nativos, como FCStd de FreeCAD, necesitan una imagen dentro del documento.",
            "steps": [
                "Descarga el modelo y las piezas vinculadas. Selecciona iconos muy grandes en el Explorador y compara un .step o .stp con un .stl o .3mf.",
                "Si solo se ve la miniatura de la exportación, revisa si el programa CAD guarda una vista previa en el documento.",
                "Activa la opción de guardar miniaturas en FreeCAD y guarda una copia de prueba. Actualiza la carpeta y compara las versiones."
            ],
            "question": "¿La miniatura indica si puedo imprimir la pieza?",
            "reply": "No. Comprueba las unidades, las medidas, las paredes y la malla en el programa CAD o el laminador. Una imagen incrustada puede estar desactualizada.",
            "caption": "Vistas incrustadas de piezas y conjuntos de prueba. No son imágenes generadas a partir de STEP.",
            "alt": "Cuadrícula de piezas mecánicas, entre ellas una palanca y una carcasa."
        },
        "midi": {
            "slug": "reproducir-midi-karaoke-kar-windows",
            "nav": "MIDI y karaoke",
            "title": "Reproducir MIDI y karaoke KAR con letra en Windows 11",
            "description": "Abre MID, MIDI, RMI y KAR en el Reproductor multimedia. Descubre por qué algunas canciones muestran letra sincronizada y otras solo música.",
            "answer": "Un MIDI contiene notas e instrucciones, no una voz grabada. LibreCodec usa los instrumentos de Windows y muestra la letra sincronizada si el archivo la incluye.",
            "steps": [
                "Copia un archivo .mid, .midi, .rmi o .kar al equipo. Elige Abrir con → Reproductor multimedia.",
                "Para probar el karaoke elige un KAR con letra sincronizada. Observa la línea resaltada y la siguiente.",
                "Salta a otra estrofa. Si solo oyes música, compara el archivo con un KAR que sepas que tiene letra."
            ],
            "question": "¿Se puede obtener la letra de un MP3?",
            "reply": "No. Esta función lee eventos de texto del archivo MIDI. No transcribe el audio ni separa la voz de los instrumentos.",
            "caption": "Prueba con Fra Martino: la línea actual está resaltada y las siguientes quedan a la vista.",
            "alt": "El reproductor muestra «Fra Martino» en amarillo sobre «campanaro»."
        },
        "av2": {
            "slug": "reproducir-video-av2-windows-11",
            "nav": "Vídeo AV2",
            "title": "Cómo reproducir vídeo AV2 en Windows 11 y distinguirlo de AV1",
            "description": "Comprueba el códec de un MP4, MKV o WebM, abre un vídeo AV2 con LibreCodec y averigua por qué puede dar saltos con 10 bits o alta resolución.",
            "answer": "AV2 y AV1 son códecs distintos. La extensión .mp4 identifica el contenedor, no el códec de vídeo. LibreCodec usa dav2d para decodificar AV2 en la CPU.",
            "steps": [
                "Abre el archivo en MediaInfo. En Vídeo comprueba si figura AV2 y anota la resolución, los fotogramas por segundo y la profundidad de color.",
                "Tras instalar LibreCodec, abre una copia local en el Reproductor multimedia. Además de MP4, MKV y WebM puedes encontrar IVF, OBU y .av2.",
                "Si hay saltos, compara con un vídeo AV2 más pequeño y observa el uso de la CPU. La alta resolución y los 10 bits pueden exigir más tiempo por fotograma."
            ],
            "question": "¿Basta con la extensión AV1 para ver AV2?",
            "reply": "No. Necesitas un decodificador AV2. Si la imagen es fluida pero no hay sonido, comprueba la pista de audio por separado.",
            "caption": "Muestra del proyecto: MP4 es el contenedor y AV2 el flujo de vídeo. Los 30 fotogramas no miden el rendimiento del equipo."
        }
    }
}
