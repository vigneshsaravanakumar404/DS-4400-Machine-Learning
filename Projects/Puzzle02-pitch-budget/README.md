# Puzzle 2 — Pitch Budget
**Due:** Dec 11, 2026 · **Score:** pending · **Topics:** KL divergence, regression trees, random forests, sample-size selection

Choose the smallest sample of baseball pitches that still represents the arm-angle distribution
($D_{KL}(p\|q) \le 0.02$) and predicts spin within 10% of a full-data linear reference. The method uses smoothed bin
counts for the angles and a depth-3 regression tree for spin. A budget of 350 pitches (0.35% of the data) met both
goals on 91% of 100 final draws, while the sample-mean baseline met them on 0%.

| File | What it is |
|---|---|
| `DS_4400_Fall_2026_Puzzle_2_Instructions.pdf` | Assignment handout and rubric (Canvas) |
| `pitch_budget/pitch_instructions.ipynb` | Submitted notebook |
| `pitch_budget/pitch.py`, `_pitch_population.npz` | Instructor simulator and data |
| `math_to_copy/pitch_math.tex` / `.pdf` | Typed derivation used as a reference while writing by hand |
| `puzzle2_handwritten_Vignesh_Saravanakumar.pdf` | Submitted handwritten math |
| `options/pet/` | The Pet Portraits option not chosen (instructor files; its `.npy` image arrays are not included) |
