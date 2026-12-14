class Counter:
    def __init__(self, start):
        self.count = start

    def increment(self):
        self.count = self.count + 1

c = Counter(5)
c.increment()
c.increment()
d = Counter(0)
print(c.count)
print(d.count)
print(c)
print(c + d)
