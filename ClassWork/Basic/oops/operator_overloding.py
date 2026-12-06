class calc:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def __add__(self, other):
        return self.a + other.a, self.b + other.b
    def __mul__(self, other):
        return self.a * other.a, self.b * other.b
    def __add__(self, other):
        return self.a + self.b, other.a + other.b
c=calc(2, 3)
c1=calc(4, 5)

k=c+c1
print(k)
