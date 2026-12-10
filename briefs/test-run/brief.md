# Test run: avoided emissions change

Practice brief (fictional data). Status: draft, open questions at the end.

## 1. Wireframe or sketch
- ![KPI overview sketch](wireframe.png)
- Fixed: page title "Portfolio NP", section "Avoided Emissions", reporting period select, headline KPI (actual avoided emissions in tCO2e) with change vs estimate.
- Open: whether a separate "estimated" KPI card is needed (feels redundant), and where the asset list and explanation of the change sit.

## 2. Problem
A Sustainability Analyst at an investment company needs to understand the causes of estimated avoided emissions changes in their portfolio, because it's hard to interpret from thousands of data points.

Total portfolio avoided emissions are up 20% between two reporting periods. The rise could come from company performance, changes in holdings, new company disclosures or revised calculation methods.

## 3. User
- **Primary:** Alex, Sustainability Analyst, preparing a fund's annual impact report against a deadline.
- **Secondary:** Portfolio Manager, who asks "What changed, and what can we confidently say to clients?" and must not be blindsided.

## 4. Job to be done
When avoided emissions change sharply between reporting periods, I want to see which assets and causes drove it and how solid the evidence is, so I can write a supportable explanation in the impact report.

## 5. Key screen or flow
1. Trigger: year-end report deadline.
2. Review: portfolio KPI overview for the selected reporting period.
3. Analyse: triage the assets and activities with the biggest impact (e.g. top 5 contributors).
4. Understand: open an asset to see why it changed, with source, reported vs modelled, and calculation notes.
5. Export: download a CSV or summary for the report.

## 6. States to show
- [ ] Default, with realistic data
- [ ] Empty (no data yet)
- [ ] Loading (skeleton)
- [ ] Error or missing values (historical gaps)
- [ ] Success or confirmation (export)
- [ ] Other: low confidence (modelled estimate, no company disclosure)

## 7. Data
- **File:** `data/avoided-emissions.csv` (200 fictional assets × 2 periods)
- **What one row is:** one asset in one reporting period (2023–2024 or 2024–2025), with estimated and actual avoided emissions.
- **Columns (proposed):**

| Column | Type | Drives which part of the UI |
| --- | --- | --- |
| Asset name | text | Table, contributor list |
| Business activity | category | Filter, group-by "top activities" |
| Valuation ($), both periods | number | Table, holding-change driver |
| Avoided emissions (tCO2e), both periods | number | KPI total, contribution to change |
| Estimated avoided emissions (tCO2e) | number | KPI "vs estimated" |
| Data source (reported / modelled) | category | Badge, confidence |
| Change reason | category | Grouping of the change (performance, holding change, new disclosure, method change) |

- **Numbers on screen:** total avoided emissions = sum per period; change % = (current − previous) ÷ previous; contribution per asset = its change ÷ total change.

## 8. Out of scope
Scientific calculations, a production backend, more than one portfolio, metric or pair of reporting periods.

## Open questions
See the project thread.
