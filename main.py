class Rectangle():
    def __init__(self, lenth, width):
        self.lenth = lenth
        self.width = width
    def area(self):
        return self.lenth * self.width
rec1 = Rectangle(40, 70)
print("Area of Rectangle:", rec1.area())
    