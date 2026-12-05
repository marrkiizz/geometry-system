import tkinter as tk
from tkinter import ttk, messagebox

from shapes import Circle, Square, Triangle
from storage import save_figures, load_figures


class GeometryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Геометрические фигуры")
        self.root.geometry("520x570")
        self.root.resizable(False, False)

        self.figures = []
        self.figure_type = tk.StringVar(value="Круг")

        self.create_widgets()
        self.update_fields()

    def create_widgets(self):
        title = ttk.Label(
            self.root,
            text="Расчёт площади и периметра",
            font=("Arial", 16, "bold")
        )
        title.pack(pady=12)

        type_frame = ttk.LabelFrame(self.root, text="1. Выберите фигуру")
        type_frame.pack(fill="x", padx=16, pady=6)

        choices = ttk.Combobox(
            type_frame,
            textvariable=self.figure_type,
            values=["Круг", "Квадрат", "Треугольник"],
            state="readonly"
        )
        choices.pack(fill="x", padx=10, pady=10)
        choices.bind("<&lt;ComboboxSelected&gt;>", self.update_fields)

        self.fields_frame = ttk.LabelFrame(self.root, text="2. Введите размеры")
        self.fields_frame.pack(fill="x", padx=16, pady=6)

        self.entries = {}

        self.result_label = ttk.Label(
            self.root,
            text="Введите размеры и нажмите «Рассчитать».",
            justify="left"
        )
        self.result_label.pack(fill="x", padx=18, pady=10)

        buttons = ttk.Frame(self.root)
        buttons.pack(fill="x", padx=16, pady=6)

        ttk.Button(
            buttons,
            text="Рассчитать и добавить",
            command=self.calculate
        ).pack(fill="x", pady=3)

        ttk.Button(
            buttons,
            text="Сохранить список фигур",
            command=self.save_all
        ).pack(fill="x", pady=3)

        ttk.Button(
            buttons,
            text="Загрузить список фигур",
            command=self.load_all
        ).pack(fill="x", pady=3)

        self.listbox = tk.Listbox(self.root, height=9)
        self.listbox.pack(fill="both", expand=True, padx=16, pady=10)

    def update_fields(self, event=None):
        for widget in self.fields_frame.winfo_children():
            widget.destroy()

        self.entries.clear()
        selected = self.figure_type.get()

        if selected == "Круг":
            fields = [("radius", "Радиус")]
        elif selected == "Квадрат":
            fields = [("side", "Сторона")]
        else:
            fields = [("a", "Сторона a"), ("b", "Сторона b"), ("c", "Сторона c")]

        for key, label_text in fields:
            row = ttk.Frame(self.fields_frame)
            row.pack(fill="x", padx=8, pady=5)

            ttk.Label(row, text=label_text, width=14).pack(side="left")
            entry = ttk.Entry(row)
            entry.pack(side="left", fill="x", expand=True)
            self.entries[key] = entry

    @staticmethod
    def read_number(entry, field_name):
        text = entry.get().strip().replace(",", ".")
        try:
            value = float(text)
        except ValueError:
            raise ValueError(f"В поле «{field_name}» нужно ввести число.")

        if value <= 0:
            raise ValueError(f"В поле «{field_name}» число должно быть больше нуля.")
        return value

    def calculate(self):
        selected = self.figure_type.get()

        try:
            if selected == "Круг":
                figure = Circle(self.read_number(self.entries["radius"], "Радиус"))
                name = "Круг"
            elif selected == "Квадрат":
                figure = Square(self.read_number(self.entries["side"], "Сторона"))
                name = "Квадрат"
            else:
                a = self.read_number(self.entries["a"], "Сторона a")
                b = self.read_number(self.entries["b"], "Сторона b")
                c = self.read_number(self.entries["c"], "Сторона c")
                figure = Triangle(a, b, c)
                name = "Треугольник"

            area = figure.area()
            perimeter = figure.perimeter()
            figure_data = figure.to_dict()
            self.figures.append(figure_data)

            result = (
                f"Фигура: {name}\n"
                f"Площадь: {area:.2f}\n"
                f"Периметр: {perimeter:.2f}"
            )
            self.result_label.config(text=result)
            self.listbox.insert(
                tk.END,
                f"{name}: площадь {area:.2f}, периметр {perimeter:.2f}"
            )

        except ValueError as error:
            messagebox.showerror("Некорректные данные", str(error))

    def save_all(self):
        success, message = save_figures(self.figures)
        if success:
            messagebox.showinfo("Сохранение", message)
        else:
            messagebox.showerror("Ошибка сохранения", message)

    def load_all(self):
        figures, message = load_figures()
        self.figures = figures
        self.listbox.delete(0, tk.END)

        for item in self.figures:
            self.listbox.insert(tk.END, str(item))

        messagebox.showinfo("Загрузка", message)


if __name__ == "__main__":
    root = tk.Tk()
    app = GeometryApp(root)
    root.mainloop() 