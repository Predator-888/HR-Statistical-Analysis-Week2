"""Week 2 HR statistical analysis. Run from the folder containing week1_hr_cleaned_dataset.csv.
Requires: pandas, numpy, scipy, matplotlib, openpyxl.
"""
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

df = pd.read_csv("week1_hr_cleaned_dataset.csv")
# Descriptive statistics: central tendency, spread and distribution.
numeric = df.select_dtypes(include=np.number)
summary = numeric.describe().T
summary["median"] = numeric.median()
summary["variance"] = numeric.var()
summary["skewness"] = numeric.skew()
summary.to_csv("week2_descriptive_statistics.csv")

# Correlations: Pearson (linear) and Spearman (rank/monotonic).
selected = ["Age","MonthlyIncome","YearsAtCompany","TotalWorkingYears",
            "JobSatisfaction","EnvironmentSatisfaction","JobInvolvement",
            "PerformanceRating","TrainingTimesLastYear","WorkLifeBalance","AttritionFlag"]
numeric[selected].corr(method="pearson").to_csv("week2_pearson_correlations.csv")
numeric[selected].corr(method="spearman").to_csv("week2_spearman_correlations.csv")

# Attrition group comparisons: Welch t-test and Mann-Whitney U.
yes, no = df[df.Attrition == "Yes"], df[df.Attrition == "No"]
for column in ["MonthlyIncome","YearsAtCompany","Age","JobSatisfaction","PerformanceRating"]:
    print(column, "Welch:", stats.ttest_ind(yes[column], no[column], equal_var=False))
    print(column, "Mann-Whitney:", stats.mannwhitneyu(yes[column], no[column]))

# Categorical association: overtime vs attrition.
table = pd.crosstab(df["OverTime"], df["Attrition"])
print("Overtime x attrition chi-square:", stats.chi2_contingency(table))

# Example visualization.
plt.hist(df["Age"], bins=14, edgecolor="black")
plt.title("Employee Age Distribution")
plt.xlabel("Age"); plt.ylabel("Employees")
plt.tight_layout(); plt.savefig("week2_age_histogram.png", dpi=160)
