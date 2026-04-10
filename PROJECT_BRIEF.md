# Project Brief: Thirsty Compute Atlas

**Locked working title:** *The Geography of Thirsty Compute: Mapping the Environmental and Equity Footprint of US AI Data Center Expansion*

**One-sentence pitch:** A high school student built the first public dataset joining US data center locations with community vulnerability indicators and used it to quantify how AI infrastructure expansion concentrates in historically marginalized communities.

---

## Scope

Original quantitative analysis paper, 10–15 pages, with code, figures, and a public GitHub repo. Target venue: Curieux or JEI (HS/undergrad research journal). Target source count: 40–60 references.

This is **not** a literature review. It is a real research paper built around real data and real findings.

## Research Questions

1. How are US data centers geographically distributed relative to community social vulnerability?
2. Do operators (hyperscalers vs colocation) differ in the vulnerability profiles of their host communities?
3. Is there a statistically significant relationship between data center concentration and community vulnerability indicators (poverty, minority percentage, overall SVI)?
4. How does this geographic pattern compare to a null model where data centers were sited proportional to population?

## Datasets Confirmed and Loaded

| Dataset | Source | Records | Status |
|---|---|---|---|
| US Data Center Locations | IM3 Open Source Data Center Atlas (PNNL, OSM-derived) | 1,474 unique data centers with lat/lon, county, operator, sqft | ✓ Saved to `im3_data_centers_us.csv` |
| County Social Vulnerability | CDC/ATSDR SVI 2022 | 3,144 counties with overall SVI percentile + 4 theme percentiles + raw indicators | ✓ Saved to `cdc_svi_2022_county_slim.csv` |

## Datasets To Find Tomorrow (Stretch)

| Dataset | Source | Use |
|---|---|---|
| WRI Aqueduct water stress | wri-public-data on GitHub or Zenodo mirror | Add water-stress overlay per county |
| EIA grid water/carbon intensity | Public mirror on GitHub or direct request | Add scope-2 footprint estimate |

If we cannot get these in 30 min tomorrow, **we ship the two-dataset paper.** It is still a complete, novel, defensible contribution.

## Planned Figures (the visual story)

1. **Figure 1**: Map of US showing all 1,474 data centers, point size = sqft, color = host county SVI percentile.
2. **Figure 2**: Histogram comparing the SVI distribution of data-center-hosting counties vs all US counties (with KS test or chi-square).
3. **Figure 3**: Bar chart of top 10 operators ranked by mean SVI of their host counties (do hyperscalers differ from colos?).
4. **Figure 4**: Scatter plot — county data center sqft vs county minority percentage, with regression line.
5. **Figure 5**: State-level table/heatmap showing data center count vs state-mean SVI.
6. **Figure 6 (stretch)**: If we get water stress data, a bivariate map (water stress × SVI) with data centers overlaid.

## Headline Number to Hunt For

The paper needs one big "X% / Y times" finding. Candidates:
- "X% of US data center capacity sits in counties at or above the Yth percentile of social vulnerability"
- "Data-center-hosting counties have a mean SVI percentile Z points higher / lower than US average"
- "Hyperscaler facilities are X times more likely to sit in high-vulnerability counties than colocation facilities"

We will not pre-decide which one. We compute all of them tomorrow morning and pick the strongest defensible finding.

## Tomorrow's Schedule (8-hour day)

- **Hour 1**: Setup. Pull repo locally, install deps, load the two CSVs, run a sanity-check notebook.
- **Hour 2**: Run the actual joins and stats. Find the headline number.
- **Hour 3**: Generate figures 1–5. Stretch attempt at Aqueduct/EIA data for figure 6.
- **Hours 4–6**: Draft the paper section by section in the order: Methods → Results → Discussion → Introduction → Conclusion → Abstract.
- **Hour 7**: Pull the remaining 30+ references, build the .bib file.
- **Hour 8**: Polish, push to GitHub, upload paper to Overleaf, ship.

## Files Already Prepared

- `im3_data_centers_us.csv` — 1,474 data centers, ready to load
- `cdc_svi_2022_county_slim.csv` — 3,144 counties with vulnerability indicators
- `PROJECT_BRIEF.md` — this file

## Tonight's Homework (Hri)

1. Create the GitHub repo: `thirsty-compute-atlas`, public, MIT license, README, Python .gitignore.
2. Confirm `python3 --version` and `pip install pandas geopandas matplotlib` work.
3. Reply with: repo URL, Python status, any errors.
