from tkinter import *
from tkinter.ttk import Combobox, Radiobutton

# Добавляем класс CustomSpinbox
class CustomSpinbox(Frame):
    def __init__(self, master=None, from_=0, to=100, width=5, **kwargs):
        super().__init__(master, **kwargs)
        self.value = IntVar(value=from_)
        self.from_ = from_
        self.to = to

        self.entry = Entry(self, textvariable=self.value, width=width, justify='center')
        self.entry.grid(row=0, column=0, padx=(5, 0))

        self.up_button = Button(self, text="▲", command=self.increment, width=2, height=1)
        self.up_button.grid(row=0, column=1)

        self.down_button = Button(self, text="▼", command=self.decrement, width=2, height=1)
        self.down_button.grid(row=1, column=1)

    def increment(self):
        current_value = self.value.get()
        if current_value < self.to:
            self.value.set(current_value + 1)

    def decrement(self):
        current_value = self.value.get()
        if current_value > self.from_:
            self.value.set(current_value - 1)

formats = ['A0', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A3 Extension', 'RA2', 'RA3', 'RA4',
           'B0', 'B1', 'B2', 'B3', 'B4',
           'B5', 'B6', 'C0', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'Letter(США,Канада)',
           'Legal(США,Канада)', 'Executive(США,Канада)', 'Tabloid / Ledger(США,Канада)',
           'Statement(США,Канада)', 'DL',]

class ImageCoverageCalculator:

    def __init__(self, master):
        self.master = master
        master.title("ФОРМАТЫ ЛИСТОВЫЕ")
        self.orientation = StringVar(value='portrait')  # Для отслеживания ориентации
        self.master.resizable(False, False)

        # Создание элементов интерфейса
        self.format_label = Label(master, text="Формат:")
        self.format_label.grid(row=1, column=0, padx=(5, 5), sticky=E + W)

        self.format_combobox = Combobox(master, values=formats, width=30)
        self.format_combobox.current(4)
        self.format_combobox.grid(row=2, column=0, padx=(5, 5), sticky=E + W)
        self.format_combobox.bind("<<ComboboxSelected>>", self.update_format_fields)

        self.width_label = Label(master, text="Ш(мм)")
        self.width_label.grid(row=1, column=1, padx=(25, 2), sticky=E)

        # Используем CustomSpinbox для поля ширины
        self.width_field = CustomSpinbox(master, from_=0, to=2000, width=8)
        self.width_field.grid(row=1, column=1, padx=(5, 5), sticky=W)

        self.height_label = Label(master, text="В(мм)")
        self.height_label.grid(row=2, column=1, padx=(25, 2), sticky=E)

        # Используем CustomSpinbox для поля высоты
        self.height_field = CustomSpinbox(master, from_=0, to=2000, width=8)
        self.height_field.grid(row=2, column=1, padx=(5, 5), sticky=W)

        self.calculate_button = Button(master, text="Рассчитать площадь", command=self.calculate_coverage)
        self.calculate_button.grid(row=2, column=2, padx=(5, 5))

        # Радиокнопки для выбора ориентации
        self.portrait_radio = Radiobutton(master, text="Портрет", variable=self.orientation, value='portrait', command=self.change_orientation)
        self.portrait_radio.grid(row=1, column=3, sticky=W)

        self.landscape_radio = Radiobutton(master, text="Альбом", variable=self.orientation, value='landscape', command=self.change_orientation)
        self.landscape_radio.grid(row=2, column=3, sticky=W)

        # Поле для отображения площади листа
        self.area_label = Label(master, text="Площадь листа: ")
        self.area_label.grid(row=4, column=0, columnspan=2, padx=(5, 5))

        # Увеличенный размер Canvas до 800x600
        self.canvas = Canvas(master, width=800, height=600)
        self.canvas.grid(row=5, column=0, columnspan=4, pady=(25, 25), padx=(25, 25))

        self.coverage_label = Label(master, text="Площадь покрытия: ")
        self.coverage_label.grid(row=6, column=0, columnspan=4, padx=(5, 5))

        # Для хранения ID прямоугольника
        self.sheet_rect = None

    def update_format_fields(self, event):
        selected_format = self.format_combobox.get()
        width_mm, height_mm = self.get_format_dimensions(selected_format)
        self.width_field.entry.delete(0, END)
        self.width_field.entry.insert(0, str(width_mm))
        self.height_field.entry.delete(0, END)
        self.height_field.entry.insert(0, str(height_mm))
        self.update_area()  # обновляем площадь

    def get_format_dimensions(self, selected_format):
        format_dimensions = {
            'A0': (841, 1189),
            'A1': (594, 841),
            'A2': (420, 594),
            'A3': (297, 420),
            'A4': (210, 297),
            'A5': (148, 210),
            'A6': (105, 148),
            'A3 Extension': (330, 483),
            'RA2': (430, 610),
            'RA3': (305, 430),
            'RA4': (215, 305),
            'B0': (1000, 1414),
            'B1': (707, 1000),
            'B2': (500, 707),
            'B3': (353, 500),
            'B4': (250, 353),
            'B5': (176, 250),
            'B6': (125, 176),
            'C0': (917, 1297),
            'C1': (648, 917),
            'C2': (458, 648),
            'C3': (324, 458),
            'C4': (229, 324),
            'C5': (162, 229),
            'C6': (114, 162),
            'Letter (США,Канада)': (215.9, 279.4),
            'Legal (США,Канада)': (215.9, 355.6),
            'Executive(США,Канада)': (184.15, 266.7),
            'Tabloid / Ledger(США,Канада)': (279.4, 431.8),
            'Statement(США,Канада)': (139.7, 215.9),
            'DL': (110, 220),
        }
        return format_dimensions.get(selected_format, (0, 0))

    def calculate_coverage(self):
        try:
            self.coverage_label.configure(text="Вычисление")
            self.master.update()

            self.canvas.delete('all')  # Очистка Canvas перед рисованием
            width_mm = float(self.width_field.entry.get())
            height_mm = float(self.height_field.entry.get())

            # Рисуем линии для размеров
            self.canvas.create_line(50, 20, 750, 20, arrow='first', arrowshape=(10, 15, 5))
            self.canvas.create_line(50, 20, 750, 20, arrow='last', arrowshape=(10, 15, 5))
            self.canvas.create_line(20, 50, 20, 550, arrow='first', arrowshape=(10, 15, 5))
            self.canvas.create_line(20, 50, 20, 550, arrow='last', arrowshape=(10, 15, 5))
            self.canvas.create_text(400, 10, text='{:.0f} мм'.format(width_mm), font=('Arial', 10), fill='red')
            self.canvas.create_text(10, 300, text='{:.0f} мм'.format(height_mm), font=('Arial', 10), fill='red', angle=90)

            # Рисуем прямоугольник для листа
            self.draw_sheet_rectangle(width_mm, height_mm)

            self.update_area()  # Обновляем отображение площади
        except ValueError:
            self.coverage_label.configure(text="Некорректный ввод. Пожалуйста, введите числовые значения.")

    def draw_sheet_rectangle(self, width_mm, height_mm):
        scale_factor = 0.5
        scaled_width = width_mm * scale_factor
        scaled_height = height_mm * scale_factor

        # Координаты прямоугольника
        x0, y0 = 50, 50
        x1, y1 = x0 + scaled_width, y0 + scaled_height

        # Рисуем прямоугольник
        self.sheet_rect = self.canvas.create_rectangle(x0, y0, x1, y1, fill='blue')

    def update_area(self):
        width_mm = float(self.width_field.entry.get())
        height_mm = float(self.height_field.entry.get())
        area_sq_mm = width_mm * height_mm
        area_sq_m = area_sq_mm / 1_000_000
        self.area_label.configure(text="Площадь листа: {:.2f} м²".format(area_sq_m))

    def change_orientation(self):
        if self.orientation.get() == 'portrait':
            width = self.height_field.entry.get()
            height = self.width_field.entry.get()
        else:
            width = self.height_field.entry.get()
            height = self.width_field.entry.get()

        self.width_field.entry.delete(0, END)
        self.width_field.entry.insert(0, width)
        self.height_field.entry.delete(0, END)
        self.height_field.entry.insert(0, height)

if __name__ == "__main__":
    root = Tk()
    app = ImageCoverageCalculator(root)
    root.mainloop()
