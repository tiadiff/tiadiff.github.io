# tiadiff.github.io

[![Site](https://github.com/tiadiff/tiadiff.github.io/actions/workflows/pages.yml/badge.svg)](https://github.com/tiadiff/tiadiff.github.io/actions/workflows/pages.yml)

The source of **[tiadiff.github.io](https://tiadiff.github.io/)**, the site of my free programs.

| Page | What it is for |
| --- | --- |
| [LibreCodec](https://tiadiff.github.io/librecodec/) | HEVC, HEIC, AV1 and DTS in Windows: download and guides in English, [Italian](https://tiadiff.github.io/librecodec/it/), [German](https://tiadiff.github.io/librecodec/de/), [Spanish](https://tiadiff.github.io/librecodec/es/), [French](https://tiadiff.github.io/librecodec/fr/) and [Portuguese](https://tiadiff.github.io/librecodec/pt/) |
| [Quanto resta a un rider](https://tiadiff.github.io/calcolo-tasse-rider/) | A calculator, in Italian, for food delivery riders: net income, INPS and taxes with a [partita IVA](https://tiadiff.github.io/calcolo-tasse-rider/) or [prestazione occasionale](https://tiadiff.github.io/calcolo-tasse-rider/prestazione-occasionale/) |
| [MacTorrent](https://tiadiff.github.io/mactorrent/) | Apple Silicon or Intel, Transmission requirements and a sample transfer |
| [Framgen](https://tiadiff.github.io/framgen/) | A real-time frame blending overlay for Mac windows |
| [Desktop Streamer](https://tiadiff.github.io/desktop-streamer/) | View a Windows screen with sound on a phone on a trusted local network |
| [CronoPrint](https://tiadiff.github.io/cronoprint/) | Track Creality print costs and try the console without a printer |
| [NeurAmpli](https://tiadiff.github.io/neurampli/) | Connect a guitar and record a take with a Windows amp simulator |
| [VB-GBA](https://tiadiff.github.io/vb-gba/) | Run homebrew and understand the emulator test results |
| [All the programs](https://tiadiff.github.io/) | Search by task or filter by platform. Every project is also linked without JavaScript. |

The pages are plain HTML. They set no cookies, track nobody and load nothing from other sites, except the number of the latest version of LibreCodec, which comes from GitHub.

## Correct a text or a translation

The texts are in [`content`](content), one file for each language. Open the file, click the pencil and send the change: no program is needed.

The German, Spanish, French and Portuguese pages have not been read by a native speaker yet. Corrections are very welcome, also as an [issue](https://github.com/tiadiff/tiadiff.github.io/issues).

## Update a download

The [catalog](content/home.py) links each project to a guide, release or README section. Search runs in the browser and sends no requests. The [setup guides](content/apps.py) list reviewed release tags, filenames and sizes in bytes. Update those together and check the system requirements and screenshots. An older guide always links to the current release as well. LibreCodec is refreshed separately by the daily build.

Run `python build.py` followed by `python check.py --downloads` to compare the links and byte counts with GitHub's public release metadata. This does not request any archive, change the download counters or test the binaries. For an offline check, use `python build.py --offline` and `python check.py`.

## Make the site on your computer

You need Python 3.11 or later, and nothing else.

```sh
python build.py
python check.py
python -m http.server --directory _site
```

Then open <http://localhost:8000>.

| File | What it does |
| --- | --- |
| [`build.py`](build.py) | Makes the pages from the texts, with the sitemap and the data for search engines |
| [`check.py`](check.py) | Looks for broken links, languages that do not point to each other and wrong data |
| [`tests/rider.test.js`](tests/rider.test.js) | Tests the formulas of the calculators: `node --test tests/rider.test.js` |
| [`pictures.py`](pictures.py) | Makes the pictures shown beside a link in chats and social networks |
| [`indexnow.py`](indexnow.py) | Tells Bing and the other engines of IndexNow which pages have changed |

GitHub makes and publishes the site at every change, and once a day to show the latest version of LibreCodec.

## Licence

[MIT](LICENSE)
