l = [10,20,30,40,50,60]

def test():
    yield "Hello"
    yield "test"

k = test()
print(next(k))
print(next(k))