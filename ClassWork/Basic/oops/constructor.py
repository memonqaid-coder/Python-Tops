class user:
    company_name = "national bank"
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email

    def display(self):
        print(self.company_name,self.id, self.name, self.email)

u=user(1, "qaid", "qaid@example.com")
u.display()
u1=user(2, "ali", "ali@example.com")
u1.display()
u2=user(3, "ahmed", "ahmed@example.com")
u2.display()