from math import sin, cos

def num_deriv(f, x, h=0.001):
    # return the slope estimate (f(x+h) - f(x)) / h
    return (f(x+h)-f(x))/h

def square(x):
    return x ** 2

def f1(x):
    return x ** 3

def df1(x):
    return 3 * x ** 2

def f2(x):
    return x ** 2 + 3*x

def df2(x):
    return 2 * x + 3

def f3(x):
    return (2 * x +1) ** 3

def df3(x):
    return 6 * (2 * x + 1) ** 2

def f4(x):
    return 1/x

def df4(x):
    return -1/x ** 2

def f5(x):
    return sin(x)

def df5(x):
    return cos(x)

def f(x):
    return (x - 3) ** 2

def f2d(x, y):
    return (x - 3) ** 2 + (y + 1) ** 2

def descend(x, lr, steps):
    df = 2 * (x-3)
    losses = []
    for i in range(steps):
        x = x - lr * df
        df = 2 * (x-3)
        losses.append(f(x))
        print(i + 1, x, f(x))
    return x, losses

def descend2(x, y, lr, steps):
    df_x = 2 * (x-3)
    df_y = 2 * (y+1)
    losses = []
    for i in range(steps):
        x = x - lr * df_x
        y = y - lr * df_y
        df_x = 2 * (x-3)
        df_y = 2 * (y+1)
        losses.append(f2d(x, y))
        print(i + 1, x, y, f2d(x, y))
    return x, y, losses
    
print(num_deriv(square, 3))
print(num_deriv(square, 3, h=0.0001))
print(num_deriv(square, 3, h=0.000001))

print(num_deriv(f1, 2, h=1e-6), df1(2), num_deriv(f1, 2, h=1e-6) - df1(2))
print(num_deriv(f2, 2, h=1e-6), df2(2), num_deriv(f2, 2, h=1e-6) - df2(2))
print(num_deriv(f3, 2, h=1e-6), df3(2), num_deriv(f3, 2, h=1e-6) - df3(2))
print(num_deriv(f4, 2, h=1e-6), df4(2), num_deriv(f4, 2, h=1e-6) - df4(2))
print(num_deriv(f5, 2, h=1e-6), df5(2), num_deriv(f5, 2, h=1e-6) - df5(2))

print(descend(0, 0.1, 50))

print(descend2(0, 0, 0.1, 50))

import matplotlib.pyplot as plt
for lr in [0.1, 0.9, 1.0, 1.1]:
    x, losses = descend(0, lr, 20)
    plt.plot(losses, label=f"lr={lr}")
plt.yscale("log")
plt.xlabel("step"); plt.ylabel("f(x)"); plt.legend()
plt.savefig("results/day4_lr.png")

