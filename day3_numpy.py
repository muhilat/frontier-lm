import numpy as np
from day3_cold import matmul

A = np.random.rand(2, 3)
B = np.random.rand(3, 4)
print(A.shape, B.shape)
print((A @ B).shape)

C1 = A @ B
C2 = matmul(A, B)
print(np.allclose(C1, C2))

C = np.random.rand(5, 1)
D = np.random.rand(1, 7)
print(C.shape, D.shape)
print((C @ D).shape)
print(np.allclose(C @ D, matmul(C, D)))

E = np.random.rand(4, 6)
F = np.random.rand(6, 3)
print(E.shape, F.shape)
print((E @ F).shape)
print(np.allclose(E @ F, matmul(E, F)))