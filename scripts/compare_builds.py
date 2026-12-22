#!/usr/bin/env python3
"""Compare two built site trees file by file (Astro migration acceptance check).

    python3 scripts/compare_builds.py <reference_dir> <new_dir> [--only-html] [--show N]

HTML: token level — start/end tags (self-closing == start+end), attributes (value after
HTML entity decoding; bare attribute == empty value), text (whitespace-normalised, entities
decoded), comments, doctype. JSON: structural equality. Everything else: byte equality.
Files in the reference that are missing from the new tree (and vice versa) count as diffs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SKIP_DIRS = {".git", "build", "reports", "__pycache__", "node_modules", "dist", ".astro", "src", "tmp"}
SKIP_FILES = {"package.json", "package-lock.json", "astro.config.mjs", ".gitignore"}
_ENTITY_RE = re.compile(r"&(#[0-9]+|#[xX][0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);")


def _decode(s: str) -> str:
    import html
    return _ENTITY_RE.sub(lambda m: html.unescape(m.group(0)), s)


class Tok(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.toks: list[tuple] = []
        self._text: list[str] = []

    def _flush(self) -> None:
        if self._text:
            t = re.sub(r"\s+", " ", "".join(self._text)).strip()
            if t:
                self.toks.append(("text", t))
            self._text = []

    def handle_starttag(self, tag, attrs):
        self._flush()
        self.toks.append(("start", tag, tuple((k, _decode(v or "")) for k, v in attrs)))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        self._flush()
        self.toks.append(("end", tag))

    def handle_data(self, data):
        self._text.append(data)

    def handle_entityref(self, name):
        self._text.append(_decode(f"&{name};"))

    def handle_charref(self, name):
        self._text.append(_decode(f"&#{name};"))

    def handle_comment(self, data):
        self._flush()
        self.toks.append(("comment", re.sub(r"\s+", " ", data).strip()))

    def handle_decl(self, decl):
        self._flush()
        self.toks.append(("decl", decl.lower()))


def html_tokens(text: str) -> list[tuple]:
    p = Tok()
    p.feed(text)
    p.close()
    p._flush()
    return p.toks


def files(root: Path) -> set[str]:
    out = set()
    for p in root.rglob("*"):
        rel = p.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts[:-1]) or (p.is_dir()):
            continue
        if rel.parts[0] in SKIP_DIRS or rel.name in SKIP_FILES or rel.parts[0] == "scripts":
            continue
        out.add(rel.as_posix())
    return out


def compare(a: Path, b: Path) -> str | None:
    ba, bb = a.read_bytes(), b.read_bytes()
    if ba == bb:
        return None
    if a.suffix == ".html":
        ta, tb = html_tokens(ba.decode("utf-8")), html_tokens(bb.decode("utf-8"))
        if ta == tb:
            return None
        for i, (x, y) in enumerate(zip(ta, tb)):
            if x != y:
                return f"token {i}: ref={str(x)[:300]} | new={str(y)[:300]}"
        return f"token count {len(ta)} vs {len(tb)}"
    if a.suffix in (".json", ".webmanifest"):
        try:
            if json.loads(ba) == json.loads(bb):
                return None
        except ValueError:
            pass
        return "json differs"
    return f"bytes differ ({hashlib.sha1(ba).hexdigest()[:8]} vs {hashlib.sha1(bb).hexdigest()[:8]})"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ref")
    ap.add_argument("new")
    ap.add_argument("--only-html", action="store_true")
    ap.add_argument("--show", type=int, default=20)
    args = ap.parse_args()
    ra, rb = Path(args.ref), Path(args.new)
    fa, fb = files(ra), files(rb)
    if args.only_html:
        fa = {f for f in fa if f.endswith(".html")}
        fb = {f for f in fb if f.endswith(".html")}
    diffs: list[tuple[str, str]] = []
    for rel in sorted(fa - fb):
        diffs.append((rel, "missing in new"))
    for rel in sorted(fb - fa):
        diffs.append((rel, "extra in new"))
    same_bytes = 0
    for rel in sorted(fa & fb):
        if (ra / rel).read_bytes() == (rb / rel).read_bytes():
            same_bytes += 1
            continue
        why = compare(ra / rel, rb / rel)
        if why:
            diffs.append((rel, why))
    print(f"compared {len(fa | fb)} files · byte-identical {same_bytes} · differing {len(diffs)}")
    for rel, why in diffs[: args.show]:
        print(f"  ✗ {rel}: {why}")
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main())
