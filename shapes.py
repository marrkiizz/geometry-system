import math


class Circle:
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Радиус круга должен быть больше нуля.")

        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

    def to_dict(self):
        return {
            "type": "circle",
            "parameters": {"radius": self.radius}
        }


class Square:
    def __init__(self, side):
        if side <= 0:
            raise ValueError("Сторона квадрата должна быть больше нуля.")

        self.side = side

    def area(self):
        return self.side ** 2

    def perimeter(self):
        return 4 * self.side

    def to_dict(self):
        return {
            "type": "square",
            "parameters": {"side": self.side}
        }


class Triangle:
    def __init__(self, a, b, c):
        if a <= 0 or b <= 0 or c <= 0:
            raise ValueError("Все стороны треугольника должны быть больше нуля.")

        # Проверка: сумма любых двух сторон должна быть больше третьей
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError(
                "Из таких сторон нельзя составить треугольник."
            )

        self.a = a
        self.b = b
        self.c = c

    def area(self):
        # Формула Герона
        half_perimeter = self.perimeter() / 2
        return math.sqrt(
            half_perimeter
            * (half_perimeter - self.a)
            * (half_perimeter - self.b)
            * (half_perimeter - self.c)
        )

    def perimeter(self):
        return self.a + self.b + self.c

    def to_dict(self):
        return {
            "type": "triangle",
            "parameters": {
                "a": self.a,
                "b": self.b,
                "c": self.c
            }
        }
