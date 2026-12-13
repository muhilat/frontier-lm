def dot(x, y):
    total =0
    for i in range(len(x)):
        total += x[i] * y[i]
    return total

def matmul(A, B):
    C = []
    for i in range (len(A)):
        row = []
        for j in range(len(B[0])):
            col=[]
            for r in range(len(B)):
                col.append(B[r][j])
            row.append(dot(A[i], col))
        C.append(row)
    return C

def mean(x):
    return sum(x) / len(x)

print(matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]]))  # [[19, 22], [43, 50]]
print(matmul([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]))  # [[58, 64], [139, 154]]

