"""ARDA 2027 grant portfolio: exact win distribution (gross & ARDA net share) and dashboard builder.

Reads data/plan-data.json (the single source of truth for site/public/index.html).
Odds are conservative red-teamed estimates, not published guarantees. Edit data/plan-data.json, then:
    python3 scripts/portfolio.py          print solo, partnered gross, and ARDA net share numbers
    python3 scripts/portfolio.py --page   inject data/plan-data.json into site/public/index.html
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "plan-data.json"
PAGE_PATH = ROOT / "site" / "public" / "index.html"
DATA = json.loads(DATA_PATH.read_text(encoding="utf-8"))


def distribution(bets, prob_key="p", amt_key="ask"):
    """Exact discrete distribution of total dollars won in $500 steps."""
    dist = {0: 1.0}
    for b in bets:
        p = b[prob_key]
        if p <= 0:
            continue
        step = round(b[amt_key] / 500)
        nxt = {}
        for total, prob in dist.items():
            nxt[total] = nxt.get(total, 0.0) + prob * (1.0 - p)
            nxt[total + step] = nxt.get(total + step, 0.0) + prob * p
        dist = nxt
    return sorted(dist.items())


def chance_of(dist, usd):
    return sum(prob for total, prob in dist if total * 500 >= usd)


def quantile(dist, q):
    run = 0.0
    for total, prob in dist:
        run += prob
        if run >= q:
            return total * 500
    return dist[-1][0] * 500


def summary(bets, prob_key="p", amt_key="ask"):
    d = distribution(bets, prob_key, amt_key)
    return {
        "bets": len(bets),
        "total_pool_usd": sum(b[amt_key] for b in bets),
        "expected_value_usd": round(sum(b[amt_key] * b[prob_key] for b in bets)),
        "p50_median_usd": quantile(d, 0.50),
        "p90_good_year_usd": quantile(d, 0.90),
        "chance_25k_plus": round(chance_of(d, 25_000), 3),
        "chance_50k_plus": round(chance_of(d, 50_000), 3),
        "chance_100k_plus": round(chance_of(d, 100_000), 3),
    }


def self_check(bets):
    toy = distribution([{"ask": 100_000, "p": 0.5}] * 2, "p", "ask")
    assert [round(p, 6) for _, p in toy] == [0.25, 0.5, 0.25], f"toy check failed: {toy}"
    for prob_key, amt_key in (("p", "net"), ("pp", "ask"), ("pp", "net")):
        total_prob = sum(prob for _, prob in distribution(bets, prob_key, amt_key))
        assert abs(total_prob - 1.0) < 1e-9, f"{prob_key}/{amt_key} sums to {total_prob}"
    for b in bets:
        assert 0 <= b["p"] <= b["pp"] < 1, f"bad odds on {b['id']}"
        assert 0 < b["net"] <= b["ask"], f"bad ask/net on {b['id']}"


def inject_page():
    html = PAGE_PATH.read_text(encoding="utf-8")
    block = (
        "/*DATA-START*/\n"
        "const DATA = " + json.dumps(DATA, ensure_ascii=False) + ";\n"
        "/*DATA-END*/"
    )
    updated, count = re.subn(
        r"/\*DATA-START\*/.*?/\*DATA-END\*/",
        lambda _: block,
        html,
        flags=re.S,
    )
    assert count == 1, f"expected 1 DATA block in {PAGE_PATH}, found {count}"
    PAGE_PATH.write_text(updated, encoding="utf-8")
    print(f"Updated {PAGE_PATH}")


if __name__ == "__main__":
    bets = DATA["bets"]
    self_check(bets)
    for label, pk, ak in (
        ("Solo / ARDA alone", "p", "net"),
        ("With partner (gross project value)", "pp", "ask"),
        ("With partner (ARDA net share only)", "pp", "net"),
    ):
        print(f"\n{label}")
        for k, v in summary(bets, pk, ak).items():
            fmt = f"{v * 100:.1f}%" if k.startswith("chance_") else f"{v:,}"
            print(f"  {k}: {fmt}")
    if "--page" in sys.argv:
        inject_page()
