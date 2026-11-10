# Exams

```
Exams/
├── lock_pdfs.py                       # Encrypts Exams/*/private/*.pdf into *.locked.pdf
├── Exam1/
│   ├── Cheat-Sheet/                   # Note sheet (LaTeX + PDF), drill page, handwritten work
│   ├── exam1-graded.locked.pdf        # Graded exam (encrypted)
│   ├── exam1-corrections.locked.pdf   # Exam corrections (encrypted)
│   └── exam1-corrections-submission.locked.pdf  # Handwritten corrections as submitted (encrypted)
└── Exam2/
    └── Cheat-Sheet/exam2-drill.html   # Drill page: probability, distributions, MLE, KDE, sampling
```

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
