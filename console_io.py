def input_positive_number(prompt):
    """Запрашивает положительное число. Не принимает текст и значения <= 0."""
    while True:
        value = input(prompt).strip()

        try:
            number = float(value)
        except ValueError:
            print("Ошибка: введите число, например 5 или 2.5.")
            continue

        if number <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue

        return number


def print_figure_result(name, area, perimeter):
    """Печатает название фигуры, её площадь и периметр."""
    print(f"\nФигура: {name}")
    print(f"Площадь: {area:.2f}")
    print(f"Периметр: {perimeter:.2f}")