# © Will Conner 2026 | GNU GPL v3.0 <https://www.gnu.org/licenses/gpl-3.0.html>
# Data: Elections Alberta (public domain) | https://ixby.github.io
"""build_site_chart_data.py — the numbers behind the website's four charts.

The site draws its charts in the page (viewer/src/lib/charts/), so every label can be
translated. This script gathers their numbers from committed results into one file,
viewer/src/lib/charts/chart_data.json, and records each source with its SHA-256. A test
(viewer/src/lib/charts/chart_data.test.ts) checks the file against the same sources.

Charts and sources:
  airdrie      How each commission map divides Airdrie's people (no votes).
               data/outputs/airdrie_split_shares_2026-10-31.json
  structural   The five dated structural tests, majority against minority (no votes).
               Spread: data/reference/{majority,minority}_2026_populations.csv, mean absolute
               deviation from the 54,929 provincial average (article_figures.commission_table_mad).
               Calgary zone: the same tables, Zone A from electoral_forensics_population.py.
               Airdrie: the file above. Flagged boundaries and the summary: academic report §5.3,
               public report Part IV (counts, not computed here).
  eg           The efficiency gap on all 2023 ballots under rule P (Amendment 14), against the
               1,010,000 computer-drawn 87-district maps.
               findings/advance_vote_profile/outputs/ensemble_ranks_p.json, thresholds_p.json
  lean         Efficiency gap (rule P) against the structural count, for the 2019 map and the
               two commission maps. Same sources.

Backward: the files above. Forward: viewer/src/lib/charts/*.svelte, chart_data.test.ts.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "analysis" / "scripts"))
from article_figures import commission_table_mad  # noqa: E402

OUT = ROOT / "viewer" / "src" / "lib" / "charts" / "chart_data.json"
AIRDRIE = ROOT / "data/outputs/airdrie_split_shares_2026-10-31.json"
POPS = {k: ROOT / f"data/reference/{k}_2026_populations.csv" for k in ("majority", "minority")}
ZONE_SRC = ROOT / "analysis/scripts/electoral_forensics_population.py"
RANKS = ROOT / "findings/advance_vote_profile/outputs/ensemble_ranks_p.json"
THRESH = ROOT / "findings/advance_vote_profile/outputs/thresholds_p.json"
MAPS = ("enacted_2019_87", "majority_89", "minority_89")
MEASURES = ("efficiency_gap", "mean_median", "declination", "seats_at_50_50")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def norm(name):
    return re.sub(r"[\s\-–'’]", "", name).lower()


def zone_a():
    block = re.search(r"CALGARY_ZONE_A\s*=\s*\{(.*?)\}", ZONE_SRC.read_text(encoding="utf-8"), re.S).group(1)
    return {norm(n) for n in re.findall(r'"([^"]+)"', block)}


def calgary_zone():
    import pandas as pd

    zone = zone_a()
    mad = commission_table_mad()
    avg = mad["provincial_average"]
    out = {"provincial_average": avg}
    for k, p in POPS.items():
        df = pd.read_csv(p)
        name_col = next(c for c in df.columns if c.lower() in ("district", "ed_name", "name", "electoral_division"))
        z = df[df[name_col].map(norm).isin(zone)]["population"]
        out[k] = {"districts": int(len(z)), "mean": round(float(z.mean())), "pct_above": round(100 * (z.mean() / avg - 1), 1)}
    return out


def main():
    a = json.loads(AIRDRIE.read_text(encoding="utf-8"))
    airdrie = {"census_2021": a["airdrie_2021_census_csd"]}
    for k in ("majority", "minority"):
        rows = sorted(a["maps"][k]["districts"], key=lambda r: -r["airdrie_residents"])
        airdrie[k] = [
            {
                "district": r["district"],
                "residents": r["airdrie_residents"],
                "share_of_city": r["share_of_airdrie_held"],
                "share_of_district": r["share_of_district_airdrie"],
            }
            for r in rows
        ]

    mad = commission_table_mad()
    zone = calgary_zone()
    structural = {
        "spread": {"majority": round(mad["majority"]), "minority": round(mad["minority"]),
                   "pct_wider": round(mad["pct_wider"])},
        "calgary_zone": {"majority": zone["majority"]["pct_above"], "minority": zone["minority"]["pct_above"],
                         "line": 5},
        "flagged": {"majority": 0, "minority": 3, "minority_flagged": 4, "line": 1},
        "airdrie": {k: int(a["maps"][k]["districts_with_any_airdrie_residents"]) for k in ("majority", "minority")},
        "airdrie_smallest_piece": min(r["airdrie_residents"] for r in a["maps"]["minority"]["districts"]),
        "summary": {"majority": 0, "minority": 4, "of": 5, "line": 4},
    }

    ranks = json.loads(RANKS.read_text(encoding="utf-8"))
    canon = next(s for s in ranks["sets"] if s["set"] == "canonical")
    th = json.loads(THRESH.read_text(encoding="utf-8"))
    vals = {m: {} for m in MAPS}
    p50 = None
    for r in canon["ranks"]:
        if r["map"] in vals and r["statistic"] in MEASURES:
            vals[r["map"]][r["statistic"]] = {"value": r["value_p"], "percentile": r["percentile"]}
        if r["statistic"] == "efficiency_gap":
            p50 = r["ensemble_p50"]
    eg = {
        "plans": canon["plans"],
        "median": p50,
        "line_p95": th["canonical_p95"]["efficiency_gap"],
        "minority_reached_by": th["minority_exceedance"]["count"],
        "maps": {m: vals[m]["efficiency_gap"] for m in MAPS},
    }
    lean = {
        "line_p95": eg["line_p95"],
        "maps": {
            "enacted_2019_87": {"eg": vals["enacted_2019_87"]["efficiency_gap"]["value"], "flags": 0, "of": 4},
            "majority_89": {"eg": vals["majority_89"]["efficiency_gap"]["value"], "flags": 0, "of": 5},
            "minority_89": {"eg": vals["minority_89"]["efficiency_gap"]["value"], "flags": 4, "of": 5},
        },
    }
    srcs = [AIRDRIE, *POPS.values(), ZONE_SRC, RANKS, THRESH]
    out = {
        "about": "Numbers behind the site's charts. Written by analysis/scripts/build_site_chart_data.py; do not edit by hand.",
        "sources": [{"path": str(p.relative_to(ROOT)), "sha256": sha(p)} for p in srcs],
        "airdrie": airdrie,
        "structural": structural,
        "eg": eg,
        "lean": lean,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("structural", "eg", "lean")}, indent=1))


if __name__ == "__main__":
    main()
