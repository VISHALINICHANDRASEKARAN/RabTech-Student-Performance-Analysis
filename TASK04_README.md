# Task 04: Dimensionality Reduction & Unsupervised Clustering

## 1. Objective
The objective of this task is to reduce the number of features using Principal Component Analysis (PCA) and apply unsupervised clustering algorithms to identify patterns in student performance data.

## 2. Dataset
- Dataset: Student Performance Dataset
- Source: UCI Machine Learning Repository
- Total Records: 395
- Original Numerical Features: 16

## 3. Techniques Used

### Principal Component Analysis (PCA)
PCA was applied to reduce the dimensionality of the dataset.

- Original Features: 16
- Selected Components: 9
- Explained Variance: 81.92%

### K-Means Clustering
K-Means was applied with 3 clusters.

Cluster Distribution:
- Cluster 0: 157
- Cluster 1: 99
- Cluster 2: 139

### DBSCAN Clustering
DBSCAN was used to identify density-based clusters and noise points.

- Main Cluster: 315 records
- Noise Points: 80

### Agglomerative Clustering
Agglomerative clustering was applied with 3 clusters.

Cluster Distribution:
- Cluster 0: 215
- Cluster 1: 131
- Cluster 2: 49

## 4. Evaluation

Silhouette Scores:

| Algorithm | Score |
|---|---:|
| K-Means | 0.1381 |
| Agglomerative | 0.0798 |

K-Means achieved a higher silhouette score than Agglomerative Clustering. However, both scores indicate weak cluster separation.

## 5. Conclusion
PCA reduced the original 16 numerical features to 9 components while retaining 81.92% of the variance.

Three clustering algorithms were explored. K-Means performed better than Agglomerative Clustering based on the silhouette score. DBSCAN identified 80 noise points and one main cluster.

This task demonstrated dimensionality reduction, clustering techniques, and cluster evaluation using Python.