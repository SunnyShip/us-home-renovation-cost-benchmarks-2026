# -*- coding: utf-8 -*-
"""
Zero-dependency Python 3 reference script for computing asymmetric regional
US home renovation estimates from the 2026 HomeCostGenie open CSV dataset.
Interactive 5-digit ZIP calculator: https://homecostgenie.com/
Methodology reference: https://homecostgenie.com/methodology
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def load_csv_by_key(filename: str, key_col: str) -> dict[str, dict[str, str]]:
    with open(DATA_DIR / filename, mode="r", encoding="utf-8") as f:
        return {row[key_col]: row for row in csv.DictReader(f)}


def estimate_line_item(
    cat_row: dict[str, str],
    reg_row: dict[str, str],
    era_row: dict[str, str],
    quantity: float,
    tier: str = "mid_range_usd",
) -> dict[str, float]:
    base_unit = float(cat_row[tier])
    base_total = base_unit * quantity

    labor_share = (float(cat_row["labor_share_min_pct"]) + float(cat_row["labor_share_max_pct"])) / 200.0
    equip_share = float(cat_row["equipment_share_pct"]) / 100.0
    mat_share = max(0.0, 1.0 - labor_share - equip_share)

    reg_labor = float(reg_row["skilled_labor_multiplier"])
    reg_mat = float(reg_row["materials_delivery_multiplier"])
    era_prep = float(era_row["labor_prep_multiplier"])

    materials_cost = base_total * mat_share * reg_mat
    labor_cost = base_total * labor_share * reg_labor * era_prep
    equip_cost = base_total * equip_share
    direct_subtotal = materials_cost + labor_cost + equip_cost

    return {
        "materials": round(materials_cost, 2),
        "labor": round(labor_cost, 2),
        "equipment": round(equip_cost, 2),
        "direct_total": round(direct_subtotal, 2),
    }


def main() -> None:
    cats = load_csv_by_key("us_renovation_unit_costs_2026.csv", "category_id")
    regs = load_csv_by_key("us_regional_cost_multipliers_2026.csv", "region_id")
    eras = load_csv_by_key("us_building_era_conditions_2026.csv", "condition_id")

    # Example: 180 sq ft Mid-Range Kitchen + 1 Primary Bath in a 1968 Pre-1975 Home
    scope = [
        ("CAT-01", 180, "180 sq ft Kitchen Remodel"),
        ("CAT-02", 1, "1 Primary Bathroom Remodel"),
        ("CAT-13", 1, "200A Electrical Panel Upgrade"),
    ]
    era = eras["ERA-03"]  # Pre-1975 Older Home (+8% labor prep, 20% contingency)

    print("=== 2026 Unit-Cost Remodel Comparison (Pre-1975 Home) ===")
    for reg_id in ("REG-01", "REG-18", "REG-24"):
        reg = regs[reg_id]
        direct_sum = 0.0
        for cid, qty, _ in scope:
            res = estimate_line_item(cats[cid], reg, era, qty)
            direct_sum += res["direct_total"]

        gc_overhead = direct_sum * (float(era["typical_gc_overhead_pct"]) / 100.0)
        contingency = direct_sum * (float(era["recommended_contingency_pct"]) / 100.0)
        midpoint = direct_sum + gc_overhead + contingency
        low_bid = midpoint * 0.87
        high_bid = midpoint * 1.16
        print(
            f"- {reg['metro_or_market']}: Midpoint ${midpoint:,.0f} "
            f"(Bid Range: ${low_bid:,.0f} - ${high_bid:,.0f})"
        )
    print("\nFull interactive 5-digit ZIP calculator: https://homecostgenie.com/")


if __name__ == "__main__":
    main()
