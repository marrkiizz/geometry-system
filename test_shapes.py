from shapes import Circle, Square, Triangle

circle = Circle(5)
print("Круг:", circle.area(), circle.perimeter())

square = Square(4)
print("Квадрат:", square.area(), square.perimeter())

triangle = Triangle(3, 4, 5)
print("Треугольник:", triangle.area(), triangle.perimeter())

print("Круг для сохранения:", circle.to_dict())

try:
    Triangle(1, 2, 10)
except ValueError as error:
    print("Некорректный треугольник:", error)
