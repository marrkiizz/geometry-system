import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data.json"


def save_figures(figures, filename=DATA_FILE):
    """Сохраняет список фигур в JSON-файл."""
    path = Path(filename)

    try:
        with path.open("w", encoding="utf-8") as file:
            json.dump(figures, file, ensure_ascii=False, indent=4)
        return True, f"Данные сохранены в файл: {path.name}"

    except OSError as error:
        return False, f"Не удалось сохранить файл: {error}"


def load_figures(filename=DATA_FILE):
    """Загружает список фигур из JSON-файла."""
    path = Path(filename)

    if not path.exists():
        return [], f"Файл {path.name} пока не создан. Возвращён пустой список."

    try:
        with path.open("r", encoding="utf-8") as file:
            figures = json.load(file)

        if not isinstance(figures, list):
            return [], "Ошибка: в файле ожидался список фигур."

        return figures, f"Загружено фигур: {len(figures)}"

    except json.JSONDecodeError:
        return [], "Ошибка: файл содержит некорректный JSON."

    except OSError as error:
        return [], f"Не удалось прочитать файл: {error}"