"""Reads the README of a project: headings, paragraphs, lists, tables, commands and pictures, without any package.

It covers what READMEs on GitHub really use, HTML included. Whatever it does not understand is left out.
"""

import html
import re
from typing import NamedTuple

BADGE = re.compile(r"shields\.io|/badge|badge\.svg|badgen\.net|awesome\.re|star-history|contrib\.rocks|visitor", re.I)
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D\u20E3]")
LINK = re.compile(r"(?<!!)\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(\s*<?([^()\s>]*(?:\([^()\s]*\)[^()\s>]*)*)>?(?:\s+\"[^\"]*\")?\s*\)")
IMAGE = re.compile(r"!\[([^\]]*)\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
NOT_THE_END = re.compile(r"(?:\b(?:e\.g|i\.e|vs|etc|approx|no|es|ecc|ad es|cfr|incl|max|min)|\b[A-Z])\.$", re.I)


class Block(NamedTuple):
    """kind is text, steps, list, table, code, picture or a note such as IMPORTANT."""
    kind: str
    data: object


class Item(NamedTuple):
    raw: str
    code: tuple = ()


class Section(NamedTuple):
    level: int
    title: str
    blocks: list


def plain(text):
    """Markdown or HTML as words only. Links keep their text, code keeps its letters, pictures and emoji go."""
    text = IMAGE.sub("", text)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    code = []

    def keep(match):
        code.append(match.group(2).strip())
        return f"\x00{len(code) - 1}\x00"

    text = re.sub(r"(`+)(.+?)\1", keep, text, flags=re.S)
    text = re.sub(r"\[\^[^\]]+\]", "", text)
    for _ in range(2):
        text = LINK.sub(lambda match: match.group(1), text)
    text = re.sub(r"\[([^\]]+)\]\[[^\]]*\]", r"\1", text)
    text = re.sub(r"<(?:https?://|mailto:)[^>]+>", "", text)
    text = re.sub(r"<br\s*/?>", " ", text, flags=re.I)
    text = re.sub(r"</?[a-z][^>]*>", "", text, flags=re.I)
    text = re.sub(r"(\*\*|__|~~)(?=\S)(.+?)(?<=\S)\1", r"\2", text, flags=re.S)
    text = re.sub(r"(?<![\w*])\*(?=\S)([^*]+?)(?<=\S)\*(?![\w*])", r"\1", text)
    text = re.sub(r"(?<![\w_])_(?=\S)([^_]+?)(?<=\S)_(?![\w_])", r"\1", text)
    text = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|<>])", r"\1", text)
    text = re.sub(r":[a-z0-9_+-]{3,}:", "", text)
    text = EMOJI.sub("", html.unescape(text))
    text = re.sub(r"\x00(\d+)\x00", lambda match: code[int(match.group(1))], text)
    text = re.sub(r"\s+", " ", text)
    # The space before .NET or .exe belongs there. The one before a full stop does not.
    return re.sub(r"\s+([,;:!?)]|\.(?!\w))", r"\1", text).strip(" \t\u00a0")


def sentences(text):
    """Splits a paragraph after . ! or ? without breaking on .NET, v1.2 or e.g."""
    found, start = [], 0
    for match in re.finditer(r"[.!?][\"”’)]?\s+(?=[\"“‘(]?[A-ZÀ-ÖØ-Þ0-9.])", text):
        piece = text[start:match.end()].strip()
        if NOT_THE_END.search(piece):
            continue
        found.append(piece)
        start = match.end()
    if text[start:].strip():
        found.append(text[start:].strip())
    return found


def anchor(title):
    """The end of the address that GitHub gives to a heading."""
    return "#" + re.sub(r"[^\w\- ]", "", title.lower()).strip().replace(" ", "-")


def simplify(source):
    """Turns the HTML that READMEs use for headings, pictures and centred text into Markdown."""
    source = source.replace("\r\n", "\n").replace("\t", "    ")
    source = re.sub(r"<!--.*?-->", "", source, flags=re.S)

    def picture(match):
        values = dict(re.findall(r'([\w-]+)\s*=\s*"([^"]*)"', match.group(0)))
        alt = html.unescape(values.get("alt", "")).replace("[", "(").replace("]", ")")
        return f"![{alt}]({values['src']})" if values.get("src") else ""

    source = re.sub(r"<img\b[^>]*>", picture, source, flags=re.I)
    source = re.sub(r"<h([1-6])\b[^>]*>(.*?)</h\1>", lambda m: f"\n{'#' * int(m.group(1))} {' '.join(m.group(2).split())}\n",
                    source, flags=re.S | re.I)
    source = re.sub(r'<a\b[^>]*\bhref="([^"]*)"[^>]*>(.*?)</a>', lambda m: f"[{' '.join(m.group(2).split())}]({m.group(1)})",
                    source, flags=re.S | re.I)
    source = re.sub(r"<(strong|b)>(.*?)</\1>", r"**\2**", source, flags=re.S | re.I)
    return re.sub(r"</?(?:p|div|center|picture|source|details|summary|span|sub|sup|table|tbody)\b[^>]*>", "\n", source, flags=re.I)


def cells(line):
    parts = re.split(r"(?<!\\)\|", line.strip().strip("|"))
    return [plain(part.replace("\\|", "|")) for part in parts]


def parse(source):
    """A list of sections. The first has level 1 and the title of the README, also when it is empty."""
    lines = simplify(source).split("\n")
    sections = [Section(1, "", [])]
    number = 0
    titled = False

    def paragraph(rows):
        raw = " ".join(row.strip() for row in rows)
        for alt, address in IMAGE.findall(raw):
            if not BADGE.search(address):
                sections[-1].blocks.append(Block("picture", (plain(alt), address)))
        if plain(raw):
            sections[-1].blocks.append(Block("text", raw))

    while number < len(lines):
        line = lines[number]
        stripped = line.strip()
        fence = re.match(r"(`{3,}|~{3,})\s*(\S*)", stripped)
        heading = re.match(r"(#{1,6})\s+(.+?)(?:\s+#+)?$", stripped)
        if fence:
            number, body = number + 1, []
            while number < len(lines) and not lines[number].strip().startswith(fence.group(1)):
                body.append(lines[number])
                number += 1
            sections[-1].blocks.append(Block("code", (fence.group(2).lower(), "\n".join(body).strip("\n"))))
        elif heading:
            title = plain(heading.group(2)).rstrip(":")
            level = len(heading.group(1))
            if level == 1 and not titled and title:
                sections[0] = Section(1, title, sections[0].blocks)
                titled = True
            elif title:
                sections.append(Section(max(level, 2), title, []))
        elif stripped.startswith(">"):
            rows = []
            while number < len(lines) and lines[number].strip().startswith(">"):
                rows.append(re.sub(r"^\s*>\s?", "", lines[number]))
                number += 1
            kind = re.match(r"\[!(\w+)\]\s*", rows[0])
            rows[0] = rows[0][kind.end():] if kind else rows[0]
            sections[-1].blocks.append(Block(kind.group(1).upper() if kind else "QUOTE", " ".join(rows)))
            continue
        elif "|" in stripped and number + 1 < len(lines) and re.fullmatch(r"\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?", lines[number + 1].strip()):
            head, rows = cells(stripped), []
            number += 2
            while number < len(lines) and "|" in lines[number]:
                rows.append(cells(lines[number]))
                number += 1
            width = len(head)
            if width > 1 and rows:
                sections[-1].blocks.append(Block("table", (head, [(row + [""] * width)[:width] for row in rows])))
            continue
        elif re.match(r"\s*(?:[-*+]|\d+[.)])\s+\S", line) and not re.fullmatch(r"\s*([-*_]\s*){3,}", line):
            number = read_list(lines, number, sections[-1].blocks)
            continue
        elif stripped and not re.fullmatch(r"([-*_=]\s*){3,}", stripped):
            rows = []
            while number < len(lines) and lines[number].strip() and not re.match(r"\s*(#{1,6}\s|>|```|~~~|[-*+]\s+\S|\d+[.)]\s+\S)", lines[number]):
                if rows and "|" in lines[number] and number + 1 < len(lines) and re.search(r"-{3,}", lines[number + 1]):
                    break
                rows.append(lines[number])
                number += 1
            paragraph(rows or [stripped])
            number += not rows
            continue
        number += 1
    return sections


def read_list(lines, number, blocks):
    """One list with its items. Text and commands indented under an item belong to it; nested lists are left out."""
    first = re.match(r"(\s*)([-*+]|\d+[.)])\s+", lines[number])
    margin, ordered = len(first.group(1)), first.group(2)[0].isdigit()
    items = []
    while number < len(lines):
        line = lines[number]
        mark = re.match(r"(\s*)([-*+]|\d+[.)])\s+(.*)", line)
        indent = len(line) - len(line.lstrip())
        if mark and len(mark.group(1)) <= margin + 1:
            if mark.group(2)[0].isdigit() != ordered:
                break
            items.append([[re.sub(r"^\[[ xX]\]\s+", "", mark.group(3))], []])
        elif not line.strip():
            following = next((text for text in lines[number + 1:number + 3] if text.strip()), "")
            again = re.match(r"(\s*)([-*+]|\d+[.)])\s+\S", following)
            same = again and len(again.group(1)) <= margin + 1 and again.group(2)[0].isdigit() == ordered
            if not same and len(following) - len(following.lstrip()) <= margin + 1:
                break
        elif indent <= margin + 1 and (line.lstrip().startswith(("#", ">", "|")) or not items or not lines[number - 1].strip()):
            break
        elif re.match(r"\s*(`{3,}|~{3,})", line):
            fence, body = line.strip()[:3], []
            number += 1
            while number < len(lines) and not lines[number].strip().startswith(fence):
                body.append(lines[number].strip() if len(lines[number]) - len(lines[number].lstrip()) <= indent else lines[number][indent:])
                number += 1
            items[-1][1].append("\n".join(body).strip("\n"))
        elif not mark:
            items[-1][0].append(line.strip())
        number += 1
    found = [Item(" ".join(text), tuple(code)) for text, code in items if plain(" ".join(text))]
    if found:
        blocks.append(Block("steps" if ordered else "list", found))
    return number


def links(source):
    """Every link with its words, in order. Badges are not links."""
    return [(plain(text), address) for text, address in LINK.findall(simplify(source)) if plain(text) and not BADGE.search(text + address)]
