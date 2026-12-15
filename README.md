# Turning Returning Visitors into Buyers

**A 12-month marketing analytics plan for the Google Merchandise Store**

![Python](https://img.shields.io/badge/Python-3.x-blue)
![pandas](https://img.shields.io/badge/pandas-data%20analysis-150458)
![scikit-learn](https://img.shields.io/badge/scikit--learn-k--means-F7931E)
![statsmodels](https://img.shields.io/badge/statsmodels-power%20analysis-4C72B0)
![Status](https://img.shields.io/badge/status-in%20progress-orange)

Marketing Analytics capstone · MSc Data Science · University of Europe for Applied Sciences, Potsdam
Section 90 · Team 2

---

## Summary

Returning visitors make up **27.5% of visits** to the Google Merchandise Store but bring **66.4% of revenue**, and **63% of all purchases** happen on a return visit. Yet **93% of visitors who come back never buy**.

This project analyses who these never-bought returners are, where they drop out of the funnel, and how the store could convert them. The result is a targeting, budget and experimentation plan built on GA4 web data.

## Key findings

| | Finding |
|---|---|
| 🎯 **Focus metric** | Never-bought returning visits convert at **2.82%**, below the 3.1% for all returning visits, so we track this group separately |
| 🔻 **Biggest leak** | Of **48,422** never-bought returners, 25.8% view a product but only 7.2% add to cart. **View → cart is the largest drop** |
| 🔥 **Warmest segment** | **3,480 "nearly buyers"** added to cart or started checkout on a return visit, then left (median: 3 return visits) |
| 💰 **Budget** | Built bottom-up from reach-adjusted cost assumptions (only ~50-58% of each segment is reachable by consent/opt-in): **~$615/month**, 82.6% to checkout abandoners |
| ⚖️ **Main risk** | Checkout abandoners break even at a **5.13%** recovery rate vs **15%** assumed, the smallest safety margin (2.9×) |
| 🧪 **First test** | Retarget half of the cart and checkout abandoners and hold back the other half as a control: **1,724 people per arm** (~5.5 months) for the standard MDE test, or **318 people per arm** (~1 month) testing directly against break-even |

![Funnel of never-bought returners](capstone_data/outputs/figures/fig_checkin_funnel.png)

## What's in the analysis

1. **Data quality and cleaning:** a decision log covering 21 data issues (unknown channels, $0-revenue purchases, a tracking gap in late January, scrambled device data)
2. **North-star metric:** conversion of never-bought returning visits, with seasonality-adjusted monthly targets
3. **Funnel deep dive:** a cumulative funnel counted in **people across visits**, not single sessions
4. **Time to purchase:** days and visits to the first purchase, plus conversion by weekday
5. **Segmentation:** RFM and k-means (k = 4) on buyers, plus funnel-depth segments of never-bought returners, each with size and value
6. **Channels and budget:** each channel's job in the funnel, a bottom-up cost model, break-even and ROI scenarios
7. **Experiments:** 3–5 A/B tests, each with a hypothesis, control group, owner and statsmodels sample-size calculation
8. **Data protection:** GDPR and TDDDG consent requirements for each planned action

Every number is computed in code, re-checked by automated figure checks on each run, and cross-checked against the report and dashboard by `scripts/check_numbers.py`.

## Repository structure

```
├── Capstone_Final_Notebook.ipynb    # main analysis notebook
├── proposal/                        # Session 5 proposal notebook
├── capstone_data/outputs/
│   ├── figures/                     # all charts (PNG)
│   └── tables/                      # result tables, incl. report_numbers.csv
├── app.py                           # dashboard entry point (streamlit run app.py)
├── src/dashboard/                   # dashboard package: config, styles, data, charts, components
│   └── tabs/                        # one module per dashboard tab
├── tests/                           # unit tests for the dashboard's chart builders and data helpers
├── scripts/check_numbers.py         # consistency check: every key figure vs. the output tables
└── report/                          # final report and slide deck (local only, not committed)
```

## Dashboard

A live Streamlit dashboard built on the notebook's aggregate output tables: **https://capstone-returning-visitors.streamlit.app/**

```bash
pip install -r requirements.txt
streamlit run app.py
```

To run the dashboard's test suite:

```bash
pip install -r requirements-dev.txt
pytest
```

## How to run

The raw data is **not included** in this repository (see *Data* below).

**Google Colab**
1. Place a `capstone_data/` folder containing `sessions.csv`, `customers.csv`, `products.csv` and `pages.csv` in the root of your Google Drive.
2. Open `Capstone_Final_Notebook.ipynb` in Colab and choose **Runtime → Run all**.

**Locally**
1. Place `capstone_data/` next to the notebook.
2. `pip install pandas numpy matplotlib scikit-learn statsmodels`
3. Run all cells from top to bottom.

The notebook regenerates every figure and table in `capstone_data/outputs/`.

## Data

Google Analytics 4 sample dataset for the Google Merchandise Store (Google, BigQuery public datasets: `ga4_obfuscated_sample_ecommerce`), 1 Nov 2020 – 31 Jan 2021. The extract used here was provided as a course data pack and is **not redistributed** in this repository.

**Limitations:** three months only (including Black Friday and Christmas), first-touch channels only, no cost or margin data, and obfuscated values in some fields. All cost, margin and uplift figures are clearly labelled **team assumptions**.

## Team

| Member | Role |
|---|---|
| Yash David Bedekar | Data lead and coordination; time-to-purchase analysis |
| Abhinav Reddy Tirumala | Segmentation and targeting (RFM, k-means) |
| Bhavishya Gottipati | Funnel and customer journey |
| Anshu Kumar Gatla | Channels, budget and ROI |
| Pankaj Kailash Kumawat | Measurement, experiments and data protection |

## Disclaimer

This is a **student project** built on Google's public sample data. It is **not affiliated with, endorsed by or commissioned by Google**.
