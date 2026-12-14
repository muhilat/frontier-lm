class Vector:
    def __init__(self, values):
        self.values = values

    def __add__(self, other):
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must be the same length")
        total = Vector([])
        for k in range(len(self.values)):
            total.values.append(self.values[k] + other.values[k])
        return total

    def dot(self, other):
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must be the same length")
        total = 0
        for k in range(len(self.values)):
            total = total + self.values[k] * other.values[k]
        return total
