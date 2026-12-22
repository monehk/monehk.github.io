"""View-model nodes for the Astro templates (2026-12-23 Astro migration, full port).

Python no longer writes markup. Every piece of HTML the site shows lives in an Astro component
under src/components/ (one file per fragment, src/components/parts/*.astro) or a page template
(src/templates/). The Python build computes *what* goes into them:

    H("Card", title=..., badges=...)   → a reference to component Card with these props
    R(text)                            → a verbatim string emitted byte-for-byte (inline <script>
                                         blocks, ad / consent code, author-written guide HTML)

Both return a short placeholder string, so the build logic that joins, concatenates and
compares fragments (``"".join(cards)``, ``a + b``, ``if html:``) keeps working unchanged. When a
page is emitted, export() turns the placeholders back into a plain JSON tree:

    node  → {"$": "Card", "title": "...", "badges": [...]}
    raw   → {"$r": "<script>…</script>"}
    mixed → ["text", node, "text", ...]

src/components/H.astro renders that tree. Each prop is coerced exactly like the old f-string
interpolation it replaced (src/components/parts/_meta.json records the kind of every prop):

    text   {e(x)}            → str(x) ("" for None), escaped by Astro
    html   {x}               → str(x) as a sub-tree (placeholders → nodes, the rest verbatim)
    attr   name="{x}"        → attribute value; raw parts entity-decoded like a browser would
    spread <a {attrs}>       → {name: value} parsed from the attribute string
    raw    <script>…</script> → verbatim
"""
from __future__ import annotations

import html as _html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META_PATH = ROOT / "src" / "components" / "parts" / "_meta.json"

_OPEN, _CLOSE = "\ue000", "\ue001"
_MARK_RE = re.compile(_OPEN + r"(\d+)" + _CLOSE)
_ENTITY_RE = re.compile(r"&(#[0-9]+|#[xX][0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);")
_ATTR_RE = re.compile(r"""([^\s=/>"']+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'))?""")

_NODES: list[tuple[str, dict]] = []
_META: dict | None = None


def H(comp: str, **props) -> str:
    """A component reference (placeholder string; see module docstring)."""
    _NODES.append((comp, props))
    return f"{_OPEN}{len(_NODES) - 1}{_CLOSE}"


def R(text: str) -> str:
    """Verbatim text (scripts, ad / consent code, author HTML). Empty stays empty."""
    if not text:
        return text
    if _MARK_RE.search(text):
        raise ValueError("R(): verbatim text must not contain component placeholders")
    _NODES.append(("$r", {"v": text}))
    return f"{_OPEN}{len(_NODES) - 1}{_CLOSE}"


def is_node(value: object) -> bool:
    return isinstance(value, str) and bool(_MARK_RE.search(value))


def node_of(value: str) -> tuple[str, dict] | None:
    """(component, props) when `value` is exactly one placeholder, else None."""
    m = _MARK_RE.fullmatch(value or "")
    return _NODES[int(m.group(1))] if m else None


def meta() -> dict:
    global _META
    if _META is None:
        _META = json.loads(META_PATH.read_text(encoding="utf-8")) if META_PATH.exists() else {}
    return _META


def decode(s: str) -> str:
    return _ENTITY_RE.sub(lambda m: _html.unescape(m.group(0)), s)


def parse_attrs(raw: str) -> dict:
    """Attribute string → ordered {name: value}; a bare attribute (` open`) → True so Astro keeps it."""
    out: dict = {}
    for m in _ATTR_RE.finditer(raw):
        if m.group(2) is None and m.group(3) is None:
            out[m.group(1)] = True
        else:
            out[m.group(1)] = decode(m.group(2) if m.group(2) is not None else m.group(3))
    return out


class ExportError(ValueError):
    pass


def _no_marks(s: str, where: str) -> str:
    if _MARK_RE.search(s):
        raise ExportError(f"{where}: component placeholder in a text/attribute position")
    return s


def _text(v, where: str) -> str:
    return "" if v is None else _no_marks(str(v), where)


def _attr_raw(v, where: str) -> str:
    return decode(_no_marks(str(v), where))


AUDIT: list[str] = []          # html-position strings that still contain markup (should stay empty)


def tree(value, where: str = "?"):
    """HTML-position value → JSON tree."""
    if isinstance(value, (list, tuple)):
        return [tree(v, where) for v in value]
    s = str(value)
    parts = _MARK_RE.split(s)
    if len(parts) == 1:
        if "<" in s:
            AUDIT.append(f"{where}: {s[:120]!r}")
        return s
    out: list = []
    for i, part in enumerate(parts):
        if i % 2:
            out.append(_node(int(part)))
        elif part:
            if "<" in part:
                AUDIT.append(f"{where}: {part[:120]!r}")
            out.append(part)
    return out[0] if len(out) == 1 and isinstance(out[0], dict) else out


def _node(idx: int) -> dict:
    comp, props = _NODES[idx]
    if comp == "$r":
        return {"$r": props["v"]}
    spec = meta().get(comp)
    if spec is None:
        raise ExportError(f"unknown component {comp}")
    kinds = spec["props"]
    out: dict = {"$": comp}
    for k, kind in kinds.items():
        if k not in props:
            raise ExportError(f"{comp}: missing prop {k}")
        v = props[k]
        where = f"{comp}.{k}"
        if kind == "text":
            out[k] = _text(v, where)
        elif kind == "html":
            out[k] = tree(v, where)
        elif kind == "attr_e":
            out[k] = _text(v, where)
        elif kind == "attr_raw":
            out[k] = _attr_raw(v, where)
        elif kind == "spread":
            out[k] = dict(v) if isinstance(v, dict) else parse_attrs(_no_marks(str(v), where))
        elif kind == "raw":
            s = str(v)
            if _MARK_RE.search(s):
                raise ExportError(f"{where}: placeholder inside verbatim text")
            out[k] = {"$r": s} if s else ""
        elif kind == "data":
            out[k] = v
        else:
            raise ExportError(f"{where}: unknown prop kind {kind}")
    extra = set(props) - set(kinds)
    if extra:
        raise ExportError(f"{comp}: unexpected props {sorted(extra)}")
    return out


def walk(t, fn) -> None:
    """Visit every dict node of an exported tree in document order (props in template order)."""
    if isinstance(t, list):
        for x in t:
            walk(x, fn)
    elif isinstance(t, dict):
        if "$" in t or "$r" in t:
            fn(t)
        for k, v in t.items():
            if k not in ("$", "$r"):
                walk(v, fn)
