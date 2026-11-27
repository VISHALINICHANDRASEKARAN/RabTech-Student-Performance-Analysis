# Task 03: Advanced Statistical Analysis & Hypothesis Testing

## Project Title
Student Performance Analysis Using Python

## Objective
To perform advanced statistical analysis and hypothesis testing on student examination data.

## Dataset
- Dataset: Student Performance Mathematics Dataset
- Source: UCI Machine Learning Repository
- Total Records: 395
- Total Columns: 33

## Statistical Methods Used
1. Shapiro-Wilk Normality Test
2. Kolmogorov-Smirnov Normality Test (Lilliefors correction)
3. Welch Two-Sample T-Test
4. Mann-Whitney U Test
5. One-Way ANOVA
6. Two-Way ANOVA
7. Tukey HSD Post-hoc Test
8. Confidence Interval Analysis

## Visualization
- Histogram
- Box Plot
- Q-Q Plot

## Main Findings
The normality tests indicated that final examination grades were not normally distributed.

Welch's T-test and Mann-Whitney U test identified significant differences between the lower and higher study-time groups.

One-Way ANOVA did not detect a significant difference across the four study-time categories.

Two-Way ANOVA identified significant effects for study time and sex, but no significant interaction effect.

## Notebook
`notebooks/task03_statistical_analysis.ipynb`

## Conclusion
Statistical analysis was used to investigate differences in student examination performance across study-time categories and recorded sex groups.