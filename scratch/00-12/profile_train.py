import torch
import torch.nn as nn


def slow_data_prep(batch_size: int = 64, features: int = 128):
    """Simulates unvectorized Python preprocessing inside the training loop."""
    rows = [[((i * j) % 97) / 97.0 for j in range(features)] for i in range(batch_size)]
    x = torch.tensor(rows, dtype=torch.float32)
    y = torch.randint(0, 10, (batch_size,))
    return x, y


def train_loop(steps: int = 40):
    model = nn.Sequential(nn.Linear(128, 64), nn.ReLU(), nn.Linear(64, 10))
    opt = torch.optim.SGD(model.parameters(), lr=0.01)
    criterion = nn.CrossEntropyLoss()

    for _ in range(steps):
        x, y = slow_data_prep()
        opt.zero_grad()
        loss = criterion(model(x), y)
        loss.backward()
        opt.step()
    print(f"Finished {steps} steps, final loss={loss.item():.4f}")


if __name__ == "__main__":
    train_loop()
