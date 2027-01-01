"""Drafts the card and the guide of a project from its README, its topics and its release.

Every sentence comes from the README or from the description on GitHub, or is one of the fixed ones in WORDS.
Nothing is guessed: what a project does not say is left out. The limits are the ones that check.py enforces.
"""

import math
import re
import unicodedata
from collections import Counter
from datetime import date

from content import readme
from content.readme import plain, sentences

TITLE, DESCRIPTION = 65, 158  # Longer ones are cut by search engines

WORDS = {
    "en": {
        "get": "Get {name}", "choose": "Choose your build", "code": "Get the code", "button": "Download the code",
        "download": "Download for {system}", "extension": "Download the extension", "file": "Download",
        "action": "Download & setup", "action_code": "Setup guide", "action_page": "Setup & downloads",
        "one": "Release {tag} of {date}. The file comes straight from the project on GitHub.",
        "many": "Release {tag} of {date}.",
        "arm": "Choose x64 for most PCs, or ARM64 for Windows on Arm. Settings > System > About shows the system type.",
        "silicon": "Choose Apple Silicon for an M-series chip, or Intel for an older Mac. About This Mac shows which one you have.",
        "branch": "There is no packaged release yet. The ZIP holds the code of the {branch} branch, with its instructions.",
        "requires": "Requires {items}.", "and": " and ", "none": "The program is free and its source code is public. Read the notes of the project before you install it.",
        "start": "Download it", "start_text": "Get the file above and keep it in a folder of your own.",
        "read": "Follow the instructions", "read_text": "The README on GitHub explains the setup and the first use.",
        "trouble": "Something not working?", "trouble_text": "Look at the open issues on GitHub first. If yours is new, write which version you use and what you expected.",
        "glance": "At a glance", "version": "Version", "published": "{version}, published on {date}", "runs": "Runs on",
        "size": "Download", "written": "Written in", "licence": "Licence", "notes": "Release notes on GitHub", "source": "Source code on GitHub",
        "more": "Free download, requirements and first steps.", "more_code": "Source code, requirements and first steps.",
        "for": " for {system}", "or": " or ", "later": " or later", "picture": "{name}: {text}", "guide": "Read the whole guide",
        "web": "Web", "add-on": "Browser extension", "printing": "3D printing", "the": "the ", "unsigned": "The download is not digitally signed.",
    },
    "it": {
        "get": "Scarica {name}", "choose": "Scegli la versione", "code": "Scarica il codice", "button": "Scarica il codice",
        "download": "Scarica per {system}", "extension": "Scarica l’estensione", "file": "Scarica",
        "action": "Scarica e installa", "action_code": "Come si usa", "action_page": "Vai alla pagina",
        "one": "Versione {tag} del {date}. Il file arriva direttamente dal progetto su GitHub.",
        "many": "Versione {tag} del {date}.",
        "arm": "Scegli x64 per la maggior parte dei PC, ARM64 per Windows su Arm. Lo trovi in Impostazioni > Sistema > Informazioni.",
        "silicon": "Scegli Apple Silicon per i chip della serie M, Intel per i Mac più vecchi. Lo trovi in Informazioni su questo Mac.",
        "branch": "Non c’è ancora una versione pronta. Lo ZIP contiene il codice del ramo {branch}, con le istruzioni.",
        "requires": "Richiede {items}.", "and": " e ", "none": "Il programma è gratuito e il codice è pubblico. Leggi le note del progetto prima di installarlo.",
        "start": "Scaricalo", "start_text": "Prendi il file qui sopra e tienilo in una cartella tua.",
        "read": "Segui le istruzioni", "read_text": "Il README su GitHub spiega l’installazione e il primo uso.",
        "trouble": "Qualcosa non funziona?", "trouble_text": "Guarda prima i problemi già aperti su GitHub. Se il tuo è nuovo, scrivi che versione usi e che cosa ti aspettavi.",
        "glance": "In breve", "version": "Versione", "published": "{version}, pubblicata il {date}", "runs": "Funziona su",
        "size": "Download", "written": "Scritto in", "licence": "Licenza", "notes": "Note di rilascio su GitHub", "source": "Codice sorgente su GitHub",
        "more": "Download gratuito, requisiti e primi passi.", "more_code": "Codice sorgente, requisiti e primi passi.",
        "for": " per {system}", "or": " o ", "later": " o successivo", "picture": "{name}: {text}", "guide": "Leggi la guida completa",
        "web": "Web", "add-on": "Estensione per browser", "printing": "Stampa 3D", "the": "", "unsigned": "Il file non ha una firma digitale.",
    },
}
MONTHS = {
    "en": "January February March April May June July August September October November December".split(),
    "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split(),
}
COMMON = {
    "en": set("the and of to with for is your you on it from this an are when or not".split()),
    "it": set("il lo la gli le un una di che per con non sono della del è si come nel alla dei delle".split()),
}
SMALL = set("a an and as at by con da del della di e for from i il in into is its la le lo o of on or per su that the to un una using with without while your".split())

HANGING = set("sold made used based called like such including which who where when into than then not no also only it".split())

FEATURES = re.compile(r"^(?:features?|highlights|what .*(?:does|shows|fixes|can do)|why (?!does|do|is|are|can|did|should|was|has|not)|caratteristiche|funzion|cosa fa|che cosa fa)", re.I)
INSTALL = [
    re.compile(r"^(?:install|setup|set up|installazione|come si installa)", re.I),
    re.compile(r"^(?:get(?:ting)? started|quick ?start|first steps|primi passi|per iniziare|try it|run it)", re.I),
    re.compile(r"^(?:how to use|usage|using|use it|come si usa|uso)", re.I),
]
NOTES = re.compile(r"good to know|limit|compatib|requirement|requisiti|before you|privacy|safety|sicurezza|what to expect|da sapere|note", re.I)
SKIP = re.compile(
    r"build|compil|contribut|contribuire|licen|code structure|develop|changelog|what.?s new|novità|more for|related|progetti|credits|"
    r"code signing|acknowledg|command line|tests?\b|roadmap|architecture|com.?è fatto|how it works|come funziona|verify|documentation|repository|table of contents|contents", re.I)
NEEDS = re.compile(r"runtime|webview|python|node\.?js|\bjava\b|homebrew|ffmpeg|equalizer apo|transmission|visual c\+\+|ollama|docker|framework", re.I)
WARNS = re.compile(
    r"\brequires?\b|\bneeds?\b|you need|\bunsigned\b|not (?:digitally )?signed|administrator|unofficial|not affiliated|not encrypted|"
    r"\brichied|\bserve\b|\bservono\b|non (?:è )?firmat|amministratore|non ufficiale", re.I)
# A sentence that starts like this, asks something or introduces a command says little without the one before it.
ALONE = re.compile(
    r"^(?:it|its|this|these|those|they|that|both|then|also|but|so|questo|questa|questi|lo|li|poi|ma|e)\b|\bboth\b|[?:]$|:\s+[A-Z]|"
    r"^(?:open|run|click|press|download|extract|install|start|select|choose|type|apri|avvia|premi|scarica|installa|scegli)\b", re.I)
REQUIRED = re.compile(
    r"\b(?:requires?|needs?|richiede|servono|serve)\s+(?:the |il |lo |la |microsoft )*"
    r"(\.NET(?: Framework| Desktop Runtime)? \d+(?:\.\d+)?(?: Desktop Runtime)?|Python \d+(?:\.\d+)?(?: or later| or newer| o successivo)?|Node\.js(?: \d+)?|Java \d+)", re.I)
# Words that say how something is made, not what somebody looks for.
TOOLS = set("csharp dotnet dotnet-8 dotnet-10 net8 winforms wpf python javascript typescript swift swiftui vbnet visual-basic cpp nodejs node react html css open-source free github powershell batch".split())

GENERIC = set("windows windows-10 windows-11 macos mac linux italian italiano desktop-app utility freeware gratis portable tool productivity".split())

KINDS = [  # Words of a project, icon of its card, category for the search engines
    (r"emulat|games?\b|xbox|retro|gba|nds", "game", "GameApplication"),
    (r"clipboard|appunti", "copy", "UtilitiesApplication"),
    (r"pdf|document|spreadsheet|office", "document", "BusinessApplication"),
    (r"thermal|label|receipt", "printer", "UtilitiesApplication"),
    (r"equali[sz]er|presets?|optimi[sz]er|tweak|settings", "sliders", "UtilitiesApplication"),
    (r"guitar|amplifier|amp-sim|synth|pedal", "amp", "MultimediaApplication"),
    (r"midi|melody|music|piano|buzzer", "note", "MultimediaApplication"),
    (r"speech|voice|tts|read-aloud|audio|sound|microphone", "sound", "MultimediaApplication"),
    (r"subtitle|caption|sottotitoli|transcri|whisper", "caption", "MultimediaApplication"),
    (r"trim|cutter|crop", "cut", "MultimediaApplication"),
    (r"stream|mirror|websocket|relay|server|remote", "stream", "UtilitiesApplication"),
    (r"torrent|downloader|download", "download", "UtilitiesApplication"),
    (r"video|movie|codec|player|hevc|tv-show", "play", "MultimediaApplication"),
    (r"frame|interpolation|fps", "frames", "MultimediaApplication"),
    (r"vision|camera|webcam|privacy|fingerprint|detection", "eye", "UtilitiesApplication"),
    (r"serial|usb|rs232|arduino|esp32|bluetooth", "plug", "DeveloperApplication"),
    (r"calcol|calcul|tax|tasse|invoice", "calculator", "FinanceApplication"),
    (r"plotter|drawing|svg|dxf|paint", "pen", "DesignApplication"),
    (r"cad|stl|3d-model|statistics|print-history|filament", "cube", "UtilitiesApplication"),
    (r"awesome|curated|list", "list", "ReferenceApplication"),
    (r"window|monitor|tray|widget|desktop|taskbar|shortcut", "widget", "UtilitiesApplication"),
]
PROGRAM = re.compile(r"\.(?:zip|exe|msi|msix|msixbundle|appx|7z|rar|dmg|pkg|apk|deb|rpm|appimage|crx|xpi|vsix|jar|cmd|bat|ps1|tar\.gz|tgz|tar\.xz)$", re.I)
NOT_PROGRAM = re.compile(r"symbols?|debug|pdb|source|(?<![a-z])src|sha-?\d+|checksum|sbom", re.I)


# ---------------------------------------------------------------------------------------------------------------------
# Words


def language(text):
    """The language of the README, among those the guides have."""
    words = Counter(re.findall(r"[a-zà-ù]+", text.lower()))
    return max(COMMON, key=lambda code: sum(words[word] for word in COMMON[code]))


def fold(text):
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", fold(text)).strip("-")


def tidy(text):
    """Typographic apostrophes, as in the other guides, and no list of links left at the end."""
    text = re.sub(r"(?<=\w)'(?=\w)", "’", text)
    found = sentences(text)
    while len(found) > 1 and not re.search(r"[.!?:)”\"]$", found[-1]) and len(found[-1].split()) <= 5:
        found.pop()
    return " ".join(found)


def cut_to(text, limit):
    """The text that fits, and how bad the cut is: 0 none, 1 after a sentence, 2 after a comma, 3 before a preposition, 4 anywhere."""
    text = text.strip()
    if len(text) <= limit:
        return text, 0
    whole = ""
    for piece in sentences(text):
        if len(whole) + len(piece) + bool(whole) > limit:
            break
        whole = f"{whole} {piece}".strip()
    if len(whole) >= limit * .45:
        return whole, 1
    small = "|".join(sorted(SMALL - {"a", "an", "the", "i", "il", "la", "le", "lo", "un", "una", "its", "your", "is"}))
    cut, damage = text[:limit], 4
    for harm, pattern in ((2, r"\s[–—]\s|[;:,]\s"), (3, rf"\s(?:{small})\s"), (4, r"\s")):
        places = [match.start() for match in re.finditer(pattern, text[:limit + 12]) if limit * .5 <= match.start() <= limit]
        if places:
            cut, damage = text[:places[-1]], harm
            if harm == 2 and re.match(r",\s[^,.;:]{1,28}(?:,|\s(?:and|or|e|o)\s)", text[places[-1]:]):
                damage = 3  # In the middle of a list: “the start, end and alert sounds”
            break
    words = cut.split()
    while words and (fold(words[-1]).strip(".,;:–—-") in SMALL | HANGING or not re.search(r"\w", words[-1])):
        words.pop()
    cut = " ".join(words)
    if cut.count("(") > cut.count(")"):
        cut = cut[:cut.rindex("(")]
    return cut.rstrip(" ,;:–—-"), damage


def fit(text, limit):
    """As many whole sentences as fit, or else a cut where a clause ends. Never a word broken or left hanging."""
    return cut_to(text, limit)[0]


def full_stop(text):
    return text if re.search(r"[.!?…][\"”’)]?$", text) else text + "."


def coverage(text, topics):
    """How many topics of the project a text names. They are what people type in a search box."""
    words = set(re.findall(r"[a-z0-9]+", fold(text)))
    words |= {word[:-1] for word in words if word.endswith("s")} | ({"windows"} & words)
    score = 0
    for topic in topics:
        if all(part in words or part.rstrip("s") in words for part in topic.split("-")):
            score += .2 if topic in TOOLS else 1
    return score


NUMBERS = {word: str(value) for value, pair in enumerate((
    "zero", "one uno una", "two due", "three tre", "four quattro", "five cinque", "six sei", "seven sette", "eight otto",
    "nine nove", "ten dieci", "eleven undici", "twelve dodici")) for word in pair.split()}


def tokens(text):
    return [NUMBERS.get(word, word) for word in re.findall(r"\d+(?:\.\d+)+|[a-z]+\d\w*|\d+|[a-z]+", fold(text))]


def unconfirmed(text, source):
    """Numbers of a text that the README does not have with the same noun: the 10 presets of an older release, for example."""
    said, known, found = tokens(text), tokens(readme.simplify(source)), []
    places = {}
    for index, word in enumerate(known):
        places.setdefault(word, []).append(index)
    for index, word in enumerate(said):
        if not word.isdigit() or int(word) < 3 or (int(word) >= 100 and word in places):
            continue
        after = {item.rstrip("s") for item in said[index + 1:index + 3] if item not in SMALL}
        before = next((item for item in reversed(said[max(index - 4, 0):index]) if not item.isdigit() and item not in SMALL), "")
        system = before in ("windows", "macos", "mac", "os", "net", "python", "node", "ios", "android", "version", "framework", "usb")
        for place in places.get(word, []):
            if system and before in known[max(place - 4, 0):place]:
                break
            if after & {item.rstrip("s") for item in known[place + 1:place + 5]}:
                break
        else:
            found.append(" ".join(said[index:index + 3]))
    return found


def navigation(raw):
    """A line of links such as Download · Install · FAQ, not a paragraph."""
    rest = plain(readme.LINK.sub("", raw))
    return len(re.findall(r"\w{2,}", rest)) < 4 or len(rest) < len(plain(raw)) * .3


# ---------------------------------------------------------------------------------------------------------------------
# What the README says


class Reading:
    """The parts of a README that a guide needs."""

    def __init__(self, source, description):
        self.source = source
        self.sections = readme.parse(source)
        self.description = tidy(plain(description or ""))
        self.doubts = unconfirmed(self.description, source)  # What to correct in the description on GitHub
        self.language = language(" ".join(plain(b.data) for s in self.sections for b in s.blocks if b.kind == "text") or self.description)
        self.heading = self.sections[0].title
        self.words = "\n".join(
            plain(raw) for s in self.sections for b in s.blocks
            for raw in ([b.data] if isinstance(b.data, str) else [item.raw for item in b.data] if b.kind in ("list", "steps") else []))
        start = self.sections[0]
        # A README can have a picture or a line of links first, and its introduction under the next heading.
        opening = [b.data for b in start.blocks if b.kind == "text" and not navigation(b.data)]
        if not opening and len(self.sections) > 1 and not SKIP.search(self.sections[1].title):
            opening = [b.data for b in self.sections[1].blocks if b.kind == "text" and not navigation(b.data)][:1]
        self.tagline = ""
        if opening:
            lead = re.match(r"\s*\*\*(.+?)\*\*\s*", opening[0], re.S)
            if lead and len(plain(lead.group(1)).split()) >= 4 and re.search(r"[.!]$", plain(lead.group(1))):
                self.tagline = tidy(plain(lead.group(1)))
                opening[0] = opening[0][lead.end():]
        self.opening = [tidy(plain(raw)) for raw in opening if len(plain(raw)) > 30 and not re.fullmatch(r"\s*\*[^*].*\*\s*", raw)]
        self.useful = [s for s in self.sections[1:] if not SKIP.search(s.title)]
        if self.doubts and self.opening:
            self.description = " ".join(self.opening)

    def name(self, repo):
        """What comes before the colon of the heading, or the name of the repository written as words."""
        left = re.split(r"\s*:\s+|\s+[–—|]\s+|\s+-\s+", self.heading)[0].strip()
        if len(left) > 34:
            left = re.split(r",?\s(?:for|per|in|with|con)\s", left)[0]
        if 2 < len(left) <= 42 and not re.search(r"[“”\"?!]", left):
            return left
        words = re.sub(r"(?<=[a-z0-9])(?=[A-Z][a-z])", " ", re.sub(r"[-_]+", " ", repo)).split()
        return " ".join(word if re.search(r"[A-Z0-9]", word) else word.capitalize() for word in words)

    def phrase(self):
        parts = re.split(r"\s*:\s+|\s+[–—|]\s+|\s+-\s+", self.heading, maxsplit=1)
        return parts[1].strip() if len(parts) == 2 else ""

    def find(self, *patterns):
        for pattern in patterns:
            for section in self.useful:
                if pattern.search(section.title):
                    yield section

    def steps(self):
        """Up to five steps, from the numbered lists on installing and then on using the program."""
        found = []
        for section in self.find(*INSTALL):
            for block in section.blocks:
                if block.kind == "steps" and len(found) < 4:
                    found += [step(item) for item in block.data[:5 - len(found)]]
        if len(found) < 2:
            found = []
            for section in self.find(*INSTALL):
                words, typed = [], []
                for block in section.blocks:
                    if block.kind == "text" and not navigation(block.data):
                        words.append(tidy(plain(block.data)))
                    elif block.kind == "list":
                        words += [tidy(plain(item.raw)) for item in block.data[:2]]
                    elif block.kind == "code" and len(block.data[1]) <= 400:
                        typed.append(block.data[1])
                if words and len(found) < 4:
                    found.append((fit(section.title, 60), full_stop(fit(" ".join(map(full_stop, words)), 300)), *typed[:2]))
        return [item for item in found if item[0] and not re.match(r"(?:pro )?tip\b|note\b|nota\b|optional\b|facoltativo\b", item[0], re.I)]

    def features(self):
        """What the program does, as pairs of a title and a text. The title can be empty."""
        for section in self.find(FEATURES):
            for block in section.blocks:
                if block.kind == "list" and len(block.data) > 1:
                    return [pair(item.raw) for item in block.data[:6]]
        return []

    def table(self):
        """The first table that explains something in words, when there is no list of features."""
        for section in self.useful:
            for block in section.blocks:
                if block.kind != "table" or NEEDS.search(section.title):
                    continue
                head, rows = block.data
                longest = max(len(cell) for row in rows for cell in row)
                if len(head) in (2, 3) and len(rows) > 1 and longest > 15 and all(row[0] for row in rows) and (head[-1] or not any(head)):
                    return {"title": section.title, "head": head if any(head) else [], "rows": [
                        [fit(row[0], 110), *(full_stop(fit(cell, 230)) if len(cell) > 60 else cell for cell in row[1:])] for row in rows[:7]]}
        return None

    def questions(self):
        """Headings that ask something, and paragraphs that open with a question in bold."""
        found = []
        for section in self.useful:
            if section.title.endswith("?") and len(section.title.split()) > 2:
                answer = [plain(b.data) for b in section.blocks if b.kind == "text" and not navigation(b.data)]
                answer += [full_stop(plain(item.raw)) for b in section.blocks if b.kind == "list" and len(answer) < 2 for item in b.data[:4]]
                found.append((section.title, " ".join(answer[:3])))
            for block in section.blocks:
                raws = [block.data] if isinstance(block.data, str) else [item.raw for item in block.data] if block.kind in ("list", "steps") else []
                for raw in raws:
                    bold = re.match(r"\s*\*\*([^*]+\?)\*\*\s*(.+)", raw, re.S)
                    if bold and len(bold.group(1).split()) > 2:
                        found.append((plain(bold.group(1)), plain(bold.group(2))))
        unique = {question: tidy(fit(tidy(answer), 420)) for question, answer in reversed(found) if len(answer) > 30 and not answer.endswith(":")}
        return [(question, full_stop(answer)) for question, answer in reversed(unique.items())][:7]

    def warnings(self):
        """What to know before downloading: the notes marked as important come first."""
        loud = [b.data for s in self.sections for b in s.blocks if b.kind in ("IMPORTANT", "WARNING", "CAUTION") and not SKIP.search(s.title)]
        found = [sentence for raw in loud for sentence in sentences(tidy(plain(re.sub(r"^\s*\*\*[^*]+\?\*\*", "", raw))))]
        quiet = []
        for section in [*self.find(NOTES), self.sections[0], *self.find(*INSTALL)]:
            for block in section.blocks:
                raws = [block.data] if block.kind == "text" else [item.raw for item in block.data] if block.kind in ("list", "steps") else []
                quiet += [sentence for raw in raws for sentence in sentences(tidy(plain(raw))) if WARNS.search(sentence) and not ALONE.search(sentence)]
        found = list(dict.fromkeys(found + quiet))
        unsigned = r"(?:is|are|è|sono)\s+(?:still |currently |not |non )*(?:digitally )?(?:unsigned|signed|firmat)"
        if re.search(unsigned, self.words, re.I) and re.search(r"\bunsigned\b|\bnot (?:digitally )?signed\b|non (?:è |sono )?firmat", self.words, re.I):
            if not any(re.search(r"signed|firmat", sentence, re.I) for sentence in found[:3]):
                found.insert(min(len(found), 2), WORDS[self.language]["unsigned"])
        return found

    def needs(self):
        """What has to be installed first, with the address that the README gives for it."""
        found = {}
        for label, address in readme.links(re.split(r"(?mi)^#{1,3}\s+(?:build|compil)", self.source)[0]):
            if NEEDS.search(label) and address.startswith("https://") and "github.com/tiadiff" not in address and len(label) <= 60:
                name = re.sub(r"^(?:the |il |la |microsoft |install(?: the)? )+|\s+(?:for|per) (?:windows|mac).*$", "", label, flags=re.I)
                found.setdefault(name.lower(), (name, address))
        if not found:
            # Written without a link. The parts on building the program or on a demo ask for other things.
            texts = [b.data for s in [self.sections[0], *self.useful] for b in s.blocks if b.kind == "text"]
            texts += [item.raw for s in self.useful for b in s.blocks if b.kind in ("list", "steps") for item in b.data]
            for match in filter(None, (REQUIRED.search(plain(raw)) for raw in texts)):
                found.setdefault(match.group(1).lower(), (match.group(1), ""))
        return list(found.values())[:3]

    def pictures(self):
        return [b.data for s in self.sections for b in s.blocks if b.kind == "picture" and not re.search(r"\.svg(?:\?|$)", b.data[1], re.I)]


def pair(raw):
    """**Title.** text, Title: text or only a text."""
    bold = re.match(r"\s*\*\*(.+?)\*\*\s*[:.–—-]?\s*(.*)", raw, re.S)
    if bold and plain(bold.group(2)) and not plain(bold.group(1)).endswith(","):  # **Eight sizes,** from 8 to 36: one sentence
        return plain(bold.group(1)).rstrip(".:"), full_stop(fit(capital(tidy(plain(bold.group(2)))), 190))
    return "", full_stop(fit(tidy(plain(raw)), 190))


def without_name(text, name):
    return capital(re.sub(rf"^{re.escape(name)}(?:\s*:\s+|\s+(?:is|è)\s+)", "", text))


def capital(text):
    return text[:1].upper() + text[1:]


def step(item):
    """A short title and the text. The first sentence is the title when it is short, otherwise its first clause."""
    bold = re.match(r"\s*\*\*([^*]{4,60}?)[.:]?\*\*[.:]?\s+(?=[A-ZÀ-Ý])(.+)", item.raw, re.S)
    if bold and len(plain(bold.group(1)).split()) > 1:
        return plain(bold.group(1)).rstrip(",;:"), full_stop(fit(tidy(plain(bold.group(2))), 320)), *item.code[:2]
    text = tidy(plain(item.raw))
    first, *others = sentences(text)
    if len(first) <= 52:
        return first.rstrip(".!:"), full_stop(fit(" ".join(others), 320)) if others else "", *item.code[:2]
    title = re.split(r"[,;:]\s|\s\(", first)[0]
    if not 8 <= len(title) <= 52:
        title = re.split(r"\s(?:and|then|to|from|in|if|so|using|e|poi|per|da|se)\s", first)[0]
    if len(title.split()) < 2 or re.match(r"(?:on|in|at|from|if|when|after|before|su|da|se|quando|dopo|prima)\b", title, re.I):
        title = fit(first, 52)
    return fit(title, 52).rstrip(".!:,"), full_stop(fit(text, 320)), *item.code[:2]


# ---------------------------------------------------------------------------------------------------------------------
# What it runs on, and what it looks like


def windows(text):
    """Windows 10 or 11, with what the README says about them."""
    eleven, ten = re.search(r"windows(?:\s|-|%20)*(?:10(?:\s|%20|%7C|and|or|e|o|\||&|/|,)*)?11|10(?:%20|\s)*(?:%7C|\|)(?:%20|\s)*11", text, re.I), re.search(r"windows(?:\s|-|%20)*(?:11(?:\s|%20|%7C|and|or|e|o|\||&|/|,)*)?10", text, re.I)
    return "10 or 11" if eleven and ten else "11" if eleven else "10 or later" if ten else ""


def platform(project, reading, files):
    """What the card says under the icon, and the groups of the catalog it belongs to."""
    topics, words = set(project["topics"]), WORDS[reading.language]
    text = f"{reading.description} {reading.heading} {' '.join(topics)}"
    names = " ".join(name for _, name, _ in files)
    label, groups = [], []
    if any("extension" in topic or "addon" in topic for topic in topics) and re.search(r"browser|chrome|opera|firefox|edge", text, re.I):
        label, groups = [words["add-on"]], ["browser"]
    else:
        if re.search(r"\bwindows\b|\bwin(?:11|10)\b", text, re.I):
            version = windows(reading.source)
            label.append(("Windows " + version.replace(" or later", words["later"]).replace(" or ", words["or"])).strip())
            groups.append("windows")
        if re.search(r"\bmac ?os\b|\bmac\b", text, re.I) and not re.search(r"on a mac\?", text, re.I):
            number = re.search(r"mac ?os\s+(?:[A-Z][a-z]+\s+)?(\d{2})(?:\.\d+)?(?:\s+\w+)?\s*(\+|or later|or newer|o successivo)?", reading.source, re.I)
            label.append("macOS " + number.group(1) + words["later"] if number else "macOS")
            groups.append("mac")
        if re.search(r"\blinux\b|\bubuntu\b", text, re.I):
            label.append("Linux")
        if not label and topics & {"website", "web-app", "webapp", "pwa", "react", "github-pages"}:
            label, groups = [words["web"]], ["browser"]
        if not label:
            runtime = {"JavaScript": "Node.js", "TypeScript": "Node.js"}.get(project["language"], project["language"])
            label = [runtime] if runtime and topics & {"library", "server", "cli", "api", "package", "websocket", "nodejs", "python"} else []
    arm, x64 = re.search(r"arm64", names, re.I), re.search(r"x64|win64|x86_64", names, re.I)
    label = [" & ".join(label)] if label else []
    if "windows" in groups and (arm or x64):
        label.append("x64 & ARM64" if arm and x64 else "ARM64" if arm else "x64")
    if any(re.search(r"3d-print|klipper|moonraker|filament|creality", topic) for topic in topics):
        groups.insert(0, "printing")
        label.append(words["printing"])
    if any(re.search(r"emulator|^games?$|gaming|multiplayer", topic) for topic in topics):
        groups.insert(0, "games")
    return " · ".join(label) or project["language"] or "GitHub", " ".join(dict.fromkeys(groups)) or "windows mac"


def look(project, reading):
    """The icon and the category that most words of the project point to. Topics and heading count more."""
    heading, text = fold(reading.heading), fold(reading.description)
    scores = []
    for order, (pattern, icon, category) in enumerate(KINDS):
        expression = re.compile(pattern)
        score = 2 * bool(expression.search(heading)) + bool(expression.search(text))
        score += sum(1 for topic in project["topics"] if expression.search(topic))
        score *= .6 if icon in ("widget", "play", "download") else 1
        scores.append((score, -order, icon, category))
    best = max(scores)
    return (best[2], best[3]) if best[0] else ("widget", "UtilitiesApplication")


def alike(topics, groups, others):
    """Other projects, from the most similar. others: for each repository its topics and its groups in the catalog."""
    frequency = Counter(topic for known, _ in others.values() for topic in set(known))
    scores = {}
    for repo, (known, where) in others.items():
        common = set(topics) & set(known)
        scores[repo] = sum(math.log((len(others) + 1) / frequency[topic]) * (.25 if topic in TOOLS | GENERIC else 1) for topic in common)
        scores[repo] += .8 * len(set(groups.split()) & set(where.split()) - {"windows"}) + .2 * (groups.split()[-1] in where.split())
    return sorted((repo for repo in scores if scores[repo] > 0), key=lambda repo: (-scores[repo], repo))


# ---------------------------------------------------------------------------------------------------------------------
# Downloads


def system_of(name):
    for system, pattern in (("Mac", r"mac|osx|darwin|apple|\.dmg$|\.pkg$|\.app\.zip$"), ("Linux", r"linux|\.deb$|\.rpm$|\.appimage$"),
                            ("Android", r"\.apk$"), ("Windows", r"win|\.exe$|\.msix?|\.cmd$|\.bat$|\.ps1$")):
        if re.search(pattern, name, re.I):
            return system
    return ""


def files_of(release, groups, code):
    """The programs of a release with a label each: not its checksums, symbols, sources or pictures."""
    words = WORDS[code]
    found = [a for a in release["assets"] if a["state"] == "uploaded" and a["size"] > 0 and re.fullmatch(r"[\w.-]+", a["name"])
             and PROGRAM.search(a["name"]) and not NOT_PROGRAM.search(a["name"])]
    packed = [a for a in found if not re.search(r"\.(?:tar\.\w+|tgz)$", a["name"], re.I)]
    found = packed or found
    default = {"windows": "Windows", "mac": "Mac"}.get(groups.split()[-1] if groups else "", "")
    listed = []
    for asset in found[:4]:
        name = asset["name"]
        system = system_of(name) or default
        if len(found) == 1:
            label = words["extension"] if "browser" in groups.split() else words["download"].format(system=system) if system else words["file"]
        else:
            arch = ("Apple Silicon" if system == "Mac" else "ARM64") if re.search(r"arm64|aarch64|silicon", name, re.I) else \
                "x64" if re.search(r"x64|x86_64|amd64|win64", name, re.I) else "Intel" if system == "Mac" else ""
            kind = "portable" if re.search("portable", name, re.I) else "installer" if re.search(r"setup|install|\.msi", name, re.I) else ""
            label = " · ".join(part for part in (system, arch, kind) if part)
        listed.append([label, name, asset["size"]])
    labels = Counter(label for label, _, _ in listed)
    for item in listed:
        if labels[item[0]] > 1 or not item[0]:
            item[0] = PROGRAM.sub("", item[1])
    return sorted(listed, key=lambda item: ("ARM64" in item[0], "Intel" in item[0]))


def version_of(tag):
    numbers = re.search(r"\d+(?:\.\d+)*", tag or "")
    return tuple(map(int, numbers.group(0).split("."))) if numbers else ()


def same_line(old, new):
    """Whether only the last number has grown, as from 1.1.5 to 1.1.6: the texts still hold."""
    before, after = version_of(old), version_of(new)
    return len(before) == len(after) >= 3 and before[:-1] == after[:-1] and after[-1] > before[-1]


def same_files(known, release, groups, code):
    """The files of a new release that take the place of the reviewed ones, or None if it is not clear which do."""
    def shape(name):
        return re.sub(r"v?\d+(?:\.\d+)+", "#", name.lower())

    available = files_of(release, groups, code)
    chosen = []
    for label, name, _ in known:
        same = [item for item in available if shape(item[1]) == shape(name)]
        if not same and len(known) == len(available) == 1:
            same = available
        if len(same) != 1:
            return None
        chosen.append([label, same[0][1], same[0][2]])
    return chosen


# ---------------------------------------------------------------------------------------------------------------------
# What search engines show


def lower_first(text, source):
    """A lower case letter after the colon, unless the README writes that word with a capital in the middle of a sentence."""
    first = re.match(r"[\w’'-]+", text)
    if not first or first.group(0)[1:].lower() != first.group(0)[1:] or re.search(rf"[a-z,;] {re.escape(first.group(0))}\b", source):
        return text
    return text[:1].lower() + text[1:]


def still_true(text, reading):
    """Whether every word and number of a short text is still in the README."""
    known = set(tokens(reading.words + " " + reading.heading)) | SMALL | {"near", "free", "windows", "mac", "macos"}
    known |= {word.rstrip("s") for word in known}
    return bool(text) and all(word in known or word.rstrip("s") in known for word in tokens(text))


def best_title(name, reading, topics, system):
    """The heading of the README if it fits, or the phrase that says most in a length that is not cut."""
    here = {"Mac": r"\bmac(?:os)?\b", "Windows": r"\bwindows\b"}.get(system)
    suffix = WORDS[reading.language]["for"].format(system=system) if system else ""
    options = [(1, True, reading.phrase())]
    if not reading.phrase() and len(reading.heading) >= 24:
        options.append((1, False, reading.heading))
    if reading.opening:
        is_a = re.match(rf"{re.escape(name)}\s+(?:is|è)\s+(.+)", sentences(reading.opening[0])[0])
        options.append((.5, True, is_a.group(1) if is_a else ""))
    options += [(.3, True, sentences(text)[0]) for text in (reading.tagline, reading.description) if text]
    options.append((-.6, False, capital(reading.phrase())))
    scored = []
    for order, (worth, named, option) in enumerate(options):
        phrase = re.sub(rf"^{re.escape(name)}\s*[:,–—-]?\s*", "", option).rstrip(".!") if named else option.rstrip(".!")
        phrase = re.sub(r"^(?:an?|the|un[ao]?|il|la)\s+(?=\w)", "", phrase, flags=re.I) if named else phrase
        if not phrase:
            continue
        used = len(name) + 2 if named else 0
        short, damage = (phrase, 0) if used + len(phrase) <= TITLE + 3 else cut_to(phrase, TITLE - 3 - used)
        title = f"{name}: {lower_first(short.rstrip('.!'), reading.words)}" if named else short
        if suffix and not re.search(here, title, re.I) and not damage and len(title) + len(suffix) <= TITLE and not re.search(r" (?:for|per) ", title):
            title += suffix
        if not 20 <= len(title) <= 70:
            continue
        words = [word for word in re.findall(r"[a-z0-9]{4,}", fold(title)) if word not in SMALL]
        score = worth + min(coverage(title, topics) * .4, 1.3) + (1 if 40 <= len(title) <= 65 else .6) + .6 * bool(here and re.search(here, title, re.I))
        score -= (0, .4, .5, 1.3, 3)[damage] + .3 * (len(words) - len(set(words))) + order * .01
        scored.append((score, title))
    return max(scored)[1] if scored else fit(f"{name}: {reading.description}", TITLE)


def best_description(name, reading, topics, packaged):
    """Between 120 and 158 characters if possible, with the topics people look for and what they find on the page."""
    more = WORDS[reading.language]["more" if packaged else "more_code"]
    texts = [reading.description, " ".join([full_stop(reading.tagline), *reading.opening[:1]] if reading.tagline else reading.opening[:1])]
    texts.append(f"{full_stop(fit(reading.description, 110))} {' '.join(reading.opening[:1])}")
    scored = []
    for order, text in enumerate(texts):
        if not text.strip():
            continue
        short = full_stop(fit(text, DESCRIPTION - 1))
        for option in (short, f"{short} {more}", f"{full_stop(fit(text, DESCRIPTION - len(more) - 2))} {more}"):
            if 80 <= len(option) <= 160:
                long = re.findall(r"[a-z0-9]{5,}", fold(option))
                score = coverage(option, topics) + (1 if len(option) >= 120 else 0) + .5 * option.endswith(more) + .3 * (name in option)
                score -= order * .2 + .4 * (len(long) - len(set(long)))
                scored.append((score, option))
    if not scored:
        raise ValueError("the description and the introduction of the README are too short")
    return max(scored)[1]


def suggest(project, source, others, limit=15):
    """The topics of a project and, if there are only a few, the ones of the other projects that its README names.

    A single word has to be in the name, in the heading or in the description; more words have to be together.
    """
    own = list(project["topics"])
    if len(own) >= 5:
        return own
    reading = Reading(source, project["description"])
    title = tokens(" ".join([re.sub(r"(?<=[a-z])(?=[A-Z])", " ", project["name"]), reading.heading, reading.tagline, plain(project["description"] or "")]))
    body = [plain(raw) for s in [reading.sections[0], *reading.useful] for b in s.blocks for raw in (
        [b.data] if isinstance(b.data, str) else [item.raw for item in b.data] if b.kind in ("list", "steps") else [])]
    said = " " + " ".join(word.rstrip("s") for word in [*title, *tokens(" ".join(body))]) + " "
    named = {word.rstrip("s") for word in title}
    scores = {}
    for topic in {topic for known, _ in others.values() for topic in known}:
        parts = [part.rstrip("s") for part in tokens(topic.replace("-", " "))]
        together = f" {' '.join(parts)} " in said
        if parts and together and (parts[0] in named if len(parts) == 1 else any(part in named for part in parts)):
            scores[topic] = len(parts) + sum(part in named for part in parts)
    code = {"C#": "csharp", "Visual Basic .NET": "vbnet", "C++": "cpp"}.get(project["language"] or "", (project["language"] or "").lower())
    if re.fullmatch(r"[a-z][a-z0-9-]*", code):
        scores[code] = 9
    found, kept = [*own], {topic.rstrip("s") for topic in own}
    for topic in sorted(scores, key=lambda topic: (-scores[topic], topic)):
        if topic.rstrip("s") not in kept:
            kept.add(topic.rstrip("s"))
            found.append(topic)
    return found[:limit]


# ---------------------------------------------------------------------------------------------------------------------
# The whole entry


def day_of(stamp, code):
    day = date.fromisoformat(stamp[:10])
    return f"{day.day} {MONTHS[code][day.month - 1]} {day.year}"


def size_label(size):
    return f"{size} bytes" if size < 1000 else f"{size / 1000:.0f} kB" if size < 1_000_000 else f"{size / 1_000_000:.1f} MB"


def draft(project, source, release, others, *, base=None, page=""):
    """The card and the guide of a project.

    project: what the API of GitHub says about the repository; others: topics of the projects in the catalog;
    base: the card and the guide written by hand, when a new release has made them old; page: the address of
    the page that the project already has on this domain.
    """
    reading = Reading(source, project["description"])
    code, words = reading.language, WORDS[reading.language]
    if len(source) < 400 or not (reading.opening or reading.description):
        raise ValueError("the README is too short to make a page from it")
    known_tool, known_guide = base or ({}, {})
    name = known_tool.get("name") or reading.name(project["name"])
    groups = platform(project, reading, [])[1]
    files = files_of(release, known_tool.get("filters", groups), code) if release else []
    label, groups = platform(project, reading, files)
    icon, category = look(project, reading)
    topics = project["topics"]

    summaries = []
    for order, text in enumerate(text for text in (reading.tagline, reading.description, *reading.opening[:1]) if text):
        first = without_name(sentences(text)[0], name)
        short, damage = cut_to(first if len(first) <= 135 else re.sub(r"\s*\([^)]*\)", "", first), 135)
        summaries.append((min(coverage(short, topics), 4) * .5 - damage * .4 - (len(short) < 45) - order * .1, full_stop(capital(short))))
    summary = max(summaries)[1]
    said = fold(f"{name} {summary}")
    terms = [topic.replace("-", " ") for topic in topics if fold(topic.replace("-", " ")) not in said]
    tool = {
        "name": name, "repo": project["name"], "platform": label, "filters": groups, "icon": icon, "summary": summary,
        "terms": " ".join([*terms, (project["language"] or "").lower()]).strip(),
        "path": page or f"/{known_guide.get('slug') or slugify(name)}/",
        "action": words["action_page"] if page else words["action"] if files else words["action_code"], "language": code,
    }
    for field in ("icon", "filters", "action"):
        tool[field] = known_tool.get(field) or tool[field]
    if page:
        return {"tool": tool}

    system = "" if "Windows" in label and "macOS" in label else "Windows" if "Windows" in label else "Mac" if "macOS" in label else ""
    needs, warnings = reading.needs(), reading.warnings()
    note = words["requires"].format(items=words["and"].join(
        (words["the"] if re.search(r"(?:runtime|framework)$", item, re.I) else "") + item for item, _ in needs[:2])) if needs else ""
    for sentence in warnings:
        repeated = needs and any(fold(item) in fold(sentence) for item, _ in needs)
        if not repeated and len(note) + len(sentence) < 260:
            note = f"{note} {sentence}".strip()
    questions = reading.questions()
    notes = [full_stop(tidy(plain(item.raw))) for s in reading.find(NOTES) for b in s.blocks if b.kind == "list" for item in b.data]
    notes = [text for text in notes if text not in note]
    if questions:
        tip = questions.pop(0)
    elif notes:
        tip = (next(reading.find(NOTES)).title, fit(" ".join(notes[:3]), 340))
    else:
        tip = (words["trouble"], words["trouble_text"])
    steps = reading.steps()
    if len(steps) < 2:
        steps = [(words["start"], words["start_text"]), *steps, (words["read"], words["read_text"])][:3]
    help_section = next(reading.find(NOTES, FEATURES), None)
    heading = reading.heading if 20 < len(reading.heading) <= 90 and reading.heading != name else ""
    subtitle = fit(without_name(reading.phrase() or heading or reading.tagline or sentences(reading.description)[0], name), 90).rstrip(".")
    opening = " ".join(reading.opening) or reading.description
    if fold(without_name(opening, name)).startswith(fold(subtitle)) and len(sentences(opening)) > 1:
        opening = " ".join(sentences(opening)[1:])

    rows = [[words["runs"], label]]
    if release and files:
        day = day_of(release["published_at"], code)
        rows.insert(0, [words["version"], words["published"].format(version=release["tag_name"].removeprefix("v"), date=day)])
        listed = [(title, f"{file.rsplit('.', 1)[1].upper()}, {size_label(size)}") for title, file, size in files]
        rows.append([words["size"], listed[0][1] if len(listed) == 1 else "; ".join(f"{title}: {text}" for title, text in listed)])
    if project["language"]:
        rows.append([words["written"], project["language"]])
    licence = project.get("license") or {}
    if licence.get("spdx_id") not in (None, "NOASSERTION"):
        rows.append([words["licence"], licence["spdx_id"]])

    guide = {
        "title": known_guide["title"] if still_true(known_guide.get("title"), reading) else best_title(name, reading, topics, system),
        "description": best_description(name, reading, topics, bool(files)),
        "subtitle": subtitle, "intro": full_stop(fit(opening, 360)), "platform": label,
        "category": known_guide.get("category", category), "note": note or words["none"],
        "choice": words["choose"] if len(files) > 1 else words["get"].format(name=name) if files else words["code"],
        "steps": [list(item) for item in steps[:5]], "tip": list(tip), "features": [list(item) for item in reading.features()],
        "table": None, "questions": [list(item) for item in questions[:6]],
        "facts": {"title": words["glance"], "rows": rows, "source": [
            words["notes" if files else "source"], release["html_url"] if files else project["html_url"]]},
        "help": [help_section.title if help_section else words["guide"], readme.anchor(help_section.title) if help_section else "#readme"],
        "related": [repo for repo in known_guide.get("related", []) if isinstance(repo, str)] or [
            repo for repo in alike(topics, groups, others) if repo != project["name"]][:2],
        "requirements": [list(item) for item in needs if item[1]], "slug": tool["path"].strip("/"),
        "keywords": topics[:12], "generated": True,
    }
    if not guide["features"]:
        guide["table"] = reading.table()
    if files:
        day = day_of(release["published_at"], code)
        names = " ".join(name for _, name, _ in files)
        hint = words["one" if len(files) == 1 else "many"].format(tag=release["tag_name"], date=day)
        if len(files) > 1 and re.search("arm64", names, re.I) and "windows" in groups:
            hint += " " + words["arm"]
        elif len(files) > 1 and re.search("silicon|intel", names, re.I):
            hint += " " + words["silicon"]
        guide.update(hint=hint, tag=release["tag_name"], files=files, published=release["published_at"][:10])
    else:
        guide.update(hint=words["branch"].format(branch=project["default_branch"]), branch=project["default_branch"], button=words["button"])
    if licence.get("spdx_id") not in (None, "NOASSERTION"):
        guide["licence"] = licence["spdx_id"]
    pictures = reading.pictures()
    guide["pictures"] = [[alt, address] for alt, address in pictures]
    return {"tool": tool, "guide": {key: value for key, value in guide.items() if value not in (None, [])}, "doubts": reading.doubts}
