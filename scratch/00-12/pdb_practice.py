import torch
import torch.nn as nn

torch.manual_seed(0)
model = nn.Sequential(nn.Linear(8, 4), nn.ReLU(), nn.Linear(4, 2))
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

for step in range(3):
    x = torch.randn(4, 8)
    y = torch.randint(0, 2, (4,))
    optimizer.zero_grad()
    out = model(x)
    loss = criterion(out, y)
    loss.backward()
    if step == 0:
        breakpoint()
    optimizer.step()
    print(f"step {step}: loss={loss.item():.4f}")
