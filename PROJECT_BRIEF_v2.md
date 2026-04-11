# Project Brief v2 (LOCKED): Thirsty Compute Atlas

**This version supersedes PROJECT_BRIEF.md. Do not relitigate the scope tomorrow.**

## Working title

*The Geography of Thirsty Compute: A Reproducible State-Level Estimate of the Water Footprint of US Data Centers*

## One-sentence pitch

A high school student built the first open, reproducible pipeline that combines public data center locations with published water-intensity coefficients to produce state-level estimates of US data center water consumption, and released all the code and data on GitHub.

## The contribution is the pipeline, not the numbers

This is the single most important framing decision. We cannot *measure* how much water any specific data center uses. Nobody publishes that. What we can do, and what every published paper in this field (including Ren et al. 2023 and Siddik et al. 2021) does, is apply published water-intensity coefficients to known facility sizes and locations to produce estimates with clearly stated uncertainty ranges.

The novel contribution of this paper is therefore:

1. A reproducible pipeline that anyone can re-run with updated coefficients as new data emerges
2. A state-level breakdown of scope-1 and scope-2 water consumption based entirely on public data
3. An explicit sensitivity analysis showing how the estimates change under different coefficient assumptions
4. A public GitHub repo with all code, data, and documentation

The GitHub repo is the main artifact. The paper documents the method and reports the numbers.

## Research questions

1. What is the estimated total water consumption of US data centers, broken into scope-1 (on-site cooling) and scope-2 (grid-embedded)?
2. How is that water consumption distributed across states?
3. Which states bear a disproportionate burden relative to their population or available water resources?
4. How sensitive are these estimates to the key assumptions (power density, WUE, grid water intensity)?

## Scope is water only

We are not doing carbon. We are not doing electricity as a standalone headline finding. We will mention both in the discussion as context, but the primary analysis is water. This keeps the paper tight and matches the original intent.

## Methodology outline (for tomorrow)

**Step 1: Estimate electricity consumption per facility.**
For each of the 1,374 data centers with known square footage, apply a power density coefficient (W/sqft) to estimate continuous IT power draw. We will use a published range (likely 100-250 W/sqft based on industry-standard values) and report results at the midpoint plus a sensitivity analysis at the endpoints. Multiply by 8,760 hours/year to get annual kWh.

**Step 2: Estimate scope-1 on-site water (cooling).**
Apply a Water Usage Effectiveness (WUE) coefficient in liters per kWh. WUE varies dramatically by climate zone (and is what the Ren paper famously analyzed). We will use published climate-zone-specific WUE values and assign each facility based on its state.

**Step 3: Estimate scope-2 grid-embedded water.**
Apply an Energy Water Intensity Factor (EWIF) in liters per kWh, based on the state's electricity generation mix. EWIF values vary enormously by state because of differences in fossil vs renewable vs nuclear mix and cooling technology at power plants. These values are published by USGS, NREL, and academic papers, notably Siddik et al. 2021.

**Step 4: Aggregate by state.**
Sum scope-1 and scope-2 water for each state, produce a ranking, identify the top-impact states.

**Step 5: Sensitivity analysis.**
Rerun the whole pipeline with low, mid, and high values of each coefficient. Report the range. Show which assumption dominates the uncertainty.

## Datasets needed tomorrow

| Dataset | Source | Status |
|---|---|---|
| US data center locations + sqft | IM3 Atlas | ✓ Already have (1,474 facilities, 1,374 with sqft) |
| Power density coefficient (W/sqft) | Published literature (Shehabi 2016, 2024 LBNL reports) | Need to find citable source |
| WUE by climate zone or state | Ren et al. 2023, The Green Grid | Need to extract coefficients |
| Energy Water Intensity Factor (EWIF) by state | Siddik et al. 2021 supplementary, USGS water-for-energy | Need to find downloadable table |

## Datasets being dropped

- CDC Social Vulnerability Index (SVI). Explored tonight, not useful for a water-consumption paper. Keep the CSV in data/ as an unused backup. Do not reference it in the paper.

## Findings from tonight's exploration

We ran a join of IM3 data centers to CDC SVI and found that host counties have essentially identical overall vulnerability to the US average (0.484 vs 0.500), are economically *less* vulnerable (poverty 16.3% vs 24.0%), but score +0.283 higher on racial/ethnic minority composition (44.7% vs 25.3%). This is a real finding but it is not the paper we are writing. It may belong in a single paragraph of the discussion section as context for "environmental equity is complicated" or it may be cut entirely. Decide tomorrow after the main analysis is done.

## Planned figures

1. **Map**: US map showing data center locations, point size by estimated annual water consumption
2. **Stacked bar chart**: Top 15 states ranked by total estimated water consumption, stacked by scope-1 vs scope-2
3. **Sensitivity plot**: Tornado diagram or similar showing how the national total changes as each coefficient varies across its plausible range
4. **Scope breakdown**: Pie or donut chart showing scope-1 vs scope-2 share of total
5. **Per-capita burden**: State-level bar showing liters per resident per year
6. **Stretch**: Map or scatter showing water consumption vs state water stress (if we get water stress data in time)

## Headline numbers to hunt for

- "We estimate US data centers consume approximately X billion liters of water annually, of which Y% is scope-1 cooling and Z% is scope-2 grid-embedded."
- "State A bears approximately N times the national per-capita burden."
- "Under high-estimate assumptions, the range is W to V billion liters, a factor of M spread."

We do not pre-decide which one leads. We compute, then pick the strongest defensible finding.

## Tomorrow's schedule (revised 8-hour day)

- **Hour 1**: Setup. Load the IM3 data again. Find and download the coefficient sources (power density, WUE, EWIF).
- **Hour 2**: Code the pipeline. Write functions for each step, test on a handful of facilities, then run the full pipeline.
- **Hour 3**: Run the sensitivity analysis. Generate all figures.
- **Hours 4-6**: Draft the paper section by section: Methods → Results → Discussion → Introduction → Conclusion → Abstract.
- **Hour 7**: Pull the 40-60 references, build the .bib file.
- **Hour 8**: Polish, push to GitHub, upload to Overleaf, ship.

## Files currently in the repo

- `data/im3_data_centers_us.csv` - 1,474 data centers, ready to load
- `data/cdc_svi_2022_county_slim.csv` - keep as unused backup, not referenced in paper
- `code/00_load_data.py` - sanity check script, confirmed working
- `PROJECT_BRIEF.md` - v1 (superseded)
- `PROJECT_BRIEF_v2.md` - this file (current)

## Rules for tomorrow

1. Do not change the scope. It is water only.
2. Do not add new datasets beyond the four listed above unless one of them turns out to be unavailable.
3. Do not start drafting prose until the data analysis is complete and the figures are done.
4. Estimation is the method. Own it in the Methods section, do not hide it.
5. The GitHub repo is the main artifact. Every figure and number in the paper must come from code in the repo.
