<div align="center">

# What predicts successful Airbnb bookings?

### Evidence from Edinburgh and Istanbul

BU7154 Foundations of Business Analytics · MSc Business Analytics and AI for Management<br>
Trinity Business School, Trinity College Dublin · Group 04 · December 2026

<br>

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![statsmodels](https://img.shields.io/badge/statsmodels-0.15-4C72B0)
![R](https://img.shields.io/badge/R-MASS_cross--check-276DC3?logo=r&logoColor=white)
![Jupyter](https://img.shields.io/badge/notebooks-4_executed-F37626?logo=jupyter&logoColor=white)
![Data](https://img.shields.io/badge/data-Inside_Airbnb-FF5A5F?logo=airbnb&logoColor=white)

</div>

---

Booking records are private, so we follow Biswas et al. (2020) and Sengupta et al. (2021) and use the number of guest reviews as a proxy for bookings. We model it with count models for two cities that neither paper covered, with no sampling of listings, and test whether the published predictors still hold in 2026.

<p align="center">
  <img src="figures/report/fig5_model_a_irr.png" alt="Incidence rate ratios of the core predictors for Edinburgh and Istanbul" width="90%">
  <br>
  <sub>Model A on short-term listings: incidence rate ratios with 95% confidence intervals, standard errors clustered by host.</sub>
</p>

## At a glance

| | Edinburgh | Istanbul |
| :-- | --: | --: |
| Snapshot | 19 Sep 2026 | 25 Sep 2026 |
| Listings analysed (no sampling) | 6,342 | 27,232 |
| Never reviewed | 6.7% | 35.5% |
| Short-term listings without a review | 6.5% | 21.9% |
| Superhost listings: more reviews | +88% (IRR 1.88) | +83% (IRR 1.83) |
| Reviews in which the GenAI coder finds a problem | 40 of 300 | 64 of 300 |

## Key findings

1. **Two different markets.** One Edinburgh listing in fifteen has never been reviewed. In Istanbul it is more than a third, and a third of all listings ask for exactly 100 nights, the threshold of a Turkish law in force since 2024.
2. **The host-side predictors still hold.** Superhost status, years as a host, host size, amenities and price replicate in both cities: the published direction, and statistically significant. Capacity does not replicate.
3. **In Istanbul, the first review is the hurdle.** The same features go with a first review and with later volume, but Istanbul has far more short-term listings that are still waiting for their first guest review.
4. **Text adds little, except hidden complaints.** Most text measures add little once description length and the main features are controlled. GenAI coding, checked against two human coders per city (complaint kappa 1.00 and 0.90), finds problems in reviews that the VADER sentiment score calls positive.

> Everything here is an **association**, not a cause: reviews are only a proxy for bookings, and each city is a single snapshot.

## The core model

| Predictor | Edinburgh | Istanbul |
| :-- | --: | --: |
| Superhost (yes = 1) | 1.88 | 1.83 |
| Years as a host (per SD) | 2.20 | 1.78 |
| Host's listings, log (per SD) | 0.75 | 0.71 |
| Guests accommodated (per SD) | 0.94 (n.s.) | 1.00 (n.s.) |
| Amenities (per SD) | 1.27 | 1.79 |
| Entire home (yes = 1) | 1.41 | 1.87 |
| Nightly price, log (per SD) | 0.83 | 0.52 |

<sub>Incidence rate ratios from a Negative Binomial model on short-term listings (minimum stay under 30 nights: 6,275 listings in Edinburgh, 17,114 in Istanbul). Above 1 = more reviews. n.s. = not significant at the 5% level. Full tables: <a href="SUPPLEMENTARY.md">SUPPLEMENTARY.md</a> and <code>results/&lt;city&gt;/model_a_st_irr.csv</code>.</sub>

## Repository

```text
BU7154-Group-04-code
├── notebooks/
│   ├── Airbnb_Edinburgh.ipynb     City 1: the guided notebook, Cells 1-20, executed
│   ├── Airbnb_Istanbul.ipynb      City 2: the same notebook, with the translation step
│   ├── Airbnb_Comparison.ipynb    pooled model and replication of the two papers
│   └── Airbnb_GenAI.ipynb         GenAI text variables, human validation and tests
├── scripts/
│   ├── make_figures.py            draws the report figures (from results/ and data/)
│   └── r_crosscheck_model_a.R     re-estimates the main model in R
├── docs/benchmarks/               the two papers' published coefficients, for the replication
├── results/                       every table the report quotes (CSV and JSON)
│   ├── edinburgh/  istanbul/  comparison/  genai/  qa/
├── figures/report/                the report figures
├── figures/supplementary/         the first-look charts shown in SUPPLEMENTARY.md
├── SUPPLEMENTARY.md               the report's supplementary tables and figures (full model tables, checks)
└── requirements.txt               pinned Python packages
```

## Reproduce the analysis

**1. Set up Python 3.13**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**2. Download the data** from [Inside Airbnb](https://insideairbnb.com/get-the-data/) into `data/edinburgh/` and `data/istanbul/`:

| City | Snapshot | Files | SHA-256 (shortened) |
| :-- | :-- | :-- | :-- |
| Edinburgh | 19 Sep 2026 | [listings.csv.gz](https://data.insideairbnb.com/united-kingdom/scotland/edinburgh/2026-09-19/data/listings.csv.gz) · [reviews.csv.gz](https://data.insideairbnb.com/united-kingdom/scotland/edinburgh/2026-09-19/data/reviews.csv.gz) | `1a3faf60…8c3980` · `c4ca4b0a…317532` |
| Istanbul | 25 Sep 2026 | [listings.csv.gz](https://data.insideairbnb.com/turkey/marmara/istanbul/2026-09-25/data/listings.csv.gz) · [reviews.csv.gz](https://data.insideairbnb.com/turkey/marmara/istanbul/2026-09-25/data/reviews.csv.gz) | `31f2e042…8d21` · `e66d7b1f…efa3` |

**3. Run the notebooks in order.** Open `Airbnb_Edinburgh.ipynb` and run all cells, then do the same for `Airbnb_Istanbul.ipynb`: the Settings cell and the Parameters cell below it set the city and the snapshot date. Then run `Airbnb_Comparison.ipynb`. Each notebook prints the rows going in and out at every step and writes its tables to `results/`.

**4. Draw the figures and run the cross-check**

```bash
python scripts/make_figures.py
Rscript scripts/r_crosscheck_model_a.R
```

The GenAI notebook is included with its outputs. Its inputs (the coded samples, the translations and the human-coding sheets) contain review text, so they are not published here: without them, the Istanbul notebook skips its translation merge and the GenAI notebook cannot be re-run.

## Method in brief

| Step | What we did |
| :-- | :-- |
| **Data** | Every listing in both snapshots, with the reviews aggregated to one row per listing before a left join, so never-reviewed listings stay in. Reviewer names are dropped as soon as the reviews are loaded. |
| **Model choice** | Review counts are over-dispersed, so the Negative Binomial replaces the Poisson. A hurdle model separates getting a first review (logit) from the number of reviews after it (zero-truncated Negative Binomial). Standard errors are clustered by host. |
| **Replication** | Sign and significance compared with the published tables of the two papers, using each paper's own significance levels. |
| **Text** | VADER sentiment, description measures, a seeded sample of 2,000 translated Istanbul reviews, and GenAI-coded variables, each interpreted only if its agreement with the human coders reaches a kappa of 0.60. |
| **Rigour** | Research questions, hypotheses and decision rules were fixed before any model was run, deviations are reported beside the pre-registered models, robustness is reported as "holds in k of N checks", and the main model is re-estimated in R. |

## References

Biswas, B., Sengupta, P. and Chatterjee, D. (2020) 'Examining the determinants of the count of customer reviews in peer-to-peer home-sharing platforms using clustering and count regression techniques', *Decision Support Systems*, 135, 113324.

Sengupta, P., Biswas, B., Kumar, A., Shankar, R. and Gupta, S. (2021) 'Examining the predictors of successful Airbnb bookings with Hurdle models: evidence from Europe, Australia, USA and Asia-Pacific cities', *Journal of Business Research*, 137, pp. 538-554.

Inside Airbnb (2026) *Get the data*. Available at: https://insideairbnb.com/get-the-data/

---

<div align="center">
<sub>BU7154 Group 04 · Trinity Business School, Trinity College Dublin · 2026</sub>
</div>
