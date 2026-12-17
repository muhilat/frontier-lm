import random
from micrograd import MLP
random.seed(42)
model = MLP(3, [4, 4, 1])
xs = [[2.0, 3.0, -1.0], [3.0, -1.0, 0.5], [0.5, 1.0, 1.0], [1.0, 1.0, -1.0]]
ys = [1.0, -1.0, -1.0, 1.0]
lr = 0.05

for step in range(200):
    preds = [model(x) for x in xs]
    loss = sum((p - y)**2 for p, y in zip(preds, ys))
    for p in model.parameters():
        p.grad = 0.0                # blank 1: why?
    loss.backward()                  # blank 2
    for p in model.parameters():
        p.data -= lr * p.grad       # blank 3 and 4: the Day 4 update rule
    if step % 10 == 0:
        print(step, loss.data)
    if loss.data < 0.01:
        print("done at step", step, loss.data)
        break
print([round(model(x).data, 3) for x in xs])