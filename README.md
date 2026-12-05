# Turning Returning Visitors into Buyers

Marketing Analytics capstone (Section 90, Team 2) &mdash; a 12-month plan to raise the
purchase conversion of **never-bought returning visitors** to the Google Merchandise Store,
built on the Google Analytics 4 sample dataset.

## Team and roles

| Member | Focus area |
|---|---|
| Yash David Bedekar | Data lead; time-to-purchase and weekday analysis |
| Abhinav Reddy Tirumala | RFM and k-means segments of returning visitors |
| Bhavishya Gottipati | Funnel drop-off, viewed-but-not-bought products, landing pages |
| Anshu Kumar Gatla | Channel roles in the funnel; budget split and ROI |
| Pankaj Kailash Kumawat | Measurement plan; A/B test roadmap; GDPR notes |

## Folder structure

```
Market_Analysis_90/
├── Capstone_Final_Notebook.ipynb   # the analysis notebook (run this)
├── capstone_data/                  # raw data pack + all generated outputs
│   ├── sessions.csv, customers.csv, products.csv, pages.csv
│   ├── README_data_dictionary.md
│   └── outputs/
│       ├── figures/                # chart PNGs
│       ├── tables/                 # analysis CSVs (incl. report_numbers.csv)
│       └── cleaned_data/           # cleaned sessions/customers/products
├── course_docs/                    # capstone brief and professor's feedback
├── proposal/                       # our original Session 5 proposal notebook
├── report/                         # final report materials (incl. AI disclosure)
├── slides/                         # presentation deck
└── archive/                        # notebooks/scripts not needed to run the analysis
```

## How to run

**Colab:** put the `capstone_data/` folder (sessions.csv, customers.csv, products.csv,
pages.csv, README_data_dictionary.md) in the root of your Google Drive, open
`Capstone_Final_Notebook.ipynb` in Colab, and choose **Runtime &rarr; Run all**. The
notebook mounts Drive automatically and reads from `/content/drive/MyDrive/capstone_data/`.

**Locally:** run Jupyter from this folder (`capstone_data/` must sit next to the
notebook, as it already does in this repo) and execute all cells top to bottom.

Either way, the notebook regenerates every figure and table under
`capstone_data/outputs/` and re-checks every reported number against the data on each run.

## Data source

Google Analytics 4 sample dataset for the Google Merchandise Store (Google, BigQuery
public datasets), covering 1 Nov 2020 &ndash; 31 Jan 2021. Used for teaching only.

**The data files in `capstone_data/` must stay within this course and must not be
published anywhere.**

## Deadlines

- Final report, slides, and notebook: **13 Jan 2027**
- Final presentation: **20 Jan 2027**
