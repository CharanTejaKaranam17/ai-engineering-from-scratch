# Phase 00, Lesson 06 — Python Environments

## Exercise 1: `env_setup.sh`
- Ran `bash phases/00-setup-and-tooling/06-python-environments/code/env_setup.sh`.
- Reused existing `.venv`, installed `scikit-learn==1.10.0` (with `scipy==1.18.1`, `joblib==1.6.0`), kept `torch==2.16.0+cpu`.
- `uv pip check`: 129 packages, all compatible.

## Exercise 2: Virtual Environment Isolation
- Course `.venv`: `numpy 2.5.5`
- Temporary `scratch/00-06/env-b/.venv`: `numpy 1.26.4` (deleted after verification).

## Exercise 3: `pyproject.toml` & `uv.lock`
- Created `scratch/00-06/pyproject-demo/pyproject.toml` with `torch>=2.3` pinned to the official `pytorch-cpu` index via `[tool.uv.sources]` plus `anthropic>=0.39`.
- Ran `uv sync --python 3.12`: generated `uv.lock`, verified `torch 2.16.0+cpu` and `anthropic 2.25.0` import cleanly. Removed temporary `.venv` after verification (reproducible anytime via `uv sync`).

## Exercise 4: Global vs. User Site-Packages Hygiene
- `uv pip install --system six` was blocked by Ubuntu 24.04 PEP 668 (`EXTERNALLY-MANAGED`).
- Installed `six==1.17.0` into `~/.local/lib/python3.12/site-packages`, observed it shadowing the OS package via `six.__file__`, then deleted `~/.local/lib/python3.12` and confirmed system Python reverted cleanly to `/usr/lib/python3/dist-packages/`.
