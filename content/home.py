"""The first page of the site: what there is, and where to find it."""

TITLE = "tiadiff: free programs for Windows, Mac and 3D printing"
DESCRIPTION = "Free and open source programs by tiadiff: HEVC and HEIC codecs for Windows, a PDF form filler, tools for the Creality SparkX i7, emulators and more."
H1 = "Free, small programs, each for one problem"
LEAD = "Most of them are for Windows. The others are for the Mac, the browser and the Creality SparkX i7 3D printer. The source code of all of them is on GitHub."

GITHUB = "https://github.com/tiadiff/"

# Those with pages of their own come first
FEATURED = [
    ("LibreCodec", "/librecodec/", "HEVC, HEIC, AV1, DTS and hundreds of other formats in the Windows apps you already use.", "Windows"),
    ("Dread Light", "/dread-light/", "A retro first-person shooter and its engine in C#, with level editors.", "Windows"),
    ("Quanto resta a un rider", "/calcolo-tasse-rider/", "Calcolatore in italiano: netto, INPS e tasse per rider con partita IVA o prestazione occasionale.", "Web"),
]

GROUPS = [
    ("Windows", [
        ("FreePDF", "FreePDF", "Fill in forms and write on any PDF"),
        ("A10a Print Studio", "A10aPrintStudio", "Print with A10a and PeriPage A4 thermal printers, without their driver"),
        ("Desktop Streamer", "DesktopStreamer", "Watch the screen of the PC on an iPhone, an iPad or any browser"),
        ("NeurAmpli", "Guitar-NeurAmpli", "Guitar amp simulator with pedals, tuner and looper"),
        ("Fast System Equalizer", "Fast-SystemEqualizer", "A simple window for Equalizer APO"),
        ("Easy Video Trimmer", "Easy-VideoTrimmer", "Cut MP4 videos"),
        ("Crono-Copy for Windows", "Crono-Copy-Windows", "Clipboard history in the system tray"),
        ("LiveSub Ultra", "livesub-ultra", "Live Italian subtitles for any sound of the PC"),
    ]),
    ("Creality SparkX i7", [
        ("CronoPrint", "Creality-SparkX-CronoPrint", "Print history, costs, filament spools and statistics"),
        ("Vision AI", "Creality-Print-VisionAI", "Spaghetti detection and a sharper camera inside Creality Print"),
        ("Melody Studio", "Creality-PrintMelody", "Your own start and end sounds"),
        ("Pen Plotter Studio", "Creality-SparkX-PenPlotter", "Drawings on paper, with a pen"),
        ("Tray widget", "creality-sparkx-widgety", "The state of the print next to the Windows clock"),
        ("Creality Print optimizer", "Creality-SparkX-Optimizer", "Fixes for slow startup, freezes and crashes"),
        ("CAD and STL models", "SPARKX-i7-CFS-Nano-CAD-Files", "The printer, for FreeCAD and Blender"),
        ("Awesome SparkX i7", "awesome-sparkx-i7", "Tools, guides and models by everyone"),
    ]),
    ("Mac", [
        ("MacTorrent", "MacTorrent", "A native BitTorrent client in SwiftUI"),
        ("Crono-Copy", "Crono-Copy", "Clipboard history in the menu bar"),
        ("Framgen", "FrameInterpolation-macOS", "Frame interpolation overlay for games and videos"),
        ("PL2303Term", "Prolific-PL2303-USB-to-RS232-serial-adapters", "Use a PL2303 serial adapter without a driver"),
    ]),
    ("Browser", [
        ("Scene Explainer", "Ai-SceneExplainer", "Understand any movie or TV scene, with Google Gemini"),
        ("VoxFlow", "Text-To-Speech-Opera-GX-Extension", "Reads the selected text aloud"),
        ("YouTube MP3 and MP4 downloader", "YouTube-mp3-4-Downloader", "Two download buttons on YouTube"),
        ("PrivacyPrint Inspector", "UserFingerPrint", "See how a site recognizes you without cookies"),
    ]),
    ("Emulators", [
        ("VB-GBA", "GBA-Emulator-HelpWanted", "Game Boy Advance emulator in VB.NET, looking for contributors"),
        ("DSZ", "Nintendo-DS-Emulator", "Nintendo DS emulator with the melonDS core"),
        ("GBZ", "GameBoy-Emulator", "Game Boy emulator"),
    ]),
]
