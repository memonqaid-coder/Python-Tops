class salary:
    def __init__(self,salary, bonus):
        self.salary = salary
        self.bonus = bonus

    def total_salary(self):
        total = (self.salary*12)+ self.bonus
        return total
class employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Total Salary:", self.salary.total_salary())
s=salary(10000, 5000)
e=employee("John", 30, s)
e.display()