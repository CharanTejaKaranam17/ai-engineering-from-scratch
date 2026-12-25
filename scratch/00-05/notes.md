# Phase 00, Lesson 05 — Jupyter Notebooks

## Environment & Tooling
- Restored missing Jupyter core packages and installed `pandas==3.1.2` in `.venv` (`uv pip check`: 123 packages, 0 incompatibilities).
- Verified `jupyterlab==4.7.0`, `notebook==7.7.0`, and `.venv` `python3` kernelspec.
- Installed WSL VS Code Jupyter extension (`ms-toolsai.jupyter 2025.9.1`).
- Confirmed `.gitignore` excludes `.ipynb_checkpoints/` (line 15).

## Verification & Exercise Results
- Official script (`notebook_tips.py` local WSL2): List `0.0602s` vs NumPy `0.0051s` (`11.7x`); `randn(10000)` `160.7 us`; saved plot moved to `scratch/00-05/notebook_plot.png`.
- Exercise 1 (`%timeit`, `N = 100,000` in JupyterLab):
  - `[random.random() for _ in range(N)]`: `3.98 ms ± 56 us`
  - `np.random.random(N)`: `456 us ± 1.3 us` (~8.7x speedup)
- Exercise 2 (JupyterLab): Loaded `models.csv`, rendered HTML DataFrame, plotted accuracy bar chart inline, verified top-to-bottom via Restart Kernel & Run All.
- Exercise 3 (Google Colab Tesla T4): `CUDA available: True` (`Tesla T4`); all 5 sections of `notebook_tips.py` succeeded (`0.2670s` vs `0.0173s`, `15.5x` speedup; `randn(10000)` `603.4 us`).
