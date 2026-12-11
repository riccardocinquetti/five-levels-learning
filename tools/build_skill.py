#!/usr/bin/env python3
"""Validate the skill and build dist/five-levels-learning.skill reproducibly.

The .skill file is a zip of the skill folder (top-level folder included),
without evals/, __pycache__/, *.pyc and .DS_Store. Entries are sorted, carry
a fixed timestamp and text files are stored with LF line endings, so the same
sources always give the same archive. `--check` compares the archives entry by
entry (name, order, date, permissions, uncompressed bytes), so a different zlib
on another OS does not make the committed package look out of date.

Usage:
  python tools/build_skill.py            # validate + rebuild dist/
  python tools/build_skill.py --check    # validate + fail if dist/ is stale
  python tools/build_skill.py --validate # validate only

Standard library only. PyYAML is used for the frontmatter if installed.
"""
from __future__ import annotations

import argparse
import io
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "five-levels-learning"
DIST = ROOT / "dist" / f"{SKILL_DIR.name}.skill"

EXCLUDE_DIRS = {"__pycache__", "node_modules", ".pytest_cache"}
ROOT_EXCLUDE_DIRS = {"evals"}
EXCLUDE_FILES = {".DS_Store"}
EXCLUDE_SUFFIXES = {".pyc"}
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
FIXED_DATE = (1980, 1, 1, 0, 0, 0)
TEXT_SUFFIXES = {".md", ".py", ".txt", ".json", ".yaml", ".yml", ".csv", ".tsv", ".html"}


def parse_frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        raise ValueError("SKILL.md has no YAML frontmatter")
    block = m.group(1)
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(block)
    except ImportError:  # minimal fallback: top-level `key: value` and quoted strings
        data = {}
        for line in block.splitlines():
            if not line or line.startswith((" ", "\t")):
                continue
            key, _, value = line.partition(":")
            value = value.strip()
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
            data[key.strip()] = value if value else {}
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a mapping")
    return data


def validate(skill_dir: Path = SKILL_DIR) -> list[str]:
    """Return a list of problems (empty = valid). Mirrors the Skills upload rules."""
    problems = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return ["SKILL.md not found"]
    try:
        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    except ValueError as e:
        return [str(e)]
    extra = set(fm) - ALLOWED_KEYS
    if extra:
        problems.append(f"unexpected frontmatter keys: {sorted(extra)}")
    name = str(fm.get("name", "")).strip()
    desc = str(fm.get("description", "")).strip()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        problems.append(f"bad name: {name!r}")
    if name != skill_dir.name:
        problems.append(f"name {name!r} differs from folder {skill_dir.name!r}")
    if not desc:
        problems.append("missing description")
    if len(desc) > 1024:
        problems.append(f"description too long ({len(desc)} > 1024)")
    if "<" in desc or ">" in desc:
        problems.append("description contains < or >")
    nested = [p for p in skill_dir.rglob("SKILL.md") if p != skill_md and included(p.relative_to(skill_dir))]
    if nested:
        problems.append(f"extra SKILL.md files: {nested}")
    for doc in (p for p in files_to_pack(skill_dir) if p.suffix == ".md"):
        for ref in re.findall(r"`((?:references|scripts|assets)/[\w./-]+)`", doc.read_text(encoding="utf-8")):
            if not (skill_dir / ref).exists():
                problems.append(f"{doc.relative_to(skill_dir).as_posix()} points to a missing file: {ref}")
    return problems


def included(rel: Path) -> bool:
    parts = rel.parts
    if any(p in EXCLUDE_DIRS for p in parts[:-1]):
        return False
    if len(parts) > 1 and parts[0] in ROOT_EXCLUDE_DIRS:
        return False
    return rel.name not in EXCLUDE_FILES and rel.suffix not in EXCLUDE_SUFFIXES


def files_to_pack(skill_dir: Path = SKILL_DIR) -> list[Path]:
    files = [p for p in skill_dir.rglob("*") if p.is_file() and included(p.relative_to(skill_dir))]
    # Sort on the POSIX string: Windows paths compare case-insensitively, which moves SKILL.md.
    return sorted(files, key=lambda p: p.relative_to(skill_dir).as_posix())


def read_for_zip(path: Path) -> bytes:
    """File bytes, with CRLF turned into LF for text files (Windows checkouts and editors)."""
    data = path.read_bytes()
    return data.replace(b"\r\n", b"\n") if path.suffix.lower() in TEXT_SUFFIXES else data


def build_bytes(skill_dir: Path = SKILL_DIR) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in files_to_pack(skill_dir):
            arc = path.relative_to(skill_dir.parent).as_posix()
            info = zipfile.ZipInfo(arc, date_time=FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if path.suffix == ".py" else 0o644) << 16
            zf.writestr(info, read_for_zip(path))
    return buf.getvalue()


def entries(data: bytes) -> list[tuple]:
    """What a package holds, independent of how zlib compressed it."""
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        return [(i.filename, i.date_time, i.external_attr, zf.read(i)) for i in zf.infolist()]


def same_package(a: bytes, b: bytes) -> bool:
    return a == b or entries(a) == entries(b)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="fail if dist/ is not up to date")
    mode.add_argument("--validate", action="store_true", help="only validate the skill")
    args = ap.parse_args(argv)

    problems = validate()
    if problems:
        print("Skill is NOT valid:\n  - " + "\n  - ".join(problems))
        return 1
    print(f"Skill is valid ({len(files_to_pack())} files to package).")
    if args.validate:
        return 0

    data = build_bytes()
    if args.check:
        if not DIST.exists() or not same_package(DIST.read_bytes(), data):
            print(f"{DIST.relative_to(ROOT)} is out of date: run `python tools/build_skill.py` and commit it.")
            return 1
        print(f"{DIST.relative_to(ROOT)} is up to date.")
        return 0

    DIST.parent.mkdir(parents=True, exist_ok=True)
    DIST.write_bytes(data)
    print(f"Wrote {DIST.relative_to(ROOT)} ({len(data):,} bytes).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
