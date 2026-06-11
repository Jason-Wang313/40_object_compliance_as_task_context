import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SRC = DOCS / "related_work_matrix.csv"
OUT = DOCS / "literature_tiers.csv"

KEYWORDS = [
    "compliance", "stiffness", "impedance", "admittance", "tactile", "deformable",
    "soft", "fragile", "grasp", "manipulation", "assembly", "insertion", "force",
    "contact", "variable stiffness", "elastic", "shape", "soft robotic"
]


def score(row):
    text = " ".join([row.get("title", ""), row.get("venue", ""), row.get("query", "")]).lower()
    s = 0
    for kw in KEYWORDS:
        if kw in text:
            s += 2 if "compliance" in kw or "impedance" in kw or "tactile" in kw else 1
    if "robot" in text or "robotics" in text:
        s += 2
    if re.search(r"\b(icra|iros|rss|corl|science robotics|nature|science)\b", text):
        s += 2
    return s


def main():
    with SRC.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    dedup = {}
    for row in rows:
        key = row["doi"] or row["title"].lower()
        if key not in dedup:
            row["score"] = str(score(row))
            dedup[key] = row
    ranked = sorted(dedup.values(), key=lambda r: (int(r["score"]), r["year"], r["title"]), reverse=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(ranked[0].keys()))
        writer.writeheader()
        writer.writerows(ranked[:300])
    print({"selected": len(ranked[:300]), "out": str(OUT)})


if __name__ == "__main__":
    main()
