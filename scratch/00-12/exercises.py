import sys
import tracemalloc
from pathlib import Path

import torch
import torch.nn as nn
from torch.utils.tensorboard import SummaryWriter

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "phases/00-setup-and-tooling/12-debugging-and-profiling/code"))

from debug_tools import detect_nan


class BrokenZeroDivNet(nn.Module):
    """Exercise 1: intentionally introduces division by zero in forward()."""

    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(16, 32)
        self.fc2 = nn.Linear(32, 4)

    def forward(self, x):
        h = torch.relu(self.fc1(x))
        zero_denom = torch.zeros_like(h)
        h = h / zero_denom  # 0/0 -> NaN, positive/0 -> Inf
        return self.fc2(h)


def exercise_1_nan():
    print("\n=== Exercise 1: Division-by-Zero NaN Detection ===")
    torch.manual_seed(42)
    model = BrokenZeroDivNet()
    x = torch.randn(8, 16)
    target = torch.randint(0, 4, (8,))
    criterion = nn.CrossEntropyLoss()

    output = model(x)
    loss = criterion(output, target)
    loss.backward()
    caught = detect_nan(model, loss, step=1)
    assert caught, "Expected detect_nan to catch NaN loss"
    print(f"  Confirmed detect_nan returned: {caught}")


def exercise_3_tracemalloc():
    print("\n=== Exercise 3: tracemalloc Data Pipeline Memory Hotspot ===")
    tracemalloc.start()

    def load_and_tokenize():
        small_metadata = [{"id": i} for i in range(500)]
        raw_texts = ["token " * 1000 for _ in range(1000)]  # largest Python allocation
        tokenized = [doc.split()[:20] for doc in raw_texts]
        return small_metadata, raw_texts, tokenized

    artifacts = load_and_tokenize()
    snapshot = tracemalloc.take_snapshot()
    print("  Top 5 Python memory allocations:")
    for stat in snapshot.statistics("lineno")[:5]:
        print(f"    {stat}")
    del artifacts
    tracemalloc.stop()


def exercise_4_tensorboard():
    print("\n=== Exercise 4: TensorBoard Overfitting Run ===")
    torch.manual_seed(42)
    # Tiny noisy dataset + oversized MLP -> classic overfitting
    x_train = torch.randn(40, 20)
    y_train = torch.randn(40, 1)
    x_val = torch.randn(40, 20)
    y_val = torch.randn(40, 1)

    model = nn.Sequential(
        nn.Linear(20, 256),
        nn.ReLU(),
        nn.Linear(256, 256),
        nn.ReLU(),
        nn.Linear(256, 1),
    )
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-2)
    criterion = nn.MSELoss()

    log_dir = "/tmp/lesson12_runs/overfit_demo"
    writer = SummaryWriter(log_dir)

    for epoch in range(1, 81):
        model.train()
        optimizer.zero_grad()
        train_loss = criterion(model(x_train), y_train)
        train_loss.backward()
        optimizer.step()

        model.eval()
        with torch.no_grad():
            val_loss = criterion(model(x_val), y_val)

        writer.add_scalar("loss/train", train_loss.item(), epoch)
        writer.add_scalar("loss/val", val_loss.item(), epoch)
        if epoch in (1, 20, 40, 80):
            for name, param in model.named_parameters():
                writer.add_histogram(f"weights/{name}", param, epoch)
                if param.grad is not None:
                    writer.add_histogram(f"grads/{name}", param.grad, epoch)
            print(f"  Epoch {epoch:>2}: train_loss={train_loss.item():.4f} | val_loss={val_loss.item():.4f}")

    writer.close()
    print(f"  TensorBoard logs written to: {log_dir}")


if __name__ == "__main__":
    exercise_1_nan()
    exercise_3_tracemalloc()
    exercise_4_tensorboard()
