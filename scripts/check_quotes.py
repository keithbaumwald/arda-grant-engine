"""Verify primary-source quotes in a grant research JSON file against live web pages.

Usage:
    python3 scripts/check_quotes.py research/<lane>.json
    python3 scripts/check_quotes.py --self-test
"""
import concurrent.futures
import html
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path


def normalize(text):
    text = html.unescape(text)
    text = re.sub(r"<script[^>]*>.*?</script>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def check_row(row):
    url = row.get("source_url", "").strip()
    quote = row.get("source_quote", "").strip()
    rid = row.get("id", row.get("programme", "unknown"))
    if not url or not quote:
        return (rid, "MISSING_FIELDS", url)
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0 (compatible; ARDAGrantVerifier/1.0)"},
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = resp.read().decode("utf-8", errors="ignore")
    except urllib.error.HTTPError as e:
        return (rid, f"BLOCKED_HTTP_{e.code}", url)
    except Exception as e:
        return (rid, f"FETCH_ERROR:{type(e).__name__}", url)

    haystack = normalize(body)
    needle = re.sub(r"\s+", " ", quote).strip().lower()
    if needle in haystack:
        return (rid, "VERIFIED", url)
    return (rid, "QUOTE_MISMATCH", url)


def self_test():
    sample = "<div><p>The award is <b>$100,000</b> for early-career architects.</p></div>"
    assert "award is $100,000 for early-career architects." in normalize(sample)
    print("check_quotes self-test passed")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/check_quotes.py <lane.json> | --self-test")
        sys.exit(2)
    if sys.argv[1] == "--self-test":
        self_test()
        sys.exit(0)

    path = Path(sys.argv[1])
    rows = json.loads(path.read_text(encoding="utf-8"))
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(check_row, rows))

    counts = {}
    for rid, status, url in results:
        counts[status] = counts.get(status, 0) + 1
        print(f"[{status:16}] {rid} -> {url}")
    print("\nSummary:", json.dumps(counts))
    if counts.get("QUOTE_MISMATCH") or counts.get("MISSING_FIELDS"):
        sys.exit(1)
