#!/usr/bin/env python3
"""Check that every link in titles.tsv answers 200 and that its page title is still what it was.

titles.tsv holds one line per link: the URL, a TAB, and a piece of text that the page's
<title> must contain (compared without regard to case). Lines that are empty or start
with '#' are skipped. A third column "blocks-ci" marks a site that turns away GitHub's
runners while it works for people: for it a timeout or refused connection is a warning.

A bot-check page ("One moment, please...", "Just a moment...") is always a warning, not a
failure: the site is there, it only would not show its page to the checker.

Usage: python check_titles.py [titles.tsv] [README.md]

With a README given, it also fails for every link in the README that has no line in
titles.tsv, and for every line in titles.tsv whose link is no longer in the README.
Exit code 0 when everything passes, 1 otherwise; the failures are listed on stdout.
"""

import concurrent.futures
import html
import re
import sys
import time
import urllib.error
import urllib.request

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
TIMEOUT = 30
ATTEMPTS = 4
WORKERS = 6
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title\s*>", re.IGNORECASE | re.DOTALL)
CHALLENGE_TITLES = ("one moment, please", "just a moment", "attention required", "checking your browser")
README_LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")


def fetch(url):
    """Return (status, final_url, body text) for url, following redirects."""
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.8",
        },
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        body = response.read(2_000_000)
        charset = response.headers.get_content_charset() or "utf-8"
        return response.status, response.geturl(), body.decode(charset, errors="replace")


def check(url, expected, blocks_ci=False):
    """Return (None, None) when url passes, else (failure, None) or (None, warning)."""
    last_error = ""
    for attempt in range(ATTEMPTS):
        try:
            status, _, text = fetch(url)
        except urllib.error.HTTPError as error:
            last_error = f"HTTP {error.code}"
        except Exception as error:  # timeouts, DNS, TLS, resets
            last_error = f"{type(error).__name__}: {error}"
        else:
            if status != 200:
                last_error = f"HTTP {status}"
            else:
                match = TITLE_RE.search(text)
                title = " ".join(html.unescape(match.group(1)).split()) if match else ""
                if expected.casefold() in title.casefold():
                    return None, None
                if any(title.casefold().startswith(c) for c in CHALLENGE_TITLES):
                    return None, f"{url}\n    a bot-check page ({title!r}); not checked"
                return f"{url}\n    title {title!r} does not contain {expected!r}", None
        if attempt + 1 < ATTEMPTS:
            time.sleep(5 * 2**attempt)  # 5, 10, 20 s: rate limits (429) usually clear
    if blocks_ci and not last_error.startswith("HTTP "):
        return None, f"{url}\n    {last_error} (marked blocks-ci)"
    return f"{url}\n    {last_error}", None


def read_titles(path):
    entries = []
    with open(path, encoding="utf-8") as tsv:
        for number, line in enumerate(tsv, 1):
            line = line.rstrip("\r\n")
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) not in (2, 3) or not parts[0] or not parts[1] or parts[2:] not in ([], ["blocks-ci"]):
                raise ValueError(f"{path}:{number}: expected 'url<TAB>title text[<TAB>blocks-ci]', got {line!r}")
            entries.append((parts[0], parts[1], parts[2:] == ["blocks-ci"]))
    return entries


def coverage(entries, readme):
    """Return lines for README links missing from titles.tsv and the other way round."""
    with open(readme, encoding="utf-8") as text:
        links = {link for link in README_LINK_RE.findall(text.read()) if not link.endswith(".svg")}
    listed = {url for url, *_ in entries}
    problems = [f"{url}\n    in {readme} but has no line in titles.tsv" for url in sorted(links - listed)]
    problems += [f"{url}\n    in titles.tsv but not in {readme}" for url in sorted(listed - links)]
    return problems


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    path = sys.argv[1] if len(sys.argv) > 1 else "titles.tsv"
    try:
        entries = read_titles(path)
    except ValueError as error:
        print(error)
        return 1

    failures = coverage(entries, sys.argv[2]) if len(sys.argv) > 2 else []

    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(lambda entry: check(*entry), entries))
    broken = [failure for failure, _ in results if failure]
    warnings = [warning for _, warning in results if warning]
    failures += broken

    for failure in failures:
        print(failure)
    for warning in warnings:
        print(f"warning: {warning}")
    passed = len(entries) - len(broken) - len(warnings)
    print(f"{passed} of {len(entries)} links passed, {len(warnings)} warnings.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
