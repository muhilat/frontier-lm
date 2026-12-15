import random
import time

def dot(x, y):
    total = 0
    for i in range(len(x)):
        total += x[i] * y[i]
    return total

def matmul(a,b):
    c=[]
    for i in range(len(a)):
        rol=[]
        for j in range(len(b[0])):
            col=[]
            for r in range(len(b)):
                col.append(b[r][j])
            rol.append(dot(a[i], col))
        c.append(rol)
    return c

def random_matrix(n):
    matrix=[]
    for i in range(n):
        row =[]
        for j in range(n):
            row.append(random.randint(0, 100))
        matrix.append(row)
    return matrix

def time_matmul(a,b):
    start_time = time.perf_counter()
    result = matmul(a,b)
    end_time = time.perf_counter()
    return end_time - start_time

if __name__ == "__main__":
    for n in [50, 100, 200]:
        a = random_matrix(n)
        b = random_matrix(n)
        total = 0
        for _ in range(3):
            total = total + time_matmul(a, b)
        print(n, (total / 3) * 1000)
