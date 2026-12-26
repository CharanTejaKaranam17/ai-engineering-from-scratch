# Phase 00, Lesson 09 — Data Management

## Environment & Tooling
- Installed `datasets==5.2.0`, `huggingface-hub==2.8.0`, and `pyarrow==27.0.0` into `.venv` (`uv pip check`: 138 packages, 0 incompatibilities; `torch==2.16.0+cpu` intact).
- Verified `.gitignore` excludes `models/`, `data/`, `*.pt`, and `*.bin`; wrote temporary format exports to `/tmp` so raw dataset artifacts stay out of Git.
- `~/.cache/huggingface` footprint after all exercises: `6.2 MB`.

## Verification & Exercise Results
- **Official script (`data_utils.py`):** Loaded `cornell-movie-review-data/rotten_tomatoes` (`8,530` train rows), streamed 3 rows, compared 500-row exports (CSV `59,539 B`, JSON `68,473 B`, Parquet `41,347 B` — `1.4x` smaller), verified 80/10/10 split (`400/50/50`), reloaded Parquet, cached `sentence-transformers/all-MiniLM-L6-v2/config.json` (`612 B`), fingerprint `95b6a4c115c8ac8b`.
- **Exercise 1 (`nyu-mll/glue`, `mrpc`):** Loaded `3,668` train rows (`sentence1`, `sentence2`, `label`, `idx`) and inspected the first 5 examples.
- **Exercise 2 (`allenai/c4`, `en` streaming):** Two 10-second streaming runs processed `22,591` examples (`2,095.4 ex/s`) on Run 1 and `32,054` examples (`2,967.6 ex/s`) on Run 2 without downloading the dataset to disk.
- **Exercise 3 (Format Comparison & Reload):** Converted full MRPC train split — CSV `915,219 B`, JSON `1,066,880 B`, Parquet `623,303 B` (`1.5x` smaller than CSV). Reloaded Parquet and confirmed all `3,668` rows matched.
- **Exercise 4 (Reproducible 70/15/15 Split, `seed=42`):** Split into `Train: 2,567 (70.0%)`, `Val: 550 (15.0%)`, `Test: 551 (15.0%)`. Verified identical first-row indices across repeated runs (`idx=2549`, `766`, `3597`).
