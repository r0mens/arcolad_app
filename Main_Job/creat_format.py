from tkinter import *
from tkinter.ttk import Combobox, Radiobutton

formats = ['A0', 'A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A3 Extension', 'RA2', 'RA3', 'RA4',
           'B0', 'B1', 'B2', 'B3', 'B4',
           'B5', 'B6', 'C0', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'Letter(США,Канада)',
           'Legal(США,Канада)', 'Executive(США,Канада)', 'Tabloid / Ledger(США,Канада)',
           'Statement(США,Канада)', 'DL', 'B1(ISO)', 'B4(ISO)', 'B5(ISO)',]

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
        self.width_label.grid(row=1, column=1, padx=(5, 2), sticky=W)

        # Используем Spinbox для поля ширины
        self.width_field = Spinbox(master, from_=0, to=2000, width=8)
        self.width_field.grid(row=1, column=1, padx=(5, 5))

        self.height_label = Label(master, text="В(мм)")
        self.height_label.grid(row=2, column=1, padx=(5, 2), sticky=W)

        # Используем Spinbox для поля высоты
        self.height_field = Spinbox(master, from_=0, to=2000, width=8)
        self.height_field.grid(row=2, column=1, padx=(5, 5))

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
        self.width_field.delete(0, END)
        self.width_field.insert(0, str(width_mm))
        self.height_field.delete(0, END)
        self.height_field.insert(0, str(height_mm))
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
            'B1(ISO)': (707, 1000),
            'B4(ISO)': (250, 353),
            'B5(ISO)': (176, 250),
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
            width_mm = float(self.width_field.get())
            height_mm = float(self.height_field.get())

            # Рисуем линии для размеров
            self.canvas.create_line(50, 20, 750, 20, arrow='first', arrowshape=(10, 15, 5))
            self.canvas.create_line(50, 20, 750, 20, arrow='last', arrowshape=(10, 15, 5))
            self.canvas.create_line(20, 50, 20, 550, arrow='first', arrowshape=(10, 15, 5))
            self.canvas.create_line(20, 50, 20, 550, arrow='last', arrowshape=(10, 15, 5))
            self.canvas.create_text(400, 10, text='{:.0f} мм'.format(width_mm), font=('Arial', 10), fill='red')
            self.canvas.create_text(10, 300, text='{:.0f} мм'.format(height_mm), font=('Arial', 10), fill='red', angle=90)

            # Рисуем прямоугольник для листа
            self.draw_sheet_rectangle(width_mm, height_mm)

            self.update_area()  # обновляем площадь листа

        except Exception as e:
            self.coverage_label.configure(text=f"Ошибка: {str(e)}")

    def change_orientation(self):
        """ Меняем ориентацию листа и значения ширины/высоты """
        width_mm = self.width_field.get()
        height_mm = self.height_field.get()

        # Меняем местами ширину и высоту
        self.width_field.delete(0, END)
        self.width_field.insert(0, height_mm)
        self.height_field.delete(0, END)
        self.height_field.insert(0, width_mm)

        self.calculate_coverage()  # Перерисовываем лист с новыми размерами

    def update_area(self):
        """ Рассчитываем и обновляем площадь листа """
        try:
            width_mm = float(self.width_field.get())
            height_mm = float(self.height_field.get())

            area = width_mm * height_mm / 1_000_000  # площадь в квадратных метрах
            self.area_label.configure(text=f"Площадь листа: {area:.3f} м²")
        except ValueError:
            self.area_label.configure(text="Ошибка в размере листа")

    def draw_sheet_rectangle(self, width_mm, height_mm):
        """ Рисуем прямоугольник, имитирующий лист на Canvas """
        canvas_width = 800
        canvas_height = 600
        padding = 50

        # Пропорции
        max_width = canvas_width - 2 * padding
        max_height = canvas_height - 2 * padding
        aspect_ratio = width_mm / height_mm

        # Рассчитываем размеры прямоугольника на Canvas
        if width_mm > height_mm:
            rect_width = max_width
            rect_height = max_width / aspect_ratio
            if rect_height > max_height:
                rect_height = max_height
                rect_width = max_height * aspect_ratio
        else:
            rect_height = max_height
            rect_width = max_height * aspect_ratio
            if rect_width > max_width:
                rect_width = max_width
                rect_height = max_width / aspect_ratio

        # Координаты для отрисовки
        x1 = (canvas_width - rect_width) / 2
        y1 = (canvas_height - rect_height) / 2
        x2 = x1 + rect_width
        y2 = y1 + rect_height

        self.sheet_rect = self.canvas.create_rectangle(x1, y1, x2, y2, outline='blue', width=3)
        self.coverage_label.configure(text=f"Лист {width_mm}x{height_mm} мм на Canvas")

