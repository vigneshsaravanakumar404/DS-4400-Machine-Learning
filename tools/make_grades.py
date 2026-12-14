"""Render GRADES.md from grades.csv (stdlib only).

    python tools/make_grades.py

grades.csv columns: category,item,score,out_of,percent,weight,source,folder
- weight is the category's share of the final grade (%), blank if it does not count.
- source is Canvas, Gradescope or pending (pending rows have an empty score).
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FINAL_GRADE = "In progress"


def num(s):
    s = (s or "").strip()
    return float(s) if s else None


def fmt(x):
    if x is None:
        return ""
    return f"{x:g}"


def main():
    with open(ROOT / "grades.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    cats = {}
    for r in rows:
        cats.setdefault(r["category"], []).append(r)

    out = ["# Grades — DS 4400 Machine Learning (Fall 2026)", ""]
    out.append("Generated from [`grades.csv`](grades.csv) by `python tools/make_grades.py`. "
               "Scores marked Gradescope were entered manually from Gradescope.")
    out += ["", "## Summary", "", "| Category | Weight | Graded | Average |", "|---|---|---|---|"]
    for cat, items in cats.items():
        pcts = [num(r["percent"]) for r in items if num(r["percent"]) is not None]
        graded = sum(1 for r in items if r["source"] != "pending")
        weight = items[0]["weight"]
        avg = f"{sum(pcts) / len(pcts):.1f}%" if pcts else "—"
        out.append(f"| {cat} | {weight + '%' if weight else '—'} | {graded}/{len(items)} | {avg} |")

    out += ["", "## All items", "", "| Category | Item | Score | Out of | % | Source |", "|---|---|---|---|---|---|"]
    for r in rows:
        item = f"[{r['item']}]({r['folder']}/)" if r["folder"] else r["item"]
        score = fmt(num(r["score"])) if r["source"] != "pending" else "pending"
        pct = f"{num(r['percent']):.1f}%" if num(r["percent"]) is not None else ""
        out.append(f"| {r['category']} | {item} | {score} | {fmt(num(r['out_of']))} | {pct} | {r['source']} |")

    out += ["", f"**Final grade:** {FINAL_GRADE}", "",
            "Notes: Canvas counts the in-class activities (ICAs) as one 5-point item (`ICA total`); the individual "
            "ICA rows come from Gradescope. PPVs are optional practice sets worth exam extra credit.",
            "", "Weights (syllabus): in-class activities 5% (+5% extra credit), homework 15% (lowest dropped), "
            "puzzles 20% (10% each), exams 60% (20% each, +1% extra credit each). No curve.", ""]
    (ROOT / "GRADES.md").write_text("\n".join(out), encoding="utf-8")
    print("wrote GRADES.md")


if __name__ == "__main__":
    main()
