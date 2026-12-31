"""LibreCodec pages in English."""

LANGUAGE = {
    "code": "en",
    "html": "en",
    "og": "en_US",
    "name": "English",
    "hint": "This page is also available in English.",
    "slugs": {
        "home": "",
        "check": "check-file-format",
        "hevc": "hevc-windows-11",
        "heic": "heic-windows-11",
        "sound": "no-sound-dts-dolby",
    },
}

COMMON = {
    "navigation": "Breadcrumbs",
    "skip": "Skip to content",
    "guides": "Guides",
    "source": "Source code",
    "languages": "Language",
    "download": "Download LibreCodec",
    "download_short": "Download",
    "download_note": "Free ZIP, {size} MB, for 64-bit Windows 11 and 10",
    "version": "Version {version}",
    "copy": "Copy",
    "copied": "Copied",
    "short_answer": "Short answer",
    "questions": "Questions",
    "more_guides": "More guides",
    "checked": "Checked on {date}",
    "sources": "Sources",
    "footer_licence": "Open source under the MIT License. It contains FFmpeg, dav1d, libjxl and other software with their own licences.",
    "footer_patents": "Some formats, above all HEVC, are covered by patents in some countries. LibreCodec comes without a patent licence: find out whether you need one before you put it into a product.",
    "footer_trademark": "LibreCodec is not related to Microsoft, Apple or the owners of the formats. Their names are used to say what it works with.",
    "footer_problem": "Report a file that does not open",
    "footer_projects": "Other programs by tiadiff",
}

INSTALL = """
<div class="note"><p>LibreCodec is unsigned. Before running the installer, <a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.md#installation">check where the package came from</a>. If Windows blocks it, keep your security settings on.</p></div>
<ol class="steps">
  <li><strong>Download the ZIP</strong> and choose <em>Extract All</em>.</li>
  <li><strong>Start <code>install.cmd</code></strong> in the new folder, and let it make changes.</li>
  <li><strong>Close and reopen the apps</strong> that should use the new formats.</li>
</ol>
"""

HOME = {
    "title": "LibreCodec: free HEVC, HEIC and AV1 codecs for Windows 11 and 10",
    "description": "Open HEVC videos, HEIC photos, AV1, DTS and hundreds of other formats in the Windows apps you already use. Free, open source, and it updates itself.",
    "h1": "HEVC, HEIC and AV1 in the Windows apps you already use",
    "lead": "LibreCodec adds the decoders that Windows lacks. Media Player, Photos and File Explorer then open iPhone photos, 4K videos and films that had no sound. It is free and open source, and it keeps itself up to date.",
    "demo_label": "The same files, before and after",
    "demo_alone": "Windows alone",
    "demo_with": "With LibreCodec",
    "demo": [
        ("IMG_4021.HEIC", "HEIC photo", "Needs an extension", "Opens"),
        ("drone-4k.mp4", "HEVC video", "Codec missing", "Plays"),
        ("film.mkv", "DTS sound", "No sound", "Plays with sound"),
        ("A001_C003.mov", "Apple ProRes", "Codec missing", "Plays"),
        ("poster.jxl", "JPEG XL", "Needs an extension", "Opens"),
        ("tv.ts", "TV recording", "No subtitles", "Plays with subtitles"),
    ],
    "demo_note": "On a PC without extra codecs. Some manufacturers include a few of them.",
    "proof_title": "How much more plays",
    "proof_text": "The developers of FFmpeg keep a collection of difficult and rare files. The engine of Windows 11 Media Player was tried with 3,912 of them, films and sounds.",
    "proof_alone": "Windows alone",
    "proof_with": "With LibreCodec 0.15.0",
    "proof_note": "With the files of an ordinary computer, Windows alone does much better than this. <a href=\"{repo}/blob/main/CHANGELOG.md\">How it was measured</a>.",
    "sound_link": "Check a silent audio track",
    "formats_title": "What it opens",
    "formats": [
        ("Video", "HEVC (H.265) and AV1, also in HDR, VVC, VP9, MPEG-2, VC-1, 10-bit H.264"),
        ("From cameras and editing", "ProRes, DNxHD and DNxHR, CineForm, 4:2:2 HEVC and H.264, MXF files"),
        ("Photos and pictures", "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG and more, with thumbnails in File Explorer"),
        ("Sound", "Dolby Digital (AC-3), Dolby Digital Plus (E-AC-3), TrueHD, DTS and DTS-HD, multichannel Opus and AAC, Monkey's Audio, DSD"),
        ("Subtitles", "Teletext and DVB from TV recordings, Blu-ray and DVD subtitles, WebVTT"),
        ("Unfinished and old files", "Recordings interrupted in OBS Studio, RealMedia, Flash video, and about 280 kinds of files that Windows does not know"),
    ],
    "install_title": "Install it",
    "install_other_title": "Or with one command",
    "install_other": "In PowerShell, this downloads the latest version, checks it and installs it:",
    "install_remove": "To remove it, look for <strong>HEVC, HEIC, &amp; More LibreCodec</strong> in <em>Settings &gt; Apps</em>. Nothing is left behind.",
    "limits_title": "Good to know before you install",
    "limits": [
        "<strong>Edge</strong> plays HEVC on web pages only with Microsoft's own extension. Chrome and Opera have their own decoder. Firefox uses LibreCodec, if your graphics card can decode HEVC.",
        "<strong>Protected films</strong> from Blu-ray discs and streaming services do not play.",
        "<strong>Snapdragon PCs</strong> are not supported. It needs a processor from Intel or AMD.",
        "<strong>It opens files, it does not convert them.</strong>",
        "<strong>For a single film</strong> you may not need it: VLC is free too, and has its own codecs.",
    ],
    "updates_title": "It keeps itself up to date",
    "updates": "Once a day Windows looks for a new stable version on GitHub, checks it and installs it, without windows or questions. It waits when your connection has a data limit, and you can turn this off. Versions before 0.15.0 cannot do it yet: install the new one over them once.",
    "faq": [
        ("Is LibreCodec really free?", "Yes. The source code is public, under the MIT License. There are no ads, no account and no paid version."),
        ("Is it safe?", "GitHub builds every version from the public source code, and Microsoft Defender checks it before it is published. Anyone can <a href=\"{repo}#installation\">verify that a download comes from there</a>. It is not signed by a company yet, so Windows shows a warning."),
        ("Do I still need the HEVC Video Extensions from the Microsoft Store?", "Not for Media Player, Photos and File Explorer. You need them for HEVC videos on web pages in Edge. If they are installed, Windows keeps using them first."),
        ("Which versions of Windows does it need?", "A 64-bit Windows 11, or Windows 10 from version 1809."),
    ],
}

HEVC = {
    "title": "How to play HEVC (H.265) videos on Windows 11 for free",
    "description": "Cannot play an MP4 or MOV on Windows 11? Check for HEVC, tell errors 0xC00D5212 and 0xC00D36C4 apart and compare three ways to play the video.",
    "nav": "Play HEVC videos",
    "h1": "How to play HEVC (H.265) videos on Windows 11",
    "answer": "MP4 and MOV are containers. The video may use HEVC (H.265) or H.264. Try playing it first. If it works, you need nothing else. For HEVC that will not play, you can use VLC for that file or add a decoder to Windows apps.",
    "check_link": "Check whether your MP4 or MOV uses HEVC or H.264",
    "body": """
<h2>What do errors 0xC00D5212 and 0xC00D36C4 mean?</h2>
<p><code>0xC00D5212</code> · Windows could not find a suitable decoder for playback. The code alone does not identify HEVC. If you see a picture but hear nothing, check the <a href="/librecodec/no-sound-dts-dolby/">audio track</a> first.</p>
<p><code>0xC00D36C4</code> · Windows does not recognise the stream type. Compare the size with the original and copy it again if incomplete. For a complete file, check the <a href="{home}#formats">supported formats</a>.</p>

<h2>Three ways, compared</h2>
<div class="table"><table>
<thead><tr><th></th><th>Microsoft's extension</th><th>VLC</th><th>LibreCodec</th></tr></thead>
<tbody>
<tr><th>Price</th><td>Check the Store</td><td>Free</td><td>Free</td></tr>
<tr><th>Plays in Media Player and Photos</th><td>Yes</td><td>No, in VLC</td><td>Yes</td></tr>
<tr><th>Opens iPhone photos in Photos</th><td>Yes, with the free HEIF extension</td><td>No</td><td>Yes</td></tr>
<tr><th>Thumbnails in File Explorer</th><td>Yes</td><td>No</td><td>Yes</td></tr>
<tr><th>HEVC on web pages in Edge</th><td>Yes</td><td>No</td><td>No</td></tr>
<tr><th>DTS sound, ProRes and others</th><td>No</td><td>Yes, in VLC</td><td>Yes</td></tr>
<tr><th>Signed by a known company</th><td>Yes</td><td>Yes</td><td>Not yet</td></tr>
</tbody></table></div>
<p>For a single video, try <a href="https://www.videolan.org/vlc/">VLC</a>, which uses its own decoders. To open the files in Windows apps, compare <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">Microsoft’s extensions</a> with LibreCodec. Store prices can vary.</p>

<h2>Add HEVC to Windows with LibreCodec</h2>
{install}
<p>Now a double-click plays the video in Media Player, and File Explorer shows its thumbnail.</p>

<h2>If a 4K video stutters</h2>
<p>LibreCodec uses the graphics card when it can decode the video, and the processor when it cannot. Most cards of the last years know the HEVC of phones and drones. Cameras often record in 4:2:2, which many NVIDIA and AMD cards do not know. Then the graphics inside an Intel processor can do the work, if it is turned on. <a href="{repo}/blob/main/docs/troubleshooting.md">Troubleshooting</a> shows how to find out.</p>

<h2>HEVC on web pages</h2>
<ul>
<li><strong>Chrome and Opera</strong> play it by themselves, if your graphics card can decode it.</li>
<li><strong>Firefox</strong> plays it with LibreCodec, under the same condition.</li>
<li><strong>Edge</strong> only accepts Microsoft's extension.</li>
</ul>
""",
    "faq": [
        ("Why does my iPhone record in HEVC?", "Because the files are smaller at the same quality. To record in H.264 from now on, open <em>Settings &gt; Camera &gt; Formats</em> on the iPhone and choose <em>Most Compatible</em>."),
        ("Can I convert the videos instead?", "Yes. HandBrake, which is free, turns them into H.264. It takes time, and a little quality is lost."),
        ("Does it work on Windows 10?", "Yes, from version 1809, with 64 bits."),
    ],
    "sources": [
        ("Microsoft: Media Foundation error definitions", "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"),
        ("Microsoft: codecs included with Windows", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: Photos can't view this file type", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: HEIF and HEVC media on Apple devices", "https://support.apple.com/en-us/116944"),
    ],
}

HEIC = {
    "title": "How to open HEIC photos on Windows 11 and 10 for free",
    "description": "Open iPhone HEIC photos on Windows 11 or 10. Check if a photo is already a JPEG, see which extensions Photos needs and keep your original file.",
    "nav": "Open HEIC photos",
    "h1": "How to open HEIC photos on Windows 11 and 10",
    "answer": "Open a photo in Windows Photos. If you can see it, you need nothing else. If Photos asks for an extension, check the copy on your PC first. Your iPhone may have converted it to JPEG during transfer.",
    "check_link": "Check whether a photo is HEIC, JPEG or AVIF",
    "body": """
<h2>Why does Photos ask for a video extension for a picture?</h2>
<p>A HEIC file stores an image compressed with HEVC inside a HEIF container. That is why Microsoft lists <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">two extensions, HEIF and HEVC</a>. You might already have them. A JPEG will not benefit from an HEVC decoder.</p>

<h2>Open HEIC photos with LibreCodec</h2>
{install}
<p>HEIC photos now open in Photos, and File Explorer shows their thumbnails. The same goes for AVIF and JPEG XL, which more and more websites use.</p>

<h2>If you only have a few photos</h2>
<ul>
<li><strong>Copy them with a cable.</strong> The iPhone can turn them into JPEG on the way. It does so when <em>Settings &gt; Apps &gt; Photos</em> is set to <em>Automatic</em>, at the bottom of the page.</li>
<li><strong>Take JPEG photos from now on.</strong> On the iPhone, open <em>Settings &gt; Camera &gt; Formats</em> and choose <em>Most Compatible</em>. The files are larger.</li>
<li><strong>Be careful with online converters.</strong> They work, but your photos go to somebody else's server.</li>
</ul>

<h2>If a photo still does not open</h2>
<ul>
<li>Close Photos completely and open it again.</li>
<li>Sign out of Windows and in again, above all if somebody else has installed LibreCodec on this PC.</li>
<li>Check the file: a photo that was not copied to the end does not open anywhere.</li>
</ul>
<p>If it is still closed after that, <a href="{repo}/issues">tell us about it</a>. Of 466 HEIC and AVIF photos from phones, cameras and test collections, only the seven that are broken on purpose do not open.</p>
""",
    "faq": [
        ("What is the difference between HEIC and HEIF?", "HEIF is the container, like a box for pictures. A HEIC file is such a box with pictures in HEVC. An AVIF file is the same idea with AV1."),
        ("Can I save a HEIC photo as JPEG?", "Yes. Open it in Photos and use <em>Save as</em>. LibreCodec itself only opens files, it does not save them."),
        ("Do I lose quality?", "No. The photo is only read, and the file stays as it is."),
    ],
    "sources": [
        ("Microsoft: Photos can't view this file type", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: HEIF and HEVC media on Apple devices", "https://support.apple.com/en-us/116944"),
    ],
}

SOUND = {
    "title": "Video with no sound on Windows 11: AC-3, E-AC-3 and DTS",
    "description": "Picture but no sound in an MKV or MP4? Identify AC-3, E-AC-3 or DTS, check the selected track and see why Dolby Digital can be missing in Windows 11 24H2.",
    "nav": "Fix missing sound",
    "h1": "The video plays on Windows 11, but there is no sound",
    "answer": "If music is silent too, check the volume and output device. If just one video is silent, try a different audio track first. A missing decoder is one possible cause, not the only one.",
    "body": """
<h2>How to identify the audio track</h2>
<p>Open the file in <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a>. Look for <em>Format</em> in the <em>Audio</em> section for the selected track, not in Video. MP4 and MKV are containers, not audio codecs.</p>

<h2>Which sound Windows 11 knows</h2>
<div class="table" role="region" aria-label="Fix missing sound" tabindex="0"><table>
<thead><tr><th scope="col">Format</th><th scope="col">Where you find it</th><th scope="col">Windows 11 alone</th><th scope="col">With LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">AAC, MP3, FLAC</th><td>Phones, the web, music</td><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">Dolby Digital (AC-3)</th><td>TV recordings, DVDs, films</td><td>Not bundled from 24H2</td><td>Yes</td></tr>
<tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>MKV and MP4 files</td><td>Depends on the installed decoders</td><td>Yes</td></tr>
<tr><th scope="row">DTS, DTS-HD</th><td>Blu-ray films, <code>.mkv</code> files</td><td>No</td><td>Yes</td></tr>
<tr><th scope="row">Dolby TrueHD</th><td>Blu-ray films</td><td>No</td><td>Yes</td></tr>
</tbody></table></div>

<h2 id="ac3">Why is the video silent on just one PC?</h2>
<p>Starting with Windows 11 24H2, a clean installation may not have the AC-3 decoder. An upgrade to 24H2 keeps it if it was already there. Some PC makers also supply it. This explains why the same film can be silent on one PC and play with sound on another.</p>
<p>For example, a film has two tracks: AAC in English and AC-3 in Italian. If you can hear the English track, the speakers work. Select the Italian track and check its format before changing any settings.</p>

<h2>Add the missing decoders</h2>
{install}
<p>Open the film again in Media Player. The sound should be there.</p>

<h2>If it is still silent</h2>
<ul>
<li><strong>Choose another sound track.</strong> Films in several languages have more than one: look for the button for languages and subtitles in Media Player.</li>
<li><strong>Close the player completely</strong> and start it again. It looks for new decoders only then.</li>
<li><strong>Protected films</strong> from Blu-ray discs and streaming services do not play with LibreCodec.</li>
</ul>

<h2 id="decoder">Check the active decoder after installation</h2>
<p>In the LibreCodec installation folder, open a terminal and run <code>.\\lcctl.exe status</code>. In <strong>AUDIO</strong>, look for the row that matches the track. A dash in the decoder column means the tool did not find one. The name of a decoder alone does not prove that this file plays.</p>
<p>To test the file itself, use <code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code> with your own path. If the audio decodes, close and reopen the player and check the selected track and the app volume. The browser format checker identifies video, not audio tracks.</p>
""",
    "faq": [
        ("Are AC3 and EAC3 the same?", "No. AC3 or AC-3 is Dolby Digital. EAC3, E-AC-3 or DD+ is Dolby Digital Plus. LibreCodec can decode both. The file extension alone does not tell you which track is selected."),
        ("Can I convert the sound instead?", "Yes. HandBrake, which is free, can write a copy of the film with sound in AAC. That takes time for every film."),
        ("Does it also work with recordings from TV?", "Yes. LibreCodec also shows their subtitles, teletext included, which Windows leaves out."),
    ],
    "sources": [
        ("Microsoft: codecs included with Windows", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: AC-3 and Windows 11 24H2", "https://support.microsoft.com/en-us/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("LibreCodec: identifying the active decoder", "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"),
    ],
}


# The file format checker runs locally in the browser.
CHECK = {
    "title": "Check photo and video formats: HEIC, HEVC or H.264?",
    "description": "Find out if a photo is HEIC, JPEG or AVIF and whether an MP4 or MOV uses HEVC or H.264. The check runs in your browser without uploading your file.",
    "nav": "File format checker",
    "h1": "HEIC or JPEG? HEVC or H.264?",
    "link": "Check the format of a photo or video",
    "lead": "Choose a photo or video. Your browser checks the file headers instead of guessing from the name or extension.",
    "select": "Choose a file",
    "drop": "or drop it here",
    "private": "Your file stays on this device. Nothing to upload or install.",
    "noscript": "Checking a file requires JavaScript in a modern browser. You can still read the example and the guides.",
    "demo": "Example",
    "actual": "Your file",
    "reset": "Clear",
    "examples": "Try an example",
    "codec": "Encoding",
    "tag": "Code",
    "photo": "Images",
    "video": "Video",
    "busy": "Reading headers…",
    "unknown": "Format not recognised",
    "unreadable": "Could not read this file",
    "single": "Choose one file",
    "advice": {
        "heic": "This photo uses the HEIF container and HEVC compression. If Windows Photos cannot open it, check support for both.",
        "avif": "AVIF uses AV1, not HEVC. Try opening the photo in a current browser before installing a codec.",
        "heif": "The header identifies a HEIF container but does not tell us how the image was compressed.",
        "image": "This format does not require HEVC. If the image will not open, try another viewer or copy the original again.",
        "hevc": "The first video track uses HEVC, also called H.265. If there is no picture, compare the options for Windows.",
        "video": "The first video track uses a codec other than HEVC. If the picture plays but you hear nothing, check the audio.",
        "container": "The container is recognised, but no video codec was identified. This could be an audio-only file.",
        "unknown": "The headers are inconclusive or the format is not supported. That does not mean the file is damaged.",
        "unreadable": "Make sure the file is available on this device, then select it again.",
        "single": "To compare several files, choose them one at a time."
    },
    "faq": [
        [
            "What does this page read?",
            "It reads up to 8 KiB in small sections, looking for image signatures and format codes. It does not play, change or keep the file."
        ],
        [
            "Why not just look at the extension?",
            "An iPhone photo can become a JPEG during transfer. MP4 and MOV are containers: the video can use HEVC, H.264 or another codec. This check examines the copy your browser receives."
        ],
        [
            "Does this tell me whether the file will open?",
            "No. For video, only the first description of the first video track is checked. The tool does not test audio, installed codecs or file integrity. MKV and WebM are outside its scope."
        ]
    ]
}
