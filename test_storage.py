from storage import save_figures, load_figures

test_data = [
    {"type": "circle", "parameters": {"radius": 5}},
    {"type": "square", "parameters": {"side": 4}}
]

success, message = save_figures(test_data)
print(message)

loaded_data, message = load_figures()
print(message)
print(loaded_data)

assert loaded_data == test_data
print("Проверка пройдена: сохранённые данные совпадают с загруженными.")