#!/usr/bin/env python3
"""Collect the built site into dist/ for GitHub Pages (actions/upload-pages-artifact).

Run after scripts/build_site.py (which renders every page with Astro and writes it, and every
other output, in place). Until 2026-12-23 GitHub Pages served the repository root of `main`
as-is; dist/ reproduces that tree — every file that used to be published keeps its URL —
minus local-only / build-tooling paths that were never part of the published repo.

    python3 scripts/assemble_site.py [--out dist]
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Never published: VCS, local caches / reports (all gitignored), and the Astro tooling added in
# the migration (src/, package*.json, astro.config.mjs, node_modules/) plus the guide baseline.
EXCLUDE_TOP = {
    ".git", "node_modules", "build", "dist", "reports", "tmp", "measure", ".notes", "_fetch",
    ".astro", "src", "package.json", "package-lock.json", "astro.config.mjs",
}
EXCLUDE_REL = {"data/sources.json", "data/guides-published.json"}
EXCLUDE_NAMES = {"__pycache__", ".DS_Store"}
EXCLUDE_SUFFIX = {".pyc", ".pyo"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "dist"))
    args = ap.parse_args()
    out = Path(args.out).resolve()
    if out.exists():
        shutil.rmtree(out)
    if not (ROOT / "index.html").exists() or not (ROOT / "d").is_dir():
        print("✗ 还没有构建产物：先跑 md_deals.py → maintain_deals.py → build_site.py", file=sys.stderr)
        return 1
    n = 0
    for src in sorted(ROOT.rglob("*")):
        rel = src.relative_to(ROOT)
        if rel.parts[0] in EXCLUDE_TOP or rel.as_posix() in EXCLUDE_REL:
            continue
        if any(p in EXCLUDE_NAMES for p in rel.parts) or src.suffix in EXCLUDE_SUFFIX:
            continue
        if src.is_dir() or src.is_symlink():
            continue
        dst = out / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        n += 1
    print(f"dist：{n} 个文件 → {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
