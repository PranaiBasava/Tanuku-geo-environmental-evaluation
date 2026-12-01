"""Check the 2009 and 2020 land use / land cover table and print the change per class.

Added in 2026 when the project was prepared for this repository. It was not part of the
original 2021 project. It only reads docs/landuse_2009_2020.csv (the report's figures) and
uses the Python standard library, so it runs with any Python 3.8+:

    python scripts/check_landuse_table.py
"""
import csv
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "docs" / "landuse_2009_2020.csv"
STUDY_AREA_SQKM = 69.93  # report section 1.3
AGRICULTURE = ["Double crop", "Plantation with mixed crop", "Plantation", "Fallow land"]
WATER = ["Canal / channel", "Drain", "Tanks"]


def number(text):
    return float(text) if text.strip() else None


def main():
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    total = next(r for r in rows if r["class"].startswith("Total"))
    classes = [r for r in rows if not r["class"].startswith("Total")]

    print(f"{'Class':28} {'2009':>9} {'2020':>9} {'Change':>9} {'Change %':>9}")
    for r in classes:
        a, b = number(r["area_2009_sqkm"]), number(r["area_2020_sqkm"])
        if a is None and b is None:
            print(f"{r['class']:28} {'-':>9} {'-':>9} {'':>9} {'':>9}  (mapped, no area reported)")
            continue
        if b is None:
            print(f"{r['class']:28} {a:9.3f} {'-':>9} {'':>9} {'':>9}  (no matching 2020 class)")
            continue
        a0 = a or 0.0
        pct = f"{(b - a0) / a0 * 100:+.1f}" if a else "new"
        print(f"{r['class']:28} {a0:9.3f} {b:9.3f} {b - a0:+9.3f} {pct:>9}")

    for year, col in (("2009", "area_2009_sqkm"), ("2020", "area_2020_sqkm")):
        s = sum(number(r[col]) or 0.0 for r in classes)
        stated = number(total[col])
        print(f"\n{year}: rows add up to {s:.3f} sq km; stated total {stated:.2f}; "
              f"study area {STUDY_AREA_SQKM:.2f}; difference from stated {s - stated:+.3f}")

    for label, group in (("Agricultural classes", AGRICULTURE), ("Water classes", WATER)):
        sel = [r for r in classes if r["class"] in group]
        a = sum(number(r["area_2009_sqkm"]) or 0.0 for r in sel)
        b = sum(number(r["area_2020_sqkm"]) or 0.0 for r in sel)
        print(f"{label} ({', '.join(group)}): {a:.2f} -> {b:.2f} sq km ({b - a:+.2f}, {(b - a) / a * 100:+.1f}%)")

    # Percentages printed in the report, recomputed from the areas
    print("\nPrinted percentage vs area / 69.97 and area / 69.93:")
    for r in classes:
        for year in ("2009", "2020"):
            area, pct = number(r[f"area_{year}_sqkm"]), number(r[f"pct_{year}_report"])
            if area is None or pct is None:
                continue
            p97, p93 = area / 69.97 * 100, area / STUDY_AREA_SQKM * 100
            flag = "" if min(abs(p97 - pct), abs(p93 - pct)) < 0.02 else "  <- does not match either"
            print(f"  {year} {r['class']:26} printed {pct:7.3f}  /69.97 {p97:7.3f}  /69.93 {p93:7.3f}{flag}")


if __name__ == "__main__":
    main()
