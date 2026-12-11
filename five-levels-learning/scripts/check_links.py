#!/usr/bin/env python3
"""Check every http(s) URL in one or more Markdown/text files.

Classifies each link as:
  OK        2xx/3xx (after redirects)
  BLOCKED?  401/403/429/999: the site refuses bots but probably works in a browser; check manually
  BROKEN    404/410, other 4xx, 5xx, or DNS/connection failure: replace or remove
  PROXY     refused by a network proxy/policy (not the site's fault); check from another network

Uses only the standard library and honours HTTPS_PROXY / SSL_CERT_FILE.

Usage:
  python check_links.py roadmap.md [more.md ...] [--timeout 15] [--workers 8] [--json report.json]
Exit code: 0 if no BROKEN links, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import re
import ssl
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s<>\"`\]|]+")
TRAILING = ".,;:!?*_~'"


def clean_url(u: str) -> str:
    """Trim punctuation that ends a sentence or a Markdown link, keeping balanced
    parentheses that belong to the URL (e.g. Wikipedia's Mercury_(planet))."""
    while True:
        before = u
        u = u.rstrip(TRAILING)
        while u.endswith(")") and u.count(")") > u.count("("):
            u = u[:-1]
        if u == before:
            return u
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) five-levels-link-check/1.0"


def extract(paths: list[str]) -> list[str]:
    urls = []
    for p in paths:
        for m in URL_RE.finditer(Path(p).read_text(encoding="utf-8-sig")):
            u = clean_url(m.group(0))
            if "{" in u or "}" in u:  # template placeholders
                continue
            urls.append(u)
    return list(dict.fromkeys(urls))


def request(url: str, method: str, timeout: float, ctx: ssl.SSLContext):
    req = urllib.request.Request(url, method=method, headers={
        "User-Agent": UA, "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
        "Accept-Language": "en,it;q=0.8"})
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
        if method == "GET":
            r.read(2048)
        return r.status, r.geturl()


def check(url: str, timeout: float) -> dict:
    ctx = ssl.create_default_context()
    last = None
    for method in ("HEAD", "GET"):
        try:
            status, final = request(url, method, timeout, ctx)
            return {"url": url, "status": status, "final": final, "result": "OK"}
        except urllib.error.HTTPError as e:
            last = {"url": url, "status": e.code, "final": url}
            if e.code in (405, 400, 403, 429, 501) and method == "HEAD":
                continue  # many servers reject HEAD; retry with GET
            break
        except urllib.error.URLError as e:
            reason = str(e.reason)
            if "403" in reason or "407" in reason or "Tunnel connection failed" in reason:
                return {"url": url, "status": None, "final": url, "result": "PROXY", "error": reason}
            last = {"url": url, "status": None, "final": url, "error": reason}
            break
        except Exception as e:  # timeouts, SSL errors, etc.
            last = {"url": url, "status": None, "final": url, "error": f"{type(e).__name__}: {e}"}
            break
    code = last.get("status")
    if code in (401, 403, 429, 999):
        last["result"] = "BLOCKED?"
    else:
        last["result"] = "BROKEN"
    return last


def safe_console() -> None:
    """Print what the console cannot encode as \\uXXXX instead of crashing.

    A redirected stdout on Windows uses the ANSI code page (e.g. cp1252), and
    PYTHONIOENCODING / PYTHONUTF8 are ignored under `python -I`."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")


def main(argv=None) -> int:
    safe_console()  # URLs with non-Latin characters on a Windows code page
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--timeout", type=float, default=15)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--json", help="write a JSON report here")
    args = ap.parse_args(argv)

    urls = extract(args.files)
    if not urls:
        print("No URLs found.")
        return 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda u: check(u, args.timeout), urls))

    order = {"BROKEN": 0, "PROXY": 1, "BLOCKED?": 2, "OK": 3}
    for r in sorted(results, key=lambda r: (order[r["result"]], r["url"])):
        extra = f" -> {r['final']}" if r.get("final") and r["final"] != r["url"] else ""
        err = f"  ({r['error']})" if r.get("error") else ""
        print(f"{r['result']:9} {str(r.get('status') or '-'):>4}  {r['url']}{extra}{err}")
    counts = {k: sum(r["result"] == k for r in results) for k in order}
    print("\nSummary: " + ", ".join(f"{k} {v}" for k, v in counts.items()) + f" (total {len(results)})")
    if counts["PROXY"]:
        print("Note: PROXY results mean this machine's network policy blocked the request; "
              "they say nothing about the link itself.")
    if args.json:
        Path(args.json).write_text(json.dumps(results, indent=2), encoding="utf-8")
    return 1 if counts["BROKEN"] else 0


if __name__ == "__main__":
    sys.exit(main())
