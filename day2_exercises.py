def std(xs):
    mean = sum(xs)/len(xs)
    total = 0
    for x in xs:
        total = total + (x - mean)**2
    return (total / len(xs))**0.5

def transpose(M):
    c = []
    for j in range(len(M[0])):
        row = []
        for i in range(len(M)):
            row.append(M[i][j])
        c.append(row)
    return c

print(std([2, 4, 4, 4, 5, 5, 7, 9]))
print(transpose([[1, 2, 3], [4, 5, 6]]))

def top_k(xs, k):
    copy = list(xs)
    for i in range(k):
        max_index = i
        for j in range(i+1,len(copy)):
            if copy[j] > copy[max_index]:
                max_index = j
        copy[i], copy[max_index] = copy[max_index], copy[i]
    return copy[:k]

def read_numbers(path):
    numbers = []
    with open(path) as f:
        for line in f:
            print(repr(line))        # look at what a line really is
            numbers.append( float(line))  # turn the string into a float
    return numbers

print(std(read_numbers("numbers.txt")))
