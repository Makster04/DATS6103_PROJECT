Absolutely. I'd reduce it to about half the length while keeping the specific examples, limitations, and costs.

## AI Disclosure

### What AI Was Used For

AI tools were used as supplementary assistance throughout the project, primarily for:

1. **Research and methodology:** Discussing the research question, potential predictors, feature engineering, and the suitability of Logistic Regression and Random Forest.
2. **Data preparation:** Troubleshooting Python and pandas workflows for cleaning, filtering, organizing, and analyzing international trade data. This included assistance understanding export growth, value shares, weight shares, and categorical variables.
3. **Model development:** Explaining preprocessing techniques such as median imputation, standardization, one-hot encoding, class weighting, chronological data splitting, and classification thresholds.
4. **Evaluation and interpretation:** Understanding precision, recall, F1-score, ROC-AUC, PR-AUC, confusion matrices, feature importance, and comparisons against baseline models.

### What AI Got Wrong or Missed

AI assistance did not adequately identify every data-quality issue or modeling limitation.

- **Unclassified trade:** Although the non-product code `9999AA` was removed, other six-digit codes from HS Chapter 99 remained. Chapter 99 eventually showed the largest positive Logistic Regression category coefficient. The team identified this as a limitation requiring further investigation.
- **Categorical grouping:** An earlier approach grouped products into seven categories, resulting in most observations falling into "Other." The team changed to individual HS chapters to preserve more useful category information.
- **Missing values:** Missing export weights could not simply be replaced with zero. The team reviewed the data and used median imputation within the modeling pipelines.
- **Class imbalance:** The default 0.5 classification threshold produced poor Random Forest predictions. The team investigated the issue and tuned thresholds using validation data.

### Human Review and Costs

The team was responsible for validating the dataset, making cleaning and feature-selection decisions, developing the models, evaluating performance, and interpreting the final findings. AI-generated suggestions and code were reviewed rather than automatically accepted.

There was no separately documented monetary cost for AI or computational resources. However, the project considered the practical costs of incorrect predictions: false positives require unnecessary analyst review, while false negatives represent potentially missed export opportunities. This informed the decision to evaluate precision, recall, F1-score, and performance at comparable watchlist sizes rather than relying on accuracy alone.

[Project notebook – GitHub](https://github.com/Makster04/DATS6103_PROJECT/blob/main/Report_Notebook.ipynb?utm_source=chatgpt.com)
