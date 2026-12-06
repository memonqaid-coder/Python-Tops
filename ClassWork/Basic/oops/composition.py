class Salary:
    def __init__(self,salary, bonus):
        self.salary = salary
        self.bonus = bonus

    def total_salary(self):
        total = (self.salary*12)+ self.bonus
        return total
class employee:

    def __init__(self, name, age, salary, bonus):
        self.name = name
        self.age = age
        self.s = Salary(salary, bonus)
        

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Total Salary:", self.s.total_salary())

e=employee("John", 30, 10000, 5000)
e.display()