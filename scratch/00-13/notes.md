# Phase 00, Lesson 13 — Python for AI Engineering

## Verification & Test Results
- **Official toolkit (`main.py` & `test_main.py`):** Passed all `31/31` `unittest` cases in `0.247s`. Verified exact CSV/JSON roundtrip, `0` train/test overlap (`320`/`80`), standardized test accuracy lift (`0.86 -> 0.89`), `map + mul` speedup (`3.36 ms` vs `5.94 ms` index loop for `200,000` floats), and generator peak memory (`464 B` vs `4,000,456 B` list).
- **TypeScript parity (`main.ts`):** Verified via `npx --yes tsx` on Node `v22.24.0`; V8 JIT reversed the Python speed hierarchy (`index loop 0.16 ms` fastest).

## Exercise Results
- **Exercise 1 (`seed=7` vs `seed=8`):** Structural fields (`n_train=320`, `n_test=80`, `overlap=0`, `batch_sizes`, `scaled_means`) remained invariant; only random-data metrics changed (`seed=7`: raw `0.86` / scaled `0.89`; `seed=8`: raw `0.82` / scaled `0.97`).
- **Exercise 2 (`median()`):** Implemented non-mutating pure-Python `median()` and verified 5 odd/even test cases against `statistics.median()`.
- **Exercise 3 (`stream_records` vs `load_records`):** On a `7.55 MB`, `200,000`-row CSV, `load_records` peaked at `100.15 MB` (`100,150,115 B`) while `stream_records` peaked at `48.40 KB` (`48,402 B`) — a `2,069.1x` peak memory reduction.
- **Exercise 4 (`matvec` Pure Python vs NumPy):** NumPy beat pure Python starting at `size=4` (`0.0060 ms` vs `0.0012 ms`, `5.1x`) up to `size=1024` (`36.0078 ms` vs `0.0657 ms`, `548.3x`). Converting a `1024x1024` Python list each call (`24.1655 ms`) spent 99.7% of wall time in conversion rather than multiplication.
- **Exercise 5 (AST Scan):** Across `566` direct `phases/*/*/code/*.py` files, found `ast.ListComp` in `402` (`71.0%`), `ast.Yield` in `19` (`3.4%`), and `ast.With` in `105` (`18.6%`), matching the lesson's `541`-file ratios (`69%`, `3%`, `18%`).
