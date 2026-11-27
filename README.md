# Student Performance Analysis Using Python

## 1. Project Description
This project analyzes the relationship between students' weekly study time and their final examination grades using Python.

## 2. Research Question
Is there a significant relationship between students' weekly study time and their final examination scores?

## 3. Dataset
- Dataset: UCI Student Performance Dataset
- File: student-mat.csv
- Records: 395
- Features: 33 columns

## 4. Technologies Used
- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- VS Code

## 5. Project Structure
- data/raw: Original dataset
- data/interim: Intermediate data
- data/processed: Cleaned dataset
- notebooks: Analysis notebooks
- reports: Graphs and reports
- src: Python source code
- tests: Synthetic data tests

## 6. Data Cleaning
- Checked missing values.
- Removed duplicate records.
- Validated study-time categories.
- Validated final examination grades.

## 7. Statistical Analysis
- Spearman Rank Correlation
- Kruskal-Wallis Test

## 8. Visualization
A boxplot is generated to compare study-time categories and final examination grades.

## 9. Testing
Synthetic student data is used to test data validation rules.

## 10. How to Run
1. Install the required packages using requirements.txt.
2. Run `python src/analysis.py`.
3. Run `python tests/test_pipeline.py`.

## 11. Conclusion
The project investigates the association between weekly study time and final examination grades. Conclusions will be based on the statistical results.