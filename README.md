# Supply Chain Operations Analysis - Delivery Performance, 2015-2017

An Excel dashboard project built on a real, published supply chain order dataset: **180,519 order
lines** covering **65,752 orders** from **2015-01-01 to 2018-01-31**, published as the
DataCo Smart Supply Chain dataset on Mendeley Data.

The workbook asks the question an operations team actually argues about: we promise a delivery window on
every order, so how often do we miss it, where does the miss concentrate, and how much revenue is sitting
on the wrong side of the promise?

## Screenshots

![Dashboard](screenshots/01_dashboard_full.png)
![KPI tiles](screenshots/02_kpi_tiles.png)

| | |
|---|---|
| ![Late rate by shipping mode](screenshots/03_late_rate_by_shipping_mode.png) | ![Delivery outcome mix](screenshots/04_delivery_outcome_mix.png) |
| ![Days early or late](screenshots/05_days_early_or_late.png) | ![Monthly sales](screenshots/06_monthly_sales.png) |
| ![Sales on late lines by region](screenshots/07_sales_on_late_lines_by_region.png) | ![Pivot summary](screenshots/08_pivot_summary.png) |

The raw DataCo file is not committed here (91 MB). `data/raw/` is git-ignored; download it from the
Mendeley DOI in section 2 and the cleaning script rebuilds everything from it.

---

## 1. Business questions

| # | Question | Where it is answered |
|---|----------|----------------------|
| 1 | How often do we miss the promised delivery window? | KPI tiles; Pivot block 3; dashboard chart 2 |
| 2 | Is lateness driven by the shipping mode, the market, the product or the customer type? | Pivot blocks 1, 2, 6, 8, 9; dashboard charts 1 and 6 |
| 3 | How late are we when we are late - is it a one-day slip or a long tail? | Pivot block 4; dashboard chart 3 |
| 4 | How much revenue sits on late lines, and does lateness cost margin? | Pivot blocks 3, 6, 7; dashboard chart 5 |
| 5 | How do volume and sales move across the three years? | Pivot block 5; dashboard chart 4 |

## 2. Data source and licence

| Item | Detail |
|------|--------|
| Dataset | DataCo Smart Supply Chain for Big Data Analysis |
| Author / publisher | Fabian Constante, Instituto Politecnico de Leiria - published on Mendeley Data |
| DOI | 10.17632/8gx2fvg2k6.5 (version 5) |
| Landing page | https://data.mendeley.com/datasets/8gx2fvg2k6/5 |
| Licence | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| Records | 180,519 order lines, 53 columns |
| Reference period | 2015-01-01 to 2018-01-31 (37 calendar months) |
| Raw file size | 95,729,629 bytes (91.3 MB) |
| SHA-256 of the raw file | `994b3c8d24049cc46bf20e8161fedece9a9b95376cc0dc929921d76cf6b9bc0d` |

**How the file was obtained, and why that is verifiable.** Mendeley's file host answers automated
downloads with a browser challenge, so the copy used here came from the public GitHub mirror
`McGill-MMA-EnterpriseAnalytics/DataCo_Supply_Chain` (path `data/raw/DataCoSupplyChainDataset.csv`).
The mirror stores the same file with Unix line endings; Mendeley records the file with CRLF endings
(95,910,149 bytes, SHA-256 `fa6d022ed437155e1a2f0378710602848703c8a7f203f7ff5d77805bf8480aa6`).
Converting the mirror file's line endings back to CRLF reproduces that hash exactly, which confirms the
data is the published file, byte for byte. That check is the reason this project can cite a DOI and a
hash instead of just "downloaded from the internet".

**What the dataset is, honestly.** It is a published, anonymised extract of order and shipping records
(provisioning, production, sales, commercial distribution) that the publisher describes as supply chain
data from the company DataCo Global. It is not a live company feed, and it carries no supplier master,
no stock-level table and no freight-cost field - see Limitations.

## 3. Dataset at a glance

- 180,519 order lines, 65,752 orders, 20,652 customer ids.
- 98,977 lines late (54.8%), 32,196 exactly on time
  (17.8%), 41,592 early (23.0%),
  7,754 cancelled (4.3%).
- $36,784,735.01 of sales and $3,966,902.97 of profit (10.8% margin).

## 4. Cleaning steps

Every step is recorded in the `Cleaning_Log` sheet and in `data/cleaned/cleaning_log.csv`:

1. **Loaded** the raw CSV (180,519 rows x 53 columns). No rows were dropped.
2. **Parsed the two timestamps** (`order date (DateOrders)`, `shipping date (DateOrders)`) into date,
   year, month key, month name, weekday and hour.
3. **Trimmed** the ten text dimensions (market, region, country, segment, department, category,
   shipping mode, order status, payment type, delivery status) so grouping keys match exactly.
4. **Derived** `delay_days = days_actual - days_scheduled`, plus `late`, `on_time`, `advance` and
   `cancelled` flags from `Delivery Status`.
5. **Derived** `profit_margin = profit / sales` per order line.
6. **Kept negative-profit lines** (33,784 lines, 18.7%). They are real
   loss-making orders, not data errors, and they matter for the margin analysis.
7. **Removed personal and unusable columns**: customer email, customer password, first and last name,
   street, zip codes, cities and states, latitude and longitude, product image, and product description
   (empty in every row).
8. **Output** 31 analysis columns to `data/cleaned/supply_chain_orders.csv`.

## 5. KPI definitions

| KPI | Definition | Value |
|-----|------------|-------|
| Order lines analysed | Rows in the cleaned file | 180,519 |
| Late delivery rate | Lines with `late = 1` / all lines | 54.8% |
| Delivered exactly on time | Lines with `on_time = 1` / all lines | 17.8% |
| Arrived early | Lines with `advance = 1` / all lines | 23.0% |
| Cancelled | Lines with `cancelled = 1` / all lines | 4.3% |
| Median lateness when late | Median `delay_days` over late lines | 1 day |
| Sales on late lines | Sum of `sales` over late lines | $20,126,395.27 (54.7% of sales) |
| Gross margin | Sum of profit / sum of sales | 10.8% |

"Late" follows the source file's own rule and is verified in the data: every non-cancelled line with
`delay_days >= 1` carries `Delivery Status = Late delivery`, every line with `delay_days = 0` is
`Shipping on time`, and every line with `delay_days <= -1` is `Advance shipping`.

## 6. Pivot logic

`Pivot_Summary` holds nine labelled blocks, each stating its row, column and value fields:

| Block | Rows | Columns | Values |
|-------|------|---------|--------|
| 1 | shipping_mode | delivery_status | count of order_line_id |
| 2 | shipping_mode | - | lines; share; late; late rate; avg scheduled days; avg actual days; margin |
| 3 | delivery_status | - | lines; share; sales; margin |
| 4 | delay_days (delivered only) | - | lines; share; cumulative share |
| 5 | order_month | - | orders; lines; sales; late rate; comparable flag |
| 6 | market | - | lines; late rate; sales; sales on late lines; late share of sales; margin |
| 7 | order_region | - | lines; late rate; sales; sales on late lines |
| 8 | department | - | lines; share of sales; sales; profit; margin; late rate |
| 9 | customer_segment | - | lines; share of lines; late rate; sales; margin |

Every dashboard chart reads a block directly, so the tables and the charts cannot drift apart.

## 7. Findings

**1. The delivery promise is missed more often than it is met.** Of 180,519 order lines,
98,977 (54.8%) arrived after the scheduled window, 32,196
(17.8%) landed exactly on time, 41,592 (23.0%) arrived
early and 7,754 (4.3%) were cancelled. Only about one line in six
hits the promise exactly.

**2. Lateness is set by the shipping mode, not by geography, product or customer type.** Late rates by
mode run from 38.1% (Standard Class) to
95.3% (First Class), with Second Class at
76.6% and Same Day at 45.7%. Every market
sits inside a 54.4-55.2%
band, every customer segment inside
54.7-55.1%, and every
department inside 54.4-58.9%.
The mode's promised window is the variable that moves: First Class promises
1 day and actually takes 2,
while Standard Class promises 4 and averages
4.00.

**3. Half the revenue sits on late lines, but lateness is not yet a margin problem.**
$20,126,395.27 of the $36,784,735.01 booked (54.7%) is on late
lines. Gross margin is 10.6% on late lines against
11.1% on on-time lines and 10.8% overall - a gap small enough to
read as noise. Late delivery is currently a service failure, not a profitability one.

**4. The lateness tail is short: most late lines are one day late.** Of the 172,765
delivered lines, 33.5% are exactly one day late and 15.9% are two days late, so 92.2% of
delivered lines are on time or at most two days late. Only 3.9% are three days late and 3.9%
four days late. The problem is volume, not extreme outliers, which means a
one-day fix would remove most of the exposure.

**5. The expedited modes carry 40.3% of the lines and the worst reliability.** Second
Class, First Class and Same Day together are 72,767 lines (40.3%) against
107,752 for Standard Class (59.7% of
lines, 59.9% of sales). The cheapest, slowest mode is also the most
reliable one, and the premium modes are sold on a promise the operation does not keep. On top of that,
33,784 lines (18.7%) lose money outright.

## 8. Limitations

- **No supplier, inventory or freight-cost fields.** The file has no supplier master, no stock levels,
  no per-supplier lead times and no shipping cost. Supplier scorecards, inventory cover and cost-to-serve
  cannot be built from it. The lead-time measure is the scheduled-versus-actual shipping days pair.
- **Mode and promise are the same variable.** Scheduled shipping days are constant within each mode
  (4, 2, 1 and 0 days), so "the promise is too tight" and "the mode is wrong" cannot be separated in
  this data.
- **Delivery status is derived from delay days.** The two are not independent evidence; the analysis
  treats status as a convenient label for the same fact.
- **The file changes structure in October 2017.** From that month there is roughly one order line per
  order (2,255 lines against about 5,300 a month before), and November 2017 to January 2018 show sales
  falling to $331,650 in the final month. The trend chart is therefore cut at
  September 2017 and the comparable flag is shown in block 5.
- **No SLA, penalty or customer-complaint fields**, so the commercial consequence of a late delivery
  cannot be measured beyond the sales and margin figures shown.
- **One dataset, one company.** Nothing here generalises to another operation without re-running the
  analysis on its own data.

## 9. Next steps

1. Join a supplier master and a purchase-order table to build supplier-level lead-time and on-time
   scorecards, which this file cannot support.
2. Fit a logistic model of `late` on mode, region, month and order value to test how much of the
   variance mode alone explains.
3. Re-cut the promise by mode: simulate the late rate if First Class were quoted two days instead of
   one, using the actual-days distribution already in the file.
4. Add freight cost per mode to turn the service failure into a cost figure.
5. Replace the October 2017 - January 2018 tail with a clean extract before using the trend for
   forecasting.

## 10. Files

```
supply-chain-operations-analysis/
  Supply_Chain_Operations_Dashboard.xlsx       26,123,279 bytes
  data/raw/                                not committed - 91 MB DataCo file, see section 2
  data/cleaned/supply_chain_orders.csv         cleaned dataset (180,519 x 31)
  data/cleaned/cleaning_log.csv                one row per transformation
  data/cleaned/metrics.json                    every KPI used by the workbook and this README
  scripts/01_prepare_supply_chain.py           cleaning + KPI computation
  scripts/02_build_workbook.py                 workbook build (xlsxwriter, native charts)
  scripts/03_screenshots.py                    PDF render + screenshot crops
  scripts/04_readme.py                         this file
  screenshots/                                 8 PNGs
```

## 11. How to reproduce

```bash
python3 scripts/01_prepare_supply_chain.py   # reads data/raw, writes data/cleaned + metrics.json
python3 scripts/02_build_workbook.py         # writes the .xlsx
python3 scripts/03_screenshots.py            # LibreOffice PDF render + PNG crops
python3 scripts/04_readme.py                 # rewrites this README from metrics.json
```

Workbook sheets: **Dashboard** (KPI tiles + 6 native Excel charts), **Pivot_Summary** (9 blocks with
their row/column/value fields stated), **Data** (180,519 rows x 31 columns,
filtered and frozen), **Cleaning_Log** (9 documented steps).
