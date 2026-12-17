import random
import torch
from micrograd import MLP

random.seed(42)
model = MLP(3, [4, 4, 1])
x = [2.0, 3.0, -1.0]
target = 1.0

# --- your micrograd ---
out = model(x)
loss = (out - target) ** 2
loss.backward()

# --- the same network in PyTorch, weights copied from yours ---
h = torch.tensor(x, dtype=torch.float64)
Ws, bs = [], []
for layer in model.layers:
    W = torch.tensor([[w.data for w in n.w] for n in layer.neurons], dtype=torch.float64, requires_grad=True)
    b = torch.tensor([n.b.data for n in layer.neurons], dtype=torch.float64, requires_grad=True)
    Ws.append(W); bs.append(b)
    h = torch.tanh(W @ h + b)
loss_t = (h[0] - target) ** 2
loss_t.backward()

# --- compare ---
print("loss  micrograd:", loss.data, " torch:", loss_t.item())
maxdiff = 0.0
for layer, W, b in zip(model.layers, Ws, bs):
    for i, n in enumerate(layer.neurons):
        for j, w in enumerate(n.w):
            maxdiff = max(maxdiff, abs(w.grad - W.grad[i, j].item()))
        maxdiff = max(maxdiff, abs(n.b.grad - b.grad[i].item()))
print("params compared:", sum(W.numel() + b.numel() for W, b in zip(Ws, bs)))
print("max grad diff:", maxdiff)
