# Exams

```
Exams/
├── lock_pdfs.py                       # Encrypts Exams/*/private/*.pdf into *.locked.pdf
├── Exam01/                            # Oct 9 — calculus, linear algebra, gradient descent, regression
│   ├── Cheat-Sheet/                   # Note sheet (LaTeX + PDF), drill page, handwritten work
│   ├── PPV1-practice/                 # Practice Problems Vol. I coding notebook + data
│   ├── exam1-graded.locked.pdf        # Graded exam (encrypted)
│   ├── exam1-corrections.locked.pdf   # Exam corrections (encrypted)
│   └── exam1-corrections-submission.locked.pdf  # Handwritten corrections as submitted (encrypted)
├── Exam02/                            # Nov 10 — probability, statistics, distributions, MLE, KDE, sampling
│   ├── Cheat-Sheet/                   # Note sheet and drill page (HTML)
│   └── PPV2-practice/                 # PPV II handout + own solutions (LaTeX/PDF + notebook)
└── Exam03/                            # Dec 17 (upcoming) — classification, SVM, trees, PCA, LDA, clustering
    └── PPV3-practice/                 # PPV III handout + own solutions (in progress)
```

Each exam folder has its own README. Scores are in [GRADES.md](../GRADES.md).

## Unlocking the PDFs

The graded exams and corrections are encrypted with AES-256. Open any
`*.locked.pdf` in a PDF viewer or browser and enter the password when prompted.

**Password hint:** my original high school Gmail password.

To check a password without opening a viewer: `python Exams/lock_pdfs.py --check`

## Re-locking after changes

Plaintext copies live in each exam's `private/` folder, which is gitignored and
never committed. After editing them, regenerate the locked copies:

```bash
python Exams/lock_pdfs.py
```
