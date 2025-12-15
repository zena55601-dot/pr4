import math
class Shape:
    def area(self):
        return 0
    def perimeter(self):
        return 0
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius ** 2
    def perimeter(self):
        return 2 * math.pi * self.radius
class Triangle(Shape):
    def __init__(self, side1, side2, side3):
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3
    def area(self):
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.side1) * (s - self.side2) * (s - self.side3))
    def perimeter(self):
        return self.side1 + self.side2 + self.side3
if __name__ == "__main__":
    circle = Circle(5)
    print(f"Площадь круга: {circle.area():.2f}")
    print(f"Периметр круга: {circle.perimeter():.2f}")
    
    triangle = Triangle(3, 4, 5)
    print(f"Площадь тругольника: {triangle.area():.2f}")
    print(f"Периметр треугольника: {triangle.perimeter():.2f}")