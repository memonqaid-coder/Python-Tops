class student:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email

    def display(self):
        print(self.id, self.name, self.email)
        print("hello")
s=student(1, "qaid", "qaid@example.com")
s.display()