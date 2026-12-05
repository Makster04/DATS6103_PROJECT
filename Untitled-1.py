# %%
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    f1_score,
    confusion_matrix,
    classification_report
)

import pandas as pd

df = pd.read_csv("ai-impact-jobs-layoff-risk-dataset.csv")
df.head()

# %% [markdown]
# ### 1. Predict layoff risk
# Use Layoff_Risk as the target and the remaining columns as predictors. Compare Random Forest and logistic regression, using stratified cross-validation on the training data. Then report test-set precision, recall, macro F1, and a confusion matrix.

# %%
import pandas as pd

from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

# Separate predictors from the target
df = df.dropna(subset=["Layoff_Risk"])
X = df.drop(columns=["Layoff_Risk"])
y = df["Layoff_Risk"]

# Make training and test sets, keeping risk proportions similar
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Find numeric and categorical columns
numeric_cols = X_train.select_dtypes(include="number").columns
categorical_cols = X_train.select_dtypes(
    include=["object", "category"]
).columns

# Fill missing values; convert text categories into numbers
preprocessor = ColumnTransformer([
    ("numeric", SimpleImputer(strategy="median"), numeric_cols),
    ("categorical", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical_cols)
])

# Build the Random Forest pipeline
rf_model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced"
    ))
])

# Check performance with 5-fold cross-validation on the training set
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

cv_scores = cross_val_score(
    rf_model,
    X_train,
    y_train,
    cv=cv,
    scoring="f1_macro"
)

print("Cross-validation macro F1 scores:", cv_scores.round(3))
print("Average cross-validation macro F1:", round(cv_scores.mean(), 3))

# Train on the full training set
rf_model.fit(X_train, y_train)

# Evaluate on the test set
test_predictions = rf_model.predict(X_test)

print("\nTest-set results:")
print(classification_report(
    y_test,
    test_predictions,
    labels=["Low", "Medium", "High"],
    zero_division=0
))

ConfusionMatrixDisplay.from_predictions(
    y_test,
    test_predictions,
    labels=["Low", "Medium", "High"],
    display_labels=["Low", "Medium", "High"],
    cmap="Blues"
)

plt.title("Random Forest: Test Confusion Matrix")
plt.show()

# %% [markdown]
# ### 2. Compare industries and job roles
# For example, summarize average automation, routine work, AI use, and training by industry:

# %%
industry_summary = df.groupby("Industry").agg(
    Avg_Automated=("Tasks_Automated_Percentage", "mean"),
    Avg_Routine=("Routine_Task_Percentage", "mean"),
    Avg_AI_Hours=("AI_Usage_Hours_Per_Week", "mean"),
    Avg_Training=("AI_Training_Hours", "mean")
).round(1)

display(industry_summary)

# %%
display(pd.crosstab(
    df["Industry"],
    df["AI_Adoption_Level"],
    normalize="index"
).round(2))

# %%
import matplotlib.pyplot as plt

# Average exposure by industry
industry_exposure = df.groupby("Industry").agg(
    Number_of_Records=("Job_Role", "size"),
    Average_Routine_Tasks=("Routine_Task_Percentage", "mean"),
    Average_Tasks_Automated=("Tasks_Automated_Percentage", "mean")
).round(1).sort_values("Average_Tasks_Automated", ascending=False)

display(industry_exposure)

# Average exposure by job role
role_exposure = df.groupby("Job_Role").agg(
    Number_of_Records=("Industry", "size"),
    Average_Routine_Tasks=("Routine_Task_Percentage", "mean"),
    Average_Tasks_Automated=("Tasks_Automated_Percentage", "mean")
).round(1).sort_values("Average_Tasks_Automated", ascending=False)

display(role_exposure)

# Plot: each point represents one job role
plt.figure(figsize=(10, 7))

plt.scatter(
    role_exposure["Average_Routine_Tasks"],
    role_exposure["Average_Tasks_Automated"],
    alpha=0.7
)

for job_role, row in role_exposure.iterrows():
    plt.annotate(
        job_role,
        (row["Average_Routine_Tasks"], row["Average_Tasks_Automated"]),
        fontsize=8
    )

plt.xlabel("Average Routine Task Percentage")
plt.ylabel("Average Tasks Automated Percentage")
plt.title("Routine Tasks and Automation by Job Role")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# %%
# Find the most common risk label for each job role
most_common_risk = df.groupby("Job_Role")["Layoff_Risk"].agg(
    lambda values: values.value_counts().idxmax()
)

role_exposure["Most_Common_Risk"] = most_common_risk

risk_colors = {
    "Low": "green",
    "Medium": "orange",
    "High": "red"
}

plt.figure(figsize=(10, 7))

for risk, color in risk_colors.items():
    group = role_exposure[role_exposure["Most_Common_Risk"] == risk]

    plt.scatter(
        group["Average_Routine_Tasks"],
        group["Average_Tasks_Automated"],
        color=color,
        label=risk,
        alpha=0.7
    )

    for job_role, row in group.iterrows():
        plt.annotate(
            job_role,
            (row["Average_Routine_Tasks"], row["Average_Tasks_Automated"]),
            fontsize=8
        )

plt.xlabel("Average Routine Task Percentage")
plt.ylabel("Average Tasks Automated Percentage")
plt.title("Routine Tasks and Automation by Job Role")
plt.legend(title="Most Common Layoff Risk")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


