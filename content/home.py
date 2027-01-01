"""Public catalog. Each item has one clear path to a download, a guide or a web tool.

A blank destination means the release notes and files on GitHub. Use a README
anchor for source-only projects; use local routes for the full product pages.
"""
from typing import NamedTuple

from content import auto


TITLE = "Free apps for Windows, Mac and 3D printing | tiadiff"
DESCRIPTION = "Browse free tools by tiadiff for Windows, macOS and Creality 3D printers. Find the right build, installation steps and source code for each project."
H1 = "Free tools for everyday tasks"
GITHUB = "https://github.com/tiadiff/"
# The same catalog in Italian, on another site. It reads catalog.json and links back here with hreflang.
ITALIAN = "https://tiadiff.ct.ws/app.php"
# It has its own words for the notes of these projects. The others go there without a note, rather than with an English one.
ITALIAN_NOTES = {
    "MacTorrent", "FrameInterpolation-macOS", "Creality-SparkX-CronoPrint", "DesktopStreamer", "GBA-Emulator-HelpWanted",
    "Guitar-NeurAmpli", "Easy-VideoTrimmer", "GameBoy-Emulator", "Fast-SystemEqualizer",
}
# Single-page projects hosted by their own repositories on this domain.
# Use their exact GitHub Pages paths.
STANDALONE_PAGES = {
    "WindowSFix": "/WindowSFix/",
    "remove-shortcut-suffix": "/remove-shortcut-suffix/",
}
FILTERS = [
    ("all", "All"), ("windows", "Windows"), ("mac", "Mac"),
    ("browser", "Web & browser"), ("printing", "3D printing"), ("games", "Games"),
]


class Tool(NamedTuple):
    name: str
    repo: str
    platform: str
    filters: str
    icon: str
    summary: str
    terms: str
    path: str = ""
    action: str = "Release & files"
    language: str = "en"


TOOLS = [
    Tool("LibreCodec", "librecodecs-HEVC_HEIC_AV1_MPEG2_DTS", "Windows 10 (1809+) & 11 · 64-bit", "windows", "play",
         "Open HEVC videos, HEIC photos and AV1 files in the Windows apps you already use.",
         "h265 h.265 codec pack avif dts dolby digital plus ac3 ac-3 eac3 e-ac-3 mkv webm jpeg xl jxl prores audio video media player photos explorer check file format mov mp4 jpg h.264 photo identify",
         "/librecodec/", "Installation & guides"),
    Tool("MacTorrent", "MacTorrent", "macOS 15+", "mac", "download",
         "Manage BitTorrent downloads in a small SwiftUI window powered by Transmission.",
         "torrent client apple silicon intel homebrew", "/mactorrent/", "Choose your Mac"),
    Tool("Desktop Streamer", "DesktopStreamer", "Windows to browser", "windows browser", "stream",
         "Watch your PC screen and hear its audio on an iPhone or iPad over trusted home Wi-Fi.",
         "screen mirror stream tablet sound ipad local network", "/desktop-streamer/", "Download & setup"),
    Tool("CronoPrint", "Creality-SparkX-CronoPrint", "Windows · 3D printing", "printing windows", "cube",
         "Track print history, filament costs and waste on the Creality SparkX i7, K1 and K1 Max.",
         "moonraker klipper spool statistics camera", "/cronoprint/", "Download & demo"),
    Tool("NeurAmpli", "Guitar-NeurAmpli", "Windows · Audio", "windows", "amp",
         "Play guitar through a virtual amp, reorder effects and record a take without a DAW.",
         "cabinet tuner pedalboard metronome looper guitar amplifier", "/neurampli/", "Download & setup"),
    Tool("Framgen", "FrameInterpolation-macOS", "macOS 15+", "mac games", "frames",
         "Smooth motion in a game or video window with a real-time frame blending overlay.",
         "frame interpolation metal swift fps lossless scaling", "/framgen/", "Download & setup"),
    Tool("FreePDF", "FreePDF", "Windows", "windows", "document",
         "Fill in PDF forms and add text to scans offline, even without editable fields.",
         "documents offline editor form filler", "/freepdf/", "Download & setup"),
    Tool("WindowSFix", "WindowSFix", "Windows · x64 & ARM64", "windows", "widget",
         "Keep new windows on one monitor when two displays use different DPI scaling.",
         "dual monitor multi-monitor mixed dpi screen portable system tray window placement",
         STANDALONE_PAGES["WindowSFix"], "Setup & downloads"),
    Tool("Remove Shortcut Suffix", "remove-shortcut-suffix", "Windows", "windows", "cut",
         "Keep “- Shortcut” out of the names of new Windows shortcuts. Numbers like (2) stay.",
         "shortcut name extension text rename label desktop icon lnk registry tweak file explorer batch script collegamento",
         STANDALONE_PAGES["remove-shortcut-suffix"], "Setup & download"),
    Tool("VB-GBA", "GBA-Emulator-HelpWanted", "Windows · Games", "games windows", "game",
         "Run Game Boy Advance homebrew and step through the CPU in a Visual Basic .NET debugger.",
         "gb gba emulator vb.net development test suite", "/vb-gba/", "Download & tests"),
    Tool("A10a Print Studio", "A10aPrintStudio", "Windows · Thermal printing", "windows", "printer",
         "Print PDFs and pictures on A10a and PeriPage A4 thermal printers over USB.",
         "driver printer temu peripage", "/a10a-print-studio/", "Check your printer"),
    Tool("Fast System Equalizer", "Fast-SystemEqualizer", "Windows · Audio", "windows", "sliders",
         "Control ten bands and ten presets from the system tray. Requires Equalizer APO.",
         "eq equalizer apo gui sound bass boost presets", "/fast-system-equalizer/", "Compare presets"),
    Tool("Easy Video Trimmer", "Easy-VideoTrimmer", "Windows", "windows", "cut",
         "Preview a video, set the start and end, then save a separate MP4 clip with FFmpeg.",
         "cut video cutter winforms libvlc italiano clip duration", "/easy-video-trimmer/", "Plan a clip & download"),
    Tool("Quanto resta a un rider", "IT_Deliveroo-Rider-P.IVA", "Web · Windows", "browser windows", "calculator",
         "Calcola il netto delle consegne, con partita IVA o prestazione occasionale, dopo spese e tasse.",
         "deliveroo glovo calcolatore guadagni tasse rider forfettario inps ritenuta",
         "/calcolo-tasse-rider/", "Partita IVA", "it"),
    Tool("Crono-Copy for Windows", "Crono-Copy-Windows", "Windows", "windows", "copy",
         "Get the last 15 texts you copied back from the system tray. History stays in memory.",
         "clipboard manager history copy paste", "/crono-copy-windows/", "Download & setup"),
    Tool("Crono-Copy for Mac", "Crono-Copy", "Mac", "mac", "copy",
         "Keep the last 20 copied texts in your menu bar, even after a restart.",
         "clipboard manager history macos menu bar paste swift", "/crono-copy-mac/", "Download & setup"),
    Tool("LiveSub Ultra", "livesub-ultra", "Windows · Audio", "windows", "caption",
         "Genera sottotitoli in italiano in tempo reale dall’audio del PC, con Whisper in locale.",
         "italian audio subtitles speech to text live captions", "/livesub-ultra/", "Come installarlo", "it"),
    Tool("Pen Plotter Studio", "Creality-SparkX-PenPlotter", "Windows · 3D printing", "printing windows", "pen",
         "Draw SVG and DXF files on paper using a pen holder on a Creality SparkX i7.",
         "3d printer drawing klipper", "/sparkx-i7-pen-plotter/", "Download & safety"),
    Tool("Vision AI", "Creality-Print-VisionAI", "Windows · 3D printing", "printing windows", "eye",
         "Watch for spaghetti and stringing in Creality Print and pause a failed print.",
         "camera ai detection creality sparkx i7 k1", "/creality-print-vision-ai/", "Requirements & setup"),
    Tool("Melody Studio", "Creality-PrintMelody", "Windows · 3D printing", "printing windows", "note",
         "Change the start and end sounds of your Creality SparkX i7 using a piano roll.",
         "3d printer midi klipper buzzer beep music", "/sparkx-i7-melody-studio/", "Download & setup"),
    Tool("Printer tray widget", "creality-sparkx-widgety", "Windows · 3D printing", "printing windows", "widget",
         "Check temperatures, progress and remaining time near the Windows clock.",
         "3d printer creality sparkx i7 klipper moonraker status", "/sparkx-i7-tray-widget/", "Download & setup"),
    Tool("Creality Print Optimizer", "Creality-SparkX-Optimizer", "Windows · 3D printing", "printing windows", "sliders",
         "Troubleshoot slow startup and slicing freezes in Creality Print 7.3.",
         "3d printer fix sparkx i7 crash", "/creality-print-optimizer/", "See what it fixes"),
    Tool("SparkX i7 CAD models", "SPARKX-i7-CFS-Nano-CAD-Files", "3D printing", "printing", "cube",
         "Compare unofficial CAD and STL reference models with and without CFS Nano.",
         "3d printer creality freecad blender fusion", "/sparkx-i7-cad/", "Compare models"),
    Tool("Awesome SparkX i7", "awesome-sparkx-i7", "3D printing", "printing", "list",
         "Find community tools, guides, profiles and fixes for Creality’s SparkX i7 printer.",
         "3d printer slicer cfs lite mods klipper", "/sparkx-i7/", "Tools, ports & list"),
    Tool("PL2303Term", "Prolific-PL2303-USB-to-RS232-serial-adapters", "Mac · Serial", "mac", "plug",
         "Talk to a Prolific PL2303 USB-to-serial adapter from a Mac terminal app without a kernel driver.",
         "macos 15 rs232 sequoia prolific", "/pl2303term/", "Do you need it?"),
    Tool("Scene Explainer", "Ai-SceneExplainer", "Browser extension", "browser", "play",
         "Ask Google Gemini about the scene you are watching, with context up to that moment.",
         "movie tv series chrome opera gx edge youtube spoilers", "/scene-explainer/", "Installation guide"),
    Tool("VoxFlow", "Text-To-Speech-Opera-GX-Extension", "Browser extension", "browser", "sound",
         "Read selected text aloud using the voices already installed on your device.",
         "text to speech tts chrome opera gx edge", "/voxflow/", "Installation guide"),
    Tool("YouTube MP3 and MP4 downloader", "YouTube-mp3-4-Downloader", "Browser extension", "browser", "download",
         "Add download buttons to YouTube for videos you own or have permission to save.",
         "music video chrome opera gx edge", "/youtube-mp3-mp4-downloader/", "Installation guide"),
    Tool("PrivacyPrint Inspector", "UserFingerPrint", "Browser demo", "browser", "eye",
         "See how a site can recognize your device without cookies. The demo runs locally.",
         "privacy fingerprint browser react", "/browser-fingerprint/", "Try the test"),
    Tool("DSZ", "Nintendo-DS-Emulator", "Windows · Games", "games windows", "game",
         "Run Nintendo DS software with the melonDS core and use your mouse on the touch screen.",
         "nds emulator winforms", "/dsz/", "Controls & download"),
    Tool("GBZ", "GameBoy-Emulator", "Windows · Games", "games windows", "game",
         "Open Game Boy files in a handheld-style window with an Xbox-compatible controller.",
         "gameboy emulator gbc xinput gamepad", "/gbz/", "Controls & download"),
    Tool("Two-player relay", "3dengine-server", "Node.js · Games", "games", "stream",
         "Connect two players in a private room using a Node.js WebSocket relay.",
         "multiplayer game server development", "/websocket-relay/", "Protocol & setup"),
]
# Without a card of their own: the profile, this site, and a project offered inside the card of another one.
NO_CARD = {"tiadiff", "tiadiff.github.io", "IT_Deliveroo-Rider-PrestazioneOccasionale"}

# New projects and releases found on GitHub by sync.py. See content/auto.py.
BY_HAND = {tool.repo: tool for tool in TOOLS}
AUTO = auto.read(BY_HAND)
TOOLS = auto.cards(TOOLS, AUTO)
STANDALONE_PAGES |= {repo: entry["tool"]["path"] for repo, entry in auto.new_projects(AUTO).items() if "guide" not in entry}


# A voluntary bookmark link on the landing pages, never a step to download.
BOOKMARK = {
    "en": "To find LibreCodec again, give it a star on GitHub.",
    "it": "Per ritrovare LibreCodec, aggiungilo ai preferiti con una stella su GitHub.",
    "de": "Mit einem Stern auf GitHub findest du LibreCodec leichter wieder.",
    "es": "Para volver a encontrar LibreCodec, dale una estrella en GitHub.",
    "fr": "Pour retrouver LibreCodec, ajoutez-le à vos favoris avec une étoile sur GitHub.",
    "pt": "Para encontrar o LibreCodec de novo, dê uma estrela ao projeto no GitHub.",
    "ja": "後で見つけやすいように、GitHub で LibreCodec にスターを付けられます。",
    "pl": "Aby łatwo wrócić do LibreCodec, dodaj gwiazdkę na GitHubie.",
    "ko": "나중에 쉽게 찾을 수 있도록 GitHub에서 LibreCodec에 별표를 표시해 두세요.",
    "nl": "Geef LibreCodec een ster op GitHub om het later terug te vinden.",
}
