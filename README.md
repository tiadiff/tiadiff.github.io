# tiadiff.github.io

[![Site](https://github.com/tiadiff/tiadiff.github.io/actions/workflows/pages.yml/badge.svg)](https://github.com/tiadiff/tiadiff.github.io/actions/workflows/pages.yml)

The source of **[tiadiff.github.io](https://tiadiff.github.io/)**, the site of my free programs.

| Page | What it is for |
| --- | --- |
| [LibreCodec](https://tiadiff.github.io/librecodec/) | HEVC, HEIC, AV1 and DTS in Windows: download and guides in English, [Italian](https://tiadiff.github.io/librecodec/it/), [German](https://tiadiff.github.io/librecodec/de/), [Spanish](https://tiadiff.github.io/librecodec/es/), [French](https://tiadiff.github.io/librecodec/fr/) and [Portuguese](https://tiadiff.github.io/librecodec/pt/) |
| [Quanto resta a un rider](https://tiadiff.github.io/calcolo-tasse-rider/) | A calculator, in Italian, for food delivery riders: net income, INPS and taxes with a [partita IVA](https://tiadiff.github.io/calcolo-tasse-rider/) or [prestazione occasionale](https://tiadiff.github.io/calcolo-tasse-rider/prestazione-occasionale/) |
| [All the programs](https://tiadiff.github.io/) | The list, with links to their repositories |

The pages are plain HTML. They set no cookies, track nobody and load nothing from other sites, except the number of the latest version of LibreCodec, which comes from GitHub.

## Correct a text or a translation

The texts are in [`content`](content), one file for each language. Open the file, click the pencil and send the change: no program is needed.

The German, Spanish, French and Portuguese pages have not been read by a native speaker yet. Corrections are very welcome, also as an [issue](https://github.com/tiadiff/tiadiff.github.io/issues).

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
