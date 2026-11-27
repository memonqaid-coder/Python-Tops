class a:
    def __init__(self, id):
        self.id = id
    def display(self):
        print(self.id)
class b:
    def __init__(self, name,email):
        self.name = name
        self.email = email
    def display(self):
        print(self.name, self.email)
    def display1(self):
        print("Hello")
class c(a,b):
    def __init__(self, id):
        super().__init__(id)
c=c(1)
c.display()