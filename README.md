# Forecasting the Next Breakout Exports

**DATS 6103 · Fall 2026**  
**Team:** Mak Trnka, Galileo Frank Perricone and Miguel Sanchez Zanella

> **Our question:** Among products outside their country's top 10% of exports by dollar value, can
> past trade records predict which ones will enter the top 10% the following year, better than
> simply watching the products ranked just below the cutoff?

An export-promotion agency or market-research team has limited time to review products. It can
watch the products that finished just below last year's cutoff, or let a model rank products by
their recent growth, export shares and category. We compare the two watchlists for the same review
effort.

The full analysis, with the code behind every number, is **[`Report_Notebook.ipynb`](Report_Notebook.ipynb)**.

---

## Results

On the test years, **2013–2016** (273,592 products, 4,044 of which entered the top 10%, 1.48%),
with each model's threshold chosen on the validation years:

| Watchlist | Products flagged | Entrants caught | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Majority class (always "no entry") | 0 | 0 | – | 0.000 | 0.000 |
| One below the cutoff (the rule) | 353 | 160 | 0.453 | 0.040 | 0.073 |
| Logistic regression, threshold 0.78 | 12,658 | 1,512 | 0.119 | 0.374 | 0.181 |
| Random forest, threshold 0.10 | 9,514 | 1,300 | 0.137 | 0.321 | 0.192 |
| Logistic regression, top pick in each country and year | 353 | 126 | 0.357 | 0.031 | 0.057 |
| Random forest, top pick in each country and year | 353 | 101 | 0.286 | 0.025 | 0.046 |

- **On F1, both models beat both baselines in every test year** (random forest 0.184–0.203,
  logistic regression 0.175–0.194, rule 0.057–0.085).
- **For a watchlist the same size as the rule's** (one product per country and year), **the rule
  catches more entrants** (160) than either model (126 and 101). A short watchlist should use the
  cutoff rule; a model pays off only for a broader screen of thousands of products a year.
- **Both models rely mostly on a product's current share of national export value.** Recent growth
  adds little.

Section 5 of the report sets out what these results do not support.

---

## How to run it

1. **Clone the repository.**
2. **Download the data.** The raw file is about 1.2 GB, too large for GitHub, so it is not in the
   repository. Download *Global Commodity Trade Statistics* from Kaggle (a free account is needed):
   <https://www.kaggle.com/datasets/unitednations/global-commodity-trade-statistics>. Unzip it and
   put `commodity_trade_statistics_data.csv` in the repository's top folder, next to
   `Report_Notebook.ipynb`. The notebook reads it from there and creates no other data files.
3. **Install the packages** (Python 3.11):
   ```
   python -m venv .venv
   .venv\Scripts\activate          # Windows; on macOS or Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
4. **Run `Report_Notebook.ipynb` from top to bottom** (Run All in Jupyter or VS Code). It takes
   about 10 minutes, mostly the random forest search. Every random step uses the seed 6103, so the
   results are the same on every run. To produce the HTML report in one step:
   ```
   jupyter nbconvert --to html --execute Report_Notebook.ipynb
   ```

`Report_Notebook.ipynb` is the only notebook needed. `Explore_simple.ipynb` is an earlier draft of
the exploration and cleaning, which the report notebook now contains.

---

## Data

- **Source:** United Nations, *Global Commodity Trade Statistics*, via Kaggle (link above). The CSV
  has one row per country, year, 6-digit HS product code and trade direction, with the value in US
  dollars, the weight and the quantity.
- **What we keep:** exports only (imports, re-imports and **re-exports are excluded**, because
  re-exports are goods made elsewhere); the years 2003–2016; and only the countries that report
  exports in every one of those years. National total rows and the catch-all code `9999AA` are set
  aside.
- **One modeling row** is one product outside its country's top 10% in one year (the feature year),
  labeled 1 if it is in the top 10% the following year and 0 if not. The "top 10%" is the
  highest-value 10% of a country's products that year. Outcomes that cannot be verified are left
  unlabeled.
- **Who is missing:** countries with gaps in their reporting; products without three consecutive
  prior years of exports (new or intermittent exports); trade that appears in national totals but
  not in any product row; and services, which the data does not cover.

## Design

- **Predictors (eight):** growth in each of the last three years, measured as a log ratio
  (log of this year's value over last year's) because percent growth reaches thousands of percent
  when the starting value is tiny; the product's share of national export value this year and last
  year; its share of national export weight this year and last year; and its HS chapter.
- **One design for both models.** Logistic regression and random forest use the same rows, the same
  eight predictors and the same chronological split by outcome year:
  **training 2007–2010, validation 2011–2012, test 2013–2016.** Preprocessing (median imputation of
  missing weight shares, plus scaling and one-hot encoding for the logistic regression) sits inside
  a scikit-learn pipeline, so it is fitted on training rows only.
- **Validation:** each model's classification threshold, and the random forest's settings, are
  chosen on the validation years. The test years are used once, for the final comparison.
- **Baselines:** the majority class (always predict "no entry"), and the one-below-cutoff rule
  (flag the product ranked just below the top-10% cutoff in each country and year).
- **Metric:** F1 for the entering class, with precision and recall, plus the number of entrants
  each watchlist catches when it has the same number of products as the rule's (one per country and
  year). Accuracy is not used to compare: so few products enter that predicting "no entry" for
  everything is almost always right.

## Repository contents

| File | What it is |
|---|---|
| `Report_Notebook.ipynb` | The report: question, data, exploration, cleaning, both models, results and limitations |
| `requirements.txt` | Python packages and versions used |
| `ORIGINAL_PROPOSAL.md` | The project proposal from November |
| `PROMPT_LOG.ipynb` | AI use disclosure |
