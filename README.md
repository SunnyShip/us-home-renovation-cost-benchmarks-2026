# 2026 US Home Renovation & Remodel Unit-Cost Benchmarks (Open Dataset)

[![Dataset Year](https://img.shields.io/badge/Benchmarks-2026_US_Residential-2563eb)](https://homecostgenie.com/)
[![Methodology](https://img.shields.io/badge/Method-Unit_Cost_Method-10b981)](https://homecostgenie.com/methodology)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-f59e0b)](./LICENSE)

An open, structured dataset of **2026 US residential renovation and home remodeling unit costs**, **asymmetric regional ZIP-code multipliers**, and **building-era adjustment factors**.

Compiled and maintained by the **[HomeCostGenie](https://homecostgenie.com/)** Cost Research Team as an open reference for homeowners, real estate investors, house flippers, construction data analysts, and AI research agents.

- **Interactive Live Calculator (Free, Zero Sign-Up / No Phone Gate):** [https://homecostgenie.com/](https://homecostgenie.com/)
- **Full Unit-Cost Methodology & Formula Reference:** [https://homecostgenie.com/methodology](https://homecostgenie.com/methodology)
- **Whole-Home Budget Guide:** [Cost to Remodel a House (2026)](https://homecostgenie.com/cost-to-remodel-a-house) · [Cost Per Square Foot Guide](https://homecostgenie.com/home-renovation-cost-per-square-foot)

---

## Why Unit-Cost Modeling Beats Flat Per-Square-Foot Averages

Most consumer renovation blogs quote a single flat national number (e.g., *"\$100 to \$200 per sq ft"*), which breaks down in real residential bidding for three reasons:

1. **Wet & MEP Rooms vs. Dry Rooms:** A 200 sq ft kitchen or primary bath carries 6x–12x the trade density (plumbing, 200A electrical circuits, cabinetry, waterproofing) of a 200 sq ft bedroom.
2. **Asymmetric Regional Wages vs. National Materials:** Lumber, PEX, drywall, and appliances vary only `~6%–14%` nationwide, whereas skilled residential trade labor swings from `0.81x` (~\$63/hr blended in rural markets) to `1.52x` (~\$118+/hr in the San Francisco Bay Area and NYC).
3. **Housing Stock Era & Soft Costs:** Remodeling a pre-1975 home introduces plaster demolition, out-of-plumb framing, and code upgrades (`+8%` labor prep, `20%` contingency) that do not exist in a 2005 home or an unfinished basement shell (`-12%` labor discount).

### The 4-Layer Unit Cost Formula

```text
Item Direct Cost = (Base_Materials × 1.08_Cut_Waste × Regional_Material_Factor)
                 + (Base_Skilled_Labor × Building_Era_Prep_Factor × Regional_Labor_Factor)
                 + (Jobsite_Equipment_&_Consumables)

Total Project Estimate = Sum(Item Direct Costs)
                       + Municipal_Permit_&_Dumpster_Allowance
                       + General_Contractor_Overhead (0% DIY | 12% Small GC | 18% Design-Build)
                       + Contingency_Reserve (8%–20% by Home Era)
```

Realistic contractor bid spreads are modeled at **`-13%` (Low competitive bid)** to **`+16%` (High full-service bid)** around the itemized midpoint. See [How Accurate Are Home Renovation Cost Estimates?](https://homecostgenie.com/home-renovation-cost-estimate-accuracy) and [How to Estimate Renovation Costs in 3 Steps](https://homecostgenie.com/how-to-estimate-renovation-cost).

---

## Repository Files

| File | Rows | Description |
| :--- | :---: | :--- |
| [`data/us_renovation_unit_costs_2026.csv`](./data/us_renovation_unit_costs_2026.csv) | 21 | National `1.00x` baseline unit costs across Cosmetic (`$`), Mid-Range (`$$`), and Upscale/Gut (`$$$`) tiers, plus skilled labor %, equipment %, waste %, and bid spread offsets. |
| [`data/us_regional_cost_multipliers_2026.csv`](./data/us_regional_cost_multipliers_2026.csv) | 25 | US metro & regional 3-digit ZIP prefix bands with separate skilled labor multipliers, material delivery multipliers, hourly trade rates, and a standardized 2,000 sq ft whole-home remodel benchmark. |
| [`data/us_building_era_conditions_2026.csv`](./data/us_building_era_conditions_2026.csv) | 4 | Adjustment factors for `2000+`, `1975–1999`, `Pre-1975`, and `New Build / Unfinished Space` project conditions. |
| [`examples/estimate_remodel.py`](./examples/estimate_remodel.py) | — | Zero-dependency Python 3 reference script demonstrating itemized regional remodel estimation from the CSV datasets. |

---

## 2026 US National Unit-Cost Benchmarks (`1.00x` Baseline)

| Category | Unit | Cosmetic (`$`) | Mid-Range (`$$`) | Upscale / Gut (`$$$`) | Labor Share | Interactive Calculator |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Kitchen Remodel** | sq ft | \$75/sf | \$195/sf | \$360/sf | 43%–51% | [Kitchen Calculator](https://homecostgenie.com/kitchen-remodel-cost-calculator) |
| **Full / Primary Bathroom** | bath | \$6,800/ea | \$16,500/ea | \$34,000/ea | 49%–57% | [Bathroom Calculator](https://homecostgenie.com/bathroom-remodel-cost-calculator) |
| **Half Bath / Powder Room** | room | \$2,800/ea | \$5,800/ea | \$11,500/ea | 47%–55% | [Bathroom Calculator](https://homecostgenie.com/bathroom-remodel-cost-calculator) |
| **Living, Dining & Bedrooms** | sq ft | \$12/sf | \$24/sf | \$56/sf | 49%–55% | [Whole-House Remodel](https://homecostgenie.com/cost-to-remodel-a-house) |
| **Laundry & Mudroom** | room | \$2,400/ea | \$6,200/ea | \$13,500/ea | 49%–55% | [Whole-House Remodel](https://homecostgenie.com/cost-to-remodel-a-house) |
| **Basement Finishing** | sq ft | \$28/sf | \$58/sf | \$98/sf | 48%–56% | [Whole-House Remodel](https://homecostgenie.com/cost-to-remodel-a-house) |
| **Flooring Installation** | sq ft | \$5.50/sf | \$10.50/sf | \$18.00/sf | 41%–46% | [Flooring Calculator](https://homecostgenie.com/flooring-cost-calculator) |
| **Interior Paint & Drywall** | home sf | \$3.20/sf | \$5.40/sf | \$8.80/sf | 68%–74% | [Cost Per Sq Ft Tool](https://homecostgenie.com/home-renovation-cost-per-square-foot) |
| **Windows & Exterior Doors** | opening | \$620/ea | \$980/ea | \$1,850/ea | 39%–45% | [Window Calculator](https://homecostgenie.com/window-replacement-cost-calculator) |
| **Roofing & Gutters** | roof sf | \$4.80/sf | \$6.90/sf | \$13.50/sf | 50%–53% | [Roof Calculator](https://homecostgenie.com/roof-replacement-cost-calculator) |
| **Siding & Exterior Paint** | wall sf | \$3.60/sf | \$9.80/sf | \$16.50/sf | 47%–62% | [Siding Calculator](https://homecostgenie.com/siding-cost-calculator) |
| **Load-Bearing Beam / Structural** | project | \$2,600/ea | \$7,400/ea | \$18,500/ea | 57%–64% | [Whole-House Remodel](https://homecostgenie.com/cost-to-remodel-a-house) |
| **200A Electrical Panel & Rewire** | panel | \$2,600 | \$4,400 | \$7,800 | 66%–70% | [Electrical Panel Tool](https://homecostgenie.com/electrical-panel-upgrade-cost-calculator) |
| **Plumbing & Water Heater** | home sf | \$1.80/sf | \$4.90/sf | \$9.60/sf | 62%–64% | [Whole-House Remodel](https://homecostgenie.com/cost-to-remodel-a-house) |
| **HVAC & Attic Insulation** | home sf | \$2.40/sf | \$5.80/sf | \$10.80/sf | 48%–52% | [Whole-House Remodel](https://homecostgenie.com/cost-to-remodel-a-house) |
| **Garage / Epoxy / ADU Prep** | garage sf | \$11/sf | \$26/sf | \$125/sf | 43%–53% | [Home Addition Tool](https://homecostgenie.com/home-addition-cost-calculator) |
| **Lawn, Sod & Sprinklers** | yard sf | \$2.60/sf | \$5.20/sf | \$10.50/sf | 49%–52% | [Cost Per Sq Ft Tool](https://homecostgenie.com/home-renovation-cost-per-square-foot) |
| **Privacy Fence (Wood / Vinyl)** | linear ft | \$24/lf | \$42/lf | \$68/lf | 44%–50% | [Fence Calculator](https://homecostgenie.com/fence-cost-calculator) |
| **Deck, Porch & Stamped Patio** | sq ft | \$28/sf | \$58/sf | \$95/sf | 47%–52% | [Deck Calculator](https://homecostgenie.com/deck-cost-calculator) |
| **Home Addition (Suite / 2nd Story)** | sq ft | \$165/sf | \$245/sf | \$340/sf | 50%–56% | [Home Addition Tool](https://homecostgenie.com/home-addition-cost-calculator) |
| **Swimming Pool** | pool | \$13,500 | \$52,000 | \$88,000 | 45%–52% | [Main Worksheet](https://homecostgenie.com/) |

---

## Regional Cost Spread Highlights (2,000 Sq Ft Mid-Range Remodel)

| Market Tier | Representative US Metro (`ZIP3`) | Skilled Labor Factor | Material Factor | Blended Multiplier | 2,000 Sq Ft Mid-Range Benchmark |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **High-Cost Coastal** | San Francisco Bay Area, CA (`940–951`) | `1.52x` | `1.14x` | **`1.38x`** | **\$186,768** |
| **High-Cost Coastal** | New York City / Northern NJ (`100–119`) | `1.50x` | `1.13x` | **`1.37x`** | **\$185,415** |
| **Upper-Cost Metro** | Seattle / Bellevue, WA (`980–984`) | `1.34x` | `1.09x` | **`1.25x`** | **\$169,175** |
| **National Baseline** | US National Reference (`1.00x`) | `1.00x` | `1.00x` | **`1.00x`** | **\$135,339** |
| **Sunbelt Metro** | Austin / Dallas-Fort Worth, TX (`750–787`) | `0.96x–0.97x` | `0.98x–0.99x` | **`0.97x–0.98x`** | **\$131,279 – \$132,632** |
| **Heartland Regional** | Midwest Secondary Cities (`465–639`) | `0.86x` | `0.95x` | **`0.89x`** | **\$120,452** |

> For instant **5-digit US ZIP code** localization across all 41,000+ US postal zones with PDF/CSV takeoff export, use the browser calculator at **[HomeCostGenie.com](https://homecostgenie.com/)**.

---

## Quick Start (Python)

Run the zero-dependency example estimator directly with Python 3:

```bash
python examples/estimate_remodel.py
```

---

## Included vs. Excluded Scope Boundaries

- **Included in Baseline Unit Costs:** Standard material quantities + `8%` cut/waste allowance, local skilled installation labor, jobsite equipment & consumables, existing finish tear-out (for `2000+`, `1975–1999`, and `Pre-1975` modes), municipal permit & dumpster allowance.
- **Excluded (Must Be Priced Separately):** Hazardous material abatement (asbestos, lead paint, mold remediation), stamped structural/architectural engineering blueprints, temporary off-site housing, and specialty imported luxury fixtures.

---

## Citation & License

Released under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](./LICENSE)**. You are welcome to use these CSV benchmarks in articles, research notebooks, real estate apps, and LLM RAG pipelines with attribution to **HomeCostGenie**:

```bibtex
@dataset{homecostgenie_2026_benchmarks,
  author    = {{HomeCostGenie Cost Research Team}},
  title     = {2026 US Home Renovation & Remodel Unit-Cost Benchmarks},
  year      = {2026},
  url       = {https://homecostgenie.com/methodology},
  publisher = {HomeCostGenie}
}
```
