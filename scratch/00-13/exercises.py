from __future__ import annotations

import ast
import csv
import math
import random
import statistics
import sys
import tempfile
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "phases/00-setup-and-tooling/13-python-for-ai-engineering/code"))

from main import (
    LABEL_FIELD,
    Record,
    best_time,
    dot,
    format_report,
    load_records,
    make_dataset,
    peak_bytes,
    row_to_record,
    run_demo,
    save_records,
)


def exercise_1() -> None:
    print("=== Exercise 1: run_demo(seed=7) vs run_demo(seed=8) ===")
    r7 = run_demo(seed=7)
    r8 = run_demo(seed=8)
    print("--- seed=7 ---")
    print(format_report(r7))
    print("\n--- seed=8 ---")
    print(format_report(r8))

    same_keys = [k for k in r7 if k not in ("timings", "peaks") and r7[k] == r8[k]]
    changed_keys = [k for k in r7 if k not in ("timings", "peaks") and r7[k] != r8[k]]
    print("\nDeterministic / unchanged fields:", same_keys)
    print("Seed-dependent / changed fields :", changed_keys)
    print("Note: split sizes stay (320, 80) because n_test depends only on len(items) and test_fraction.")


def median(values: list[float]) -> float:
    if not values:
        raise ValueError("median() needs at least one value")
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return float(ordered[mid])
    return (ordered[mid - 1] + ordered[mid]) / 2.0


def exercise_2() -> None:
    print("\n=== Exercise 2: Pure-Python median() vs statistics.median() ===")
    cases = [
        [3, 1, 2],
        [4, 1, 3, 2],
        [10.5],
        [-5.0, 2.5, 0.0, 9.5, -1.0],
        [100.0, 1.0, 50.0, 2.0, 75.0, 3.0],
    ]
    for sample in cases:
        snapshot = list(sample)
        ours = median(sample)
        ref = float(statistics.median(sample))
        assert sample == snapshot, "median() mutated its input list"
        assert math.isclose(ours, ref), f"mismatch: {ours} != {ref}"
        print(f"  len={len(sample)} | median={ours:6.2f} | statistics.median={ref:6.2f} [OK]")


def stream_records(path: str | Path, label_field: str = LABEL_FIELD):
    with Path(path).open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            return
        names = [key for key in reader.fieldnames if key != label_field]
        for row in reader:
            yield row_to_record(row, names, label_field)


def exercise_3() -> None:
    print("\n=== Exercise 3: stream_records() vs load_records() on 200,000 CSV rows ===")
    with tempfile.TemporaryDirectory() as tmp:
        small_path = save_records(make_dataset(10, seed=0), Path(tmp) / "small.csv")
        assert list(stream_records(small_path)) == load_records(small_path)

        big_path = save_records(make_dataset(200_000, seed=0), Path(tmp) / "big.csv")
        csv_mb = big_path.stat().st_size / (1024 * 1024)

        load_peak = peak_bytes(lambda: load_records(big_path))
        stream_peak = peak_bytes(lambda: sum(1 for _ in stream_records(big_path)))
        ratio = load_peak / stream_peak

        print(f"  CSV size           : {csv_mb:.2f} MB (200,000 rows)")
        print(f"  load_records peak  : {load_peak:>12,} bytes ({load_peak / 1e6:.2f} MB)")
        print(f"  stream_records peak: {stream_peak:>12,} bytes ({stream_peak / 1e3:.2f} KB)")
        print(f"  Memory reduction   : {ratio:,.1f}x smaller peak")


def matvec_py(matrix: list[list[float]], vector: list[float]) -> list[float]:
    return [dot(row, vector) for row in matrix]


def matvec_np_convert(matrix: list[list[float]], vector: list[float]) -> np.ndarray:
    return np.array(matrix) @ np.array(vector)


def matvec_np_array(matrix_np: np.ndarray, vector_np: np.ndarray) -> np.ndarray:
    return matrix_np @ vector_np


def exercise_4() -> None:
    print("\n=== Exercise 4: matvec(matrix, vector) Pure Python vs NumPy ===")
    rng = random.Random(42)
    sizes = [4, 16, 32, 64, 128, 1024]
    print(f"  {'Size':>6} | {'Pure Py (ms)':>12} | {'NP+conv (ms)':>12} | {'NP array (ms)':>13} | {'Speedup (pre)':>13}")
    print("  " + "-" * 68)
    for n in sizes:
        mat = [[rng.random() for _ in range(n)] for _ in range(n)]
        vec = [rng.random() for _ in range(n)]
        mat_np = np.array(mat)
        vec_np = np.array(vec)

        py_out = matvec_py(mat, vec)
        np_out = matvec_np_array(mat_np, vec_np)
        assert all(
            math.isclose(a, float(b), rel_tol=1e-9, abs_tol=1e-9)
            for a, b in zip(py_out, np_out, strict=True)
        ), f"Numerical mismatch at size {n}"

        t_py = best_time(matvec_py, mat, vec, repeat=5) * 1000
        t_np_conv = best_time(matvec_np_convert, mat, vec, repeat=5) * 1000
        t_np_arr = best_time(matvec_np_array, mat_np, vec_np, repeat=5) * 1000
        print(f"  {n:>6} | {t_py:12.4f} | {t_np_conv:12.4f} | {t_np_arr:13.4f} | {t_py / t_np_arr:12.1f}x")


def exercise_5() -> None:
    print("\n=== Exercise 5: AST Construct Scan Across phases/*/*/code/*.py ===")
    files = sorted(REPO_ROOT.glob("phases/*/*/code/*.py"))
    targets = {
        "ListComp": ast.ListComp,
        "Yield": ast.Yield,
        "With": ast.With,
    }
    counts = {name: 0 for name in targets}
    for path in files:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        nodes = list(ast.walk(tree))
        for name, node_type in targets.items():
            if any(isinstance(node, node_type) for node in nodes):
                counts[name] += 1

    lesson_ref = {
        "ListComp": "375 / 541 (69%)",
        "Yield": "14 / 541 (3%)",
        "With": "96 / 541 (18%)",
    }
    total = len(files)
    print(f"  Total files scanned: {total}")
    for name, count in counts.items():
        pct = 100.0 * count / total if total else 0.0
        print(f"  ast.{name:<8}: {count:>4} / {total} ({pct:4.1f}%)  | Lesson table: {lesson_ref[name]}")


if __name__ == "__main__":
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
