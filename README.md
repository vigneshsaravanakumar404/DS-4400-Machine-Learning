# DS 4400: Machine Learning

<div align="center">
  <img src="assets/banner.png" width="500" style="background-color: white;">
  <br><br>
  <h2>Machine Learning</h2>
  <p><strong>4 Credit Hours | Khoury College of Computer Science</strong></p>

  ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
  ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)
  ![LaTeX](https://img.shields.io/badge/LaTeX-008080?logo=latex&logoColor=white)
</div>

## 📚 Course Overview

**DS 4400** introduces supervised and unsupervised predictions, modeling, and essential machine learning concepts. Uses tools and libraries to analyze datasets, build predictive models, and evaluate the fit of the models. Covers common learning algorithms such as regression; classification (including support vector machines and logistic regression); dimensionality reduction (including principal-component analysis); clustering, gradient descent, regularization techniques, multiclass data, and algorithms; boosting; and decision trees. Studies computational aspects of probability, statistics, and linear algebra that support algorithms, including sampling theory and computational learning. Applies concepts to common problem domains.

## 📋 Course Details

| Category                    | Information |
| :-------------------------- | :---------- |
| **Semester**                | Fall 2026 |
| **Instructor**              | Eric Gerber |
| **Grade Earned**            | [In progress](GRADES.md) |
| **Languages / Tools**       | Python (NumPy, pandas, scikit-learn, autograd), Jupyter Notebook, LaTeX |
| **Textbook**                | None required; lecture slides and notebooks in [`Lectures/`](Lectures/) |

## ✨ Highlights

- [**Puzzle 1 — Earthquake**](Projects/Puzzle01-earthquake/): locates an epicenter from noisy station delays with multi-start gradient descent on a least-squares (Gaussian MLE) loss; 0.82 km mean miss vs. 36.2 km for the baseline.
- [**Puzzle 2 — Pitch Budget**](Projects/Puzzle02-pitch-budget/): finds the smallest pitch sample that keeps KL divergence ≤ 0.02 and tree-based spin predictions near a full-data reference (350 of 100,000 pitches).
- [**HW06 — Trees, forests and NMI**](Homeworks/HW06-trees-forests-nmi/): decision trees and random forests on RateMyProfessors tags, plus a typed answer key.
- [**HW02 — Gradient descent regression**](Homeworks/HW02-gradient-descent-regression/): gradient descent and regularized regression, predicting track popularity on the class playlist.
- [**Exam prep**](Exams/): self-made note sheets, drill pages and worked solutions to all three Practice Problem volumes.

## 🏛️ Repository Structure

| Folder | Contents |
| :----- | :------- |
| [`Syllabus/`](Syllabus/) | Course syllabus and tentative schedule |
| [`Lectures/`](Lectures/) | Lecture slides and notebooks by week; shared datasets in `Lectures/data/` |
| [`Notes/`](Notes/) | Own review sheets and lecture study guides |
| [`Homeworks/`](Homeworks/) | HW00–HW06: handouts, submitted notebooks and handwritten work |
| [`Projects/`](Projects/) | Puzzle 1 and Puzzle 2 (open-ended modeling problems) |
| [`Exams/`](Exams/) | Exam 1–3: note sheets, drills, Practice Problem volumes (PPV1–3), locked graded copies |
| [`tools/`](tools/) | `make_grades.py` renders [GRADES.md](GRADES.md) from `grades.csv` |

## 📝 Assignments

| Item | Topic | Score |
| :--- | :---- | :---- |
| [HW00](Homeworks/HW00-calculus/) | Derivatives and integrals | [106/100](GRADES.md) |
| [HW01](Homeworks/HW01-linear-algebra-matrix-calculus/) | Linear algebra, matrix calculus, norms | [77.5/100](GRADES.md) |
| [HW02](Homeworks/HW02-gradient-descent-regression/) | Gradient descent, regularization, ML ethics | [97.5/100](GRADES.md) |
| [HW03](Homeworks/HW03-probability-statistics/) | Probability and statistics | [95/100](GRADES.md) |
| [HW04](Homeworks/HW04-distributions-mle/) | Distributions, MLE, KDE, sampling | [99/100](GRADES.md) |
| [HW05](Homeworks/HW05-classification/) | Information theory, KNN, logistic regression | [100/100](GRADES.md) |
| [HW06](Homeworks/HW06-trees-forests-nmi/) | SVM, trees, random forests, NMI, PCA | [100/100](GRADES.md) |
| [Puzzle 1](Projects/Puzzle01-earthquake/) | Earthquake epicenter (gradient descent, MLE) | [105/100](GRADES.md) |
| [Puzzle 2](Projects/Puzzle02-pitch-budget/) | Pitch budget (KL divergence, regression trees) | [pending](GRADES.md) |
| [Exam 1](Exams/Exam01/) + PPV1 | Calculus through regularization | [85.25/100](GRADES.md) |
| [Exam 2](Exams/Exam02/) + PPV2 | Probability, statistics, MLE, KDE, sampling | [95/100](GRADES.md) |
| [Exam 3](Exams/Exam03/) + PPV3 | Classification, SVM, trees, PCA, LDA, clustering | [pending](GRADES.md) |

---

<div align="center">
  <p><em>© Vignesh Saravanakumar 2026 | Northeastern University</em></p>
</div>
