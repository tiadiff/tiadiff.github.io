"""All the setup guides, from the files that hold their texts, and the words around them in each language.

Fields of a guide:
  title, description       what search engines show
  subtitle, intro, platform, category, note, choice, hint
  steps                    title, text and, when there is something to type, the commands
  tip                      a question and its answer
  alt, caption, dimensions of the picture assets/apps/<slug>.webp
  help                     a label and the end of an address in the repository
  related                  repositories of other projects, or (name, address, text)
  slug                     folder of the page; the picture for links is assets/og/<slug>.png

What to download, in one of these ways:
  tag, files               a reviewed release: label, file name and size in bytes
  branch, button           no release to offer: the code of this branch

Only when they are needed:
  requirements             links to what has to be installed first
  facts                    a table: title, rows and, if useful, lead, head, text and source
  availability, before, kind   other words for the price and the note, another schema.org type

Only in the guides that sync.py drafts from a README (generated):
  features, questions      pairs of a title and a text
  table                    the same fields as facts
  image, cover             files in assets; published, licence, keywords are for the search engines
"""

from content.auto import FILES
from content.home import AUTO

# Each page has the date of the file with its texts.
SOURCES = {repo: [path] for path, group in FILES.items() for repo in group}
APPS = {repo: app for group in FILES.values() for repo, app in group.items()}
if len(APPS) != sum(map(len, FILES.values())):
    raise ValueError("a project has more than one setup guide")
for repo, entry in AUTO.items():
    record = f"content/auto/{repo}.json"
    if "guide" in entry:
        APPS[repo], SOURCES[repo] = entry["guide"], [record]
    elif "release" in entry:
        APPS[repo], SOURCES[repo] = {**APPS[repo], **entry["release"]}, [*SOURCES[repo], record]

WORDS = {
    "en": {
        "locale": "en_US", "skip": "Skip to content", "menu": "Main", "all": "All projects", "site": "Site source",
        "free": "Free", "before": "Before you download:", "steps": "First steps", "others": "Other projects",
        "release": "Release", "latest": "Check latest release", "code": "Read the code on GitHub",
        "project": "Project", "star": "Star {name} on GitHub", "source": "Source code", "issue": "Report an issue",
        "from": "Source:", "features": "What it does", "questions": "Questions and answers",
    },
    "it": {
        "locale": "it_IT", "skip": "Vai al contenuto", "menu": "Principale", "all": "Tutti i progetti", "site": "Codice del sito",
        "free": "Gratis", "before": "Prima di scaricare:", "steps": "Primi passi", "others": "Altri progetti",
        "release": "Versione", "latest": "Controlla l’ultima versione", "code": "Leggi il codice su GitHub",
        "project": "Progetto", "star": "Aggiungi una stella a {name} su GitHub", "source": "Codice sorgente", "issue": "Segnala un problema",
        "from": "Fonte:", "features": "Che cosa fa", "questions": "Domande e risposte",
    },
}
