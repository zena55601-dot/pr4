class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
if __name__ == "__main__":
    rect = Rectangle(5, 10)
    print(f"Ширина прямоугольника: {rect.width}")
    print(f"Высота прямоугольника: {rect.height}")
    print(f"Площадь: {rect.area()}")
    print(f"Периметр: {rect.perimeter()}")
    rect2 = Rectangle(7, 3)
    print(f"\nПлощадь второго прямоугольника: {rect2.area()}")
    print(f"Периметр второго прямоугольника: {rect2.perimeter()}")