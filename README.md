# HR Statistical Analysis & Trend Identification – Week 2

## Project Overview

This project focuses on applying statistical techniques to HR employee data to identify patterns, trends, and relationships between different workforce attributes.

Using the cleaned HR dataset prepared in Week 1, descriptive and inferential statistical methods were applied to understand employee characteristics, performance, compensation, tenure, and attrition.

The project demonstrates how statistical analysis can support data-driven Human Resource Management decisions.

## Objectives

- Perform descriptive statistical analysis.
- Calculate measures of central tendency and variability.
- Understand employee data distributions.
- Identify relationships between HR variables.
- Conduct correlation analysis.
- Apply hypothesis testing.
- Create meaningful charts and visualizations.
- Interpret findings and identify potential HR trends.

## Dataset Description

The analysis uses the simulated HR employee dataset prepared during Week 1.

- Initial dataset: 500 employee records.
- Cleaned dataset: 499 employee records.
- Key attributes: Age, Department, Job Role, Monthly Income, Performance Rating, Job Satisfaction, Years at Company, Overtime, and Attrition.

**Note:** The dataset is simulated for educational purposes and does not represent an actual organization's workforce.

## Tools & Technologies

- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Microsoft Excel

## Statistical Techniques Applied

### 1. Descriptive Statistics

Calculated:
- Mean
- Median
- Standard deviation
- Variance
- Minimum and maximum
- Quartiles
- Skewness

### 2. Data Visualization

Created:
- Employee age distribution histogram
- Monthly income box plot by attrition status
- Company tenure vs monthly income scatter plot
- Department-wise attrition bar chart
- HR variable correlation heatmap

### 3. Correlation Analysis

Used Pearson and Spearman correlation methods to examine relationships between performance ratings and other HR variables, including job satisfaction, job involvement, work-life balance, training, income, and tenure.

### 4. Inferential Statistics

Applied:
- Welch independent-samples t-test
- Mann–Whitney U test
- Chi-square test of independence

These methods were used to explore differences between attrition groups and the association between overtime and attrition.

## Key Findings

- The cleaned dataset contained 499 employee records.
- 70 employees were marked as attrited.
- The dataset attrition proportion was 14.03%.
- Average company tenure was 5.70 years.
- Overtime and attrition showed a statistically significant association in the simulated sample.
- Monthly income differences between attrition groups were not statistically significant at the 5% level.

## Project Deliverables

- `week2_hr_statistical_analysis_report.docx` – Statistical analysis report with methodology, findings, and visualizations.
- `week2_hr_statistical_analysis.xlsx` – Excel workbook containing statistical outputs and analyzed summaries.
- `week2_statistical_analysis.py` – Python analysis script.
- `week2_descriptive_statistics.csv` – Descriptive statistical outputs.
- `week2_performance_correlations.csv` – Performance correlation results.

## How to Run

Install the required libraries:

```bash
pip install pandas numpy scipy matplotlib openpyxl
```

Place the Week 1 cleaned dataset and Python script in the same directory, then execute:

```bash
python week2_statistical_analysis.py
```

## Key Learnings

- Understanding descriptive and inferential statistics.
- Applying correlation analysis to HR data.
- Performing hypothesis testing.
- Identifying patterns and relationships.
- Creating statistical charts and visualizations.
- Interpreting statistical results for HR decision-making.

## Limitations

The dataset is simulated and does not represent actual workforce information. Absenteeism cannot be analyzed because absence-related fields are unavailable. Statistical associations should not be interpreted as causal relationships.

## Conclusion

This project provided practical experience in statistical analysis and trend identification using HR data. The findings demonstrate how descriptive statistics, correlation analysis, hypothesis testing, and visualizations can help explore workforce patterns and support evidence-based HR decision-making.

---

**Internship Task:** Week 2 – Statistical Analysis & Trend Identification  
**Domain:** Human Resources Analytics
