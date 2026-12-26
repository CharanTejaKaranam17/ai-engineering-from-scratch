import sys
import time
from pathlib import Path

from datasets import load_dataset

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "phases/00-setup-and-tooling/09-data-management/code"))

from data_utils import convert_format, load_and_inspect, load_from_parquet, make_splits


def exercise_1():
    print("\n=== Exercise 1: GLUE MRPC ===")
    ds = load_and_inspect("nyu-mll/glue", config="mrpc", split="train")
    print("\nFirst 5 examples:")
    for i in range(5):
        row = ds[i]
        print(f"  [{i}] label={row['label']} | s1={row['sentence1'][:60]}... | s2={row['sentence2'][:60]}...")
    return ds


def exercise_2():
    print("\n=== Exercise 2: Stream allenai/c4 (en) for 10s x 2 runs ===")
    for run in (1, 2):
        ds_stream = load_dataset("allenai/c4", "en", split="train", streaming=True)
        start = time.perf_counter()
        count = 0
        first_url = None
        for ex in ds_stream:
            if first_url is None:
                first_url = ex.get("url", "")
            count += 1
            if time.perf_counter() - start >= 10.0:
                break
        elapsed = time.perf_counter() - start
        print(f"  Run {run}: {count:,} examples in {elapsed:.2f}s ({count / elapsed:.1f} ex/s) | first_url={first_url[:50]}")


def exercise_3(ds):
    print("\n=== Exercise 3: Format Conversion & Parquet Reload ===")
    out_dir = "/tmp/lesson09_ex3"
    paths = convert_format(ds, out_dir, "glue_mrpc_train")
    reloaded = load_from_parquet(str(paths["parquet"]))
    assert len(reloaded) == len(ds), f"Row mismatch: {len(reloaded)} != {len(ds)}"
    print(f"  Verified Parquet row count matches original: {len(reloaded):,} rows")


def exercise_4(ds):
    print("\n=== Exercise 4: Reproducible 70/15/15 Split (seed=42) ===")
    run1 = make_splits(ds, train_ratio=0.70, val_ratio=0.15, seed=42)
    run2 = make_splits(ds, train_ratio=0.70, val_ratio=0.15, seed=42)

    total = len(run1["train"]) + len(run1["val"]) + len(run1["test"])
    assert total == len(ds), f"Total mismatch: {total} != {len(ds)}"

    for split_name in ("train", "val", "test"):
        assert run1[split_name][0] == run2[split_name][0], f"Mismatch in {split_name} first row!"
        print(f"  {split_name:>5} first row deterministic check PASS (idx={run1[split_name][0]['idx']})")


if __name__ == "__main__":
    mrpc_train = exercise_1()
    exercise_2()
    exercise_3(mrpc_train)
    exercise_4(mrpc_train)
    print("\nAll Lesson 09 exercises passed.")
