import time
import numpy as np
from day3_cold import matmul

def time_it(f, A, B):
    total = 0
    for _ in range(3):
        start_time = time.perf_counter()
        f(A, B)
        end_time = time.perf_counter()
        total = total + (end_time - start_time)
    return (total / 3) * 1000

for n in [50, 100, 200]:
    A = np.random.rand(n, n)
    B = np.random.rand(n, n)
    print(n, time_it(matmul, A.tolist(), B.tolist()), time_it(matmul, A, B), time_it(np.matmul, A, B))

for n in [400, 800, 1600]:
    A = np.random.rand(n, n)
    B = np.random.rand(n, n)
    print(n, time_it(np.matmul, A, B))