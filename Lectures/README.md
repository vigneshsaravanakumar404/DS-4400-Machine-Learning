# Lectures

Instructor slides and lecture notebooks from Canvas, grouped by course week (file names kept as posted). Week 5 and
week 15 were exam weeks. Lecture recordings are on Canvas (Northeastern login) and are not mirrored here.

| Week | Folder | Lectures | Notebooks |
|---|---|---|---|
| 1 | [Week01-intro-basic-calculus](Week01-intro-basic-calculus/) | 1 Basic Calculus | `autograd_example`, `scipy_grad` |
| 2 | [Week02-linear-algebra-matrix-calculus](Week02-linear-algebra-matrix-calculus/) | 2 Basic Linear Algebra, 3 Matrix Calculus | `numpy_examples`, `norms_matcalc` |
| 3 | [Week03-gradient-descent-regression-ethics](Week03-gradient-descent-regression-ethics/) | 4 Gradient Descent, 5 Pre-Processing / OLS / Ethics | `grad_descent_intro`, `data_preprocess` |
| 4 | [Week04-regularization-probability](Week04-regularization-probability/) | 6 Regularization, 7 Probability Intro | `cv_regularization`, `probability` |
| 6 | [Week06-statistics-probability](Week06-statistics-probability/) | 8 Statistics Intro | `statistics` |
| 7 | [Week07-distributions-mle](Week07-distributions-mle/) | 9 Probability Distributions, 10 MLE & KDE | `probability2`, `mle_kde` |
| 8 | [Week08-kde-sampling-puzzle1](Week08-kde-sampling-puzzle1/) | 11 Sampling Methods | `sampling` |
| 9 | [Week09-information-theory-knn](Week09-information-theory-knn/) | 12 Information Theory | `info_theory`, `knn` |
| 10 | [Week10-logistic-regression](Week10-logistic-regression/) | 13 KNN & Logistic Regression | `log_reg` |
| 11 | [Week11-svm-trees](Week11-svm-trees/) | 14 SVM, 15 Decision Trees & Random Forests | `svm`, `trees` |
| 12 | [Week12-random-forests-cov-cor-nmi](Week12-random-forests-cov-cor-nmi/) | 16 Covariance, Correlation, NMI | `covcorrnmi` |
| 13 | [Week13-pca-lda](Week13-pca-lda/) | 17 PCA, 18 LDA | `pca`, `lda` |
| 14 | [Week14-clustering-neural-nets](Week14-clustering-neural-nets/) | 19 K-means & Clustering, 20 Intro to Neural Networks | `clustering`, `nn_mlp` |

## Datasets — [`data/`](data/)

All lecture datasets live in one folder; the notebooks read them as `../data/<file>` (homework notebooks use
`../../Lectures/data/<file>`).

| File | Used by |
|---|---|
| `numonly_gtky.csv` | `norms_matcalc`, `probability2`, `mle_kde`, `sampling`, HW02 |
| `ds4400_clean_gtky.csv` | `data_preprocess`, `trees`, `clustering` |
| `binary_gtky.csv` | `knn`, `log_reg`, `svm`, `lda` |
| `ds4400_playlist.csv` | HW02 |
| `cleaned_playlist.csv` | `cv_regularization`, `nn_mlp` |
| `ds4400_movies.csv` | `probability`, `probability2`, `mle_kde`, HW04 |
| `ds4400_books.csv` | `log_reg` |
| `ds4400_music_untransformed.csv` | `pca` |
| `poke_imgs.npy` | `pca` |

**Not included:** `fontenerber.npy` (112 MB, over GitHub's 100 MB file limit), used by `pca.ipynb`. Download it from
[Canvas](https://northeastern.instructure.com/courses/261859/files/45528168) into `data/` (the path is gitignored).
