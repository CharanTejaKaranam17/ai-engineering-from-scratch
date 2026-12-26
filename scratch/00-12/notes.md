# Phase 00, Lesson 12 — Debugging and Profiling

## Environment & Tooling
- Installed `tensorboard==2.22.0` in `.venv` (`uv pip check`: 146 packages compatible, `torch==2.16.0+cpu` intact).
- Added gitignored `.vscode/launch.json` for `debugpy` interactive debugging.
- Wrote TensorBoard event logs to `/tmp/lesson12_runs` (and removed afterward) to keep binary `tfevents` out of Git.

## Verification & Exercise Results
- **Official script (`debug_tools.py`):** Passed all 10 demos (`1000x1000` matmul `0.0406s`, `5000x5000` `1.2551s`, forward-hook shape tracing, NaN/device/grad-norm checks, structured logging). Noted `tracemalloc` tracks Python heap objects rather than C++ PyTorch tensor storage.
- **Exercise 1 (NaN Detection):** Introduced zero-division in `BrokenZeroDivNet.forward()`; `detect_nan` caught NaN loss at step 1 and flagged NaN gradients in `fc1.weight`, `fc1.bias`, `fc2.weight`, and `fc2.bias`.
- **Exercise 2 (`cProfile`):** Full-script `python3 -m cProfile` (`2.865s`) was dominated by `import torch` initialization; scoping `cProfile.Profile()` around `train_loop()` isolated `slow_data_prep` as the actual loop bottleneck.
- **Exercise 3 (`tracemalloc`):** Identified `scratch/00-12/exercises.py:52` (`raw_texts`) as the largest Python allocation (`5,908 KiB` across `1,001` objects) vs. `tokenized` (`~1,115 KiB`).
- **Exercise 4 (TensorBoard Overfitting):** Logged train/val loss plus weight and gradient histograms across 80 epochs (`train_loss`: `0.7026 -> 0.0018`; `val_loss`: `6.5201 -> 1.0893` at epoch 40, rebounding to `1.3674` at epoch 80) and verified curves live on `http://localhost:6006/`.
- **Exercise 5 (`breakpoint()` / `pdb`):** Inspected `x.shape` (`[4, 8]`), `x.device` (`cpu`), `loss.item()` (`0.7009`), and `grad.norm()` (`0.3192`) at step 0, then continued (`c`) cleanly through steps 0–2.
