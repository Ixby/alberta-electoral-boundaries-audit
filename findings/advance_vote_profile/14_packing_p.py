"""Rerun the packing test's margin criterion (P2) on all 2023 ballots under rule P.

Academic report §5.3.1, packing signature, Calgary Zone A. The signature needs P1, P2 and P3 all
to hold. P1 (Zone A districts' mean population at least 5% above the provincial mean) uses no
ballots and is unchanged. P2 asks whether the party winning Zone A's districts wins them by
margins at least 15 percentage points above the provincial mean district winning margin. The
committed rescore (analysis/scripts/packing_signature_rescore.py,
data/outputs/packing_signature_rescore_2026-11-01.json) ran P2 on election-day ballots only. This
script runs the same arithmetic on rule P (Amendment 14) and, as a check, on Amendment 12's rule.

Same definitions as the rescore: Zone A is the list in
analysis/scripts/electoral_forensics_population.py; winning margin = |NDP - UCP| / (NDP + UCP)
x 100; the provincial mean is over every district of the map; P2 is scored on the NDP-won Zone A
districts. The thresholds were written in the same commit as the first detection run, so the
test has always been exploratory. This rerun changes no registered result.

Input: outputs/district_margins.csv (written by 05_models_headlines.py; p_* = rule P at lean 1.0,
m0_* = Amendment 12's rule).
Output: outputs/packing_p.json
"""
import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))  # works under python -I
import re

import pandas as pd

from _common import OUT, ROOT, write_json

MARGINS = OUT / "district_margins.csv"
ZONE_SRC = ROOT / "analysis/scripts/electoral_forensics_population.py"
P2_PP = 15.0


def norm(name):
    return re.sub(r"[\s\-–'’]", "", name).lower()


def zone_a():
    src = ZONE_SRC.read_text(encoding="utf-8")
    block = re.search(r"CALGARY_ZONE_A\s*=\s*\{(.*?)\}", src, re.S).group(1)
    return {norm(n) for n in re.findall(r'"([^"]+)"', block)}


def score(df, ndp, ucp):
    zone = zone_a()
    d = df[(df[ndp] + df[ucp]) > 0].copy()
    d["margin_pp"] = (d[ndp] - d[ucp]).abs() / (d[ndp] + d[ucp]) * 100
    prov = d["margin_pp"].mean()
    z = d[d["district"].map(norm).isin(zone)]
    ndp_won = z[z[ndp] > z[ucp]]
    m_ndp = ndp_won["margin_pp"].mean() if len(ndp_won) else None
    excess = (m_ndp - prov) if m_ndp is not None else None
    return {
        "districts_scored": int(len(d)),
        "zone_a_districts": int(len(z)),
        "zone_a_ndp_won": int(len(ndp_won)),
        "zone_a_ucp_won": int((z[ucp] > z[ndp]).sum()),
        "provincial_mean_winning_margin_pp": round(float(prov), 2),
        "zone_a_ndp_won_mean_margin_pp": round(float(m_ndp), 2) if m_ndp is not None else None,
        "excess_over_provincial_pp": round(float(excess), 2) if excess is not None else None,
        "p2_threshold_pp": P2_PP,
        "p2_pass": bool(excess is not None and excess >= P2_PP),
    }


def main():
    df = pd.read_csv(MARGINS)
    res = {}
    for m in ("minority_89", "majority_89"):
        sub = df[df["map"] == m]
        res[m] = {
            "rule_p": score(sub, "p_ndp", "p_ucp"),
            "amendment_12_rule": score(sub, "m0_ndp", "m0_ucp"),
        }
    mp = res["minority_89"]["rule_p"]
    out = {
        "test": "Packing signature P2, Calgary Zone A (academic report §5.3.1), all 2023 ballots",
        "rule": "Signature detected only if P1, P2 and P3 all pass; this file scores P2 only",
        "results": res,
        "verdict_minority_rule_p": (
            f"{'Detected' if mp['p2_pass'] else 'Not detected'} on P2: the NDP wins "
            f"{mp['zone_a_ndp_won']} of {mp['zone_a_districts']} Zone A districts, by "
            f"{mp['zone_a_ndp_won_mean_margin_pp']:.1f} points on average, "
            f"{mp['excess_over_provincial_pp']:+.1f} against the provincial mean of "
            f"{mp['provincial_mean_winning_margin_pp']:.1f}; P2 needs +{P2_PP:.0f}."
        ),
    }
    write_json("packing_p.json", out, __file__, [MARGINS, ZONE_SRC])
    print(out["verdict_minority_rule_p"])
    for m, r in res.items():
        for k, v in r.items():
            print(m, k, v)


if __name__ == "__main__":
    main()
