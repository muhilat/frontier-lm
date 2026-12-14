import random
import time

def dot(x, y):
    total = 0
    for k in range(len(x)):
        total = total + x[k] * y[k]
    return total

def matmul(A, B):
    c=[]
    for i in range(len(A)):
        row=[]
        for j in range(len(B[0])):
            col=[]
            for r in range(len(B)):
                col.append(B[r][j])
            row.append(dot(A[i], col))
        c.append(row)
    return c

print(matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
print(matmul([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]))

def random_matrix(n):
    matrix=[]
    for i in range(n):
        row=[]
        for j in range(n):
            row.append(random.randint(0, 100))
        matrix.append(row)
    return matrix

print(random_matrix(2))

def time_matmul(A, B):
    start_time = time.perf_counter()
    result =matmul(A,B)
    end_time = time.perf_counter()
    return end_time - start_time
    
A = random_matrix(100)
B = random_matrix(100)
print(time_matmul(A, B) * 1000)

for n in [50, 100, 200]:
    A = random_matrix(n)
    B = random_matrix(n)
    total = 0 
    for _ in range(3):
        total = total + time_matmul(A, B)
    print(n, (total / 3) * 1000)