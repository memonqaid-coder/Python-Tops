class pen:
    def __init__(self, pen_color, price, company):
        self.color = pen_color
        self.price = price
        self.company = company

    def display(self):
        print(self.color, self.price, self.company)
class gel_pen(pen):
    def __init__(self, pen_color, price, company, ink_color):
        super().__init__(pen_color, price, company)
        self.ink_color = ink_color
    def display(self):
        super().display()
        print(self.ink_color)
p=pen("blue", 10, "parker")
p.display()
g=gel_pen("white", 15, "linc", "black")
g.display()