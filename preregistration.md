# Research Preregistration

## 1. Project Title
Student Performance Analysis Using Python

## 2. Research Question
Is there a significant relationship between students' weekly study time and their final academic performance?

## 3. Research Objective
To examine whether weekly study time is associated with students' final examination grades using statistical analysis.

## 4. Dataset Information
- Dataset: UCI Student Performance Dataset
- Source: https://archive.ics.uci.edu/dataset/320/student+performance
- Selected file: Mathematics student dataset (student-mat.csv)
- Population: Secondary school students represented in the dataset.
- Dataset size: 649 records across both subject datasets; the selected mathematics file will be checked separately.

## 5. Variables

Independent Variable:
- studytime (weekly study-time category)

Dependent Variable:
- G3 (final examination grade, 0–20)

## 6. Hypotheses

Null Hypothesis (H0):
There is no significant relationship between weekly study time and final examination grades.

Alternative Hypothesis (H1):
There is a significant positive relationship between weekly study time and final examination grades.

## 7. Exposure and Comparator

Exposure:
Students with higher weekly study-time categories (3 and 4).

Comparator:
Students with lower weekly study-time categories (1 and 2).

The primary analysis will use all four study-time categories.

## 8. Observation Window
The analysis will use the recorded study-time information and final grades available in the selected dataset. The exact calendar observation dates are not specified in the dataset description.

## 9. Data Exclusion Rules
- Exclude records with missing studytime or G3 values.
- Exclude records with invalid studytime categories outside 1–4.
- Exclude records with G3 grades outside the documented 0–20 range.
- Do not remove records based on whether their grades support the hypothesis.
- Record the number of excluded observations.

## 10. Data Transformations
- Load the original CSV dataset using Pandas.
- Check missing values and duplicate records.
- Validate variable ranges.
- Keep studytime as an ordinal variable.
- Convert G3 into a numeric variable.
- Save the cleaned dataset separately.

## 11. Statistical Analysis Plan

Primary Test:
Spearman Rank Correlation.

Purpose:
To measure the strength and direction of the relationship between weekly study time and final grades.

Significance Level:
0.05.

Effect Size:
Spearman correlation coefficient (rho).

Secondary Analysis:
Compare final grades across the four study-time categories using the Kruskal-Wallis test.

## 12. Robustness Checks
- Compare Spearman correlation with Pearson correlation.
- Check results after removing invalid observations.
- Compare grade distributions across study-time categories.

## 13. Software and Tools
- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- VS Code

## 14. Reproducibility
- Preserve the original dataset.
- Store cleaned data separately.
- Record Python package versions.
- Maintain the analysis notebook and source code.
- Use synthetic data to test the pipeline before analyzing the real dataset.

## 15. Expected Outcome
The study will estimate whether weekly study-time categories are associated with final examination grades. No result or conclusion will be assumed before conducting the analysis.