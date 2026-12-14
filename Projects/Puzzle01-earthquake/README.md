# Puzzle 1 — Earthquake
**Due:** Nov 12, 2026 · **Score:** 105/100 · **Topics:** L2 norms, gradient descent, least squares / Gaussian MLE

Pick one of three simulated puzzles and solve it with course methods. I chose **Earthquake**: locate an epicenter
from noisy seismograph arrival times. The method runs gradient descent on a least-squares loss (the Gaussian MLE)
from 11 starting points and keeps the best fit. On 200 fresh quakes it misses by 0.82 km on average, against 36.2 km
for the centroid baseline. The notebook also studies how accuracy degrades with fewer stations and more noise.

| File | What it is |
|---|---|
| `DS_4400_Fall_2026_Puzzle_1_Instructions.pdf` | Assignment handout and rubric (Canvas) |
| `earthquake/quake_instructions.ipynb` | Submitted notebook (method, validation, findings) |
| `earthquake/earthquake.py` | Instructor simulator |
| `earthquake/quake_cheat_sheet.ipynb` | Instructor cheat sheet |
| `math_to_copy/quake_math.tex` / `.pdf` | Typed derivation used as a reference while writing by hand |
| `puzzle1_handwritten_Vignesh_Saravanakumar.pdf` | Submitted handwritten math |
| `options/ghost_circuit/`, `options/slice_crawl/` | The two puzzle options not chosen (instructor files, unmodified) |
