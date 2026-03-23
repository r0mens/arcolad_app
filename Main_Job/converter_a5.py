import os
import tkinter as tk
from tkinter import filedialog, messagebox
from openpyxl import load_workbook
from reportlab.lib.pagesizes import A4, A5, landscape
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

class ExcelToPDFConverter:
    def __init__(self, master):
        self.master = master
        master.title("Excel to PDF Converter")
        master.geometry("500x300")  # Установите размер окна по необходимости

        # Настройка шрифтов (убедитесь, что файлы шрифтов находятся в директории или укажите полный путь)
        self.font_path = './DejaVuSans.ttf'
        self.font_bold_path = './DejaVuSans-Bold.ttf'
        if not os.path.isfile(self.font_path) or not os.path.isfile(self.font_bold_path):
            messagebox.showerror("Ошибка", "Файлы шрифтов DejaVuSans.ttf и DejaVuSans-Bold.ttf не найдены.")
            master.destroy()
            return

        pdfmetrics.registerFont(TTFont('DejaVuSans', self.font_path))
        pdfmetrics.registerFont(TTFont('DejaVuSans-Bold', self.font_bold_path))

        # Кнопка выбора Excel-файла
        self.select_excel_button = tk.Button(master, text="Выбрать Excel-файл", command=self.select_excel_file, width=30, height=2)
        self.select_excel_button.pack(pady=10)

        # Метка выбранного Excel-файла
        self.excel_label = tk.Label(master, text="Excel-файл не выбран", wraplength=400)
        self.excel_label.pack(pady=5)

        # Кнопка выбора директории для сохранения PDF
        self.select_save_dir_button = tk.Button(master, text="Выбрать директорию для сохранения PDF", command=self.select_save_directory, width=30, height=2)
        self.select_save_dir_button.pack(pady=10)

        # Метка выбранной директории
        self.save_dir_label = tk.Label(master, text="Директория для сохранения PDF не выбрана", wraplength=400)
        self.save_dir_label.pack(pady=5)

        # Кнопка запуска конвертации
        self.convert_button = tk.Button(master, text="Конвертировать в PDF", command=self.convert_to_pdf, state=tk.DISABLED, width=30, height=2)
        self.convert_button.pack(pady=20)

    def select_excel_file(self):
        file_path = filedialog.askopenfilename(
            title="Выберите Excel-файл",
            filetypes=[("Excel Files", "*.xlsx *.xlsm *.xls")]
        )
        if file_path:
            self.excel_file = file_path
            self.excel_label.config(text=os.path.basename(file_path))
            self.enable_convert_button()

    def select_save_directory(self):
        directory = filedialog.askdirectory(title="Выберите директорию для сохранения PDF")
        if directory:
            self.save_directory = directory
            self.save_dir_label.config(text=directory)
            self.enable_convert_button()

    def enable_convert_button(self):
        if hasattr(self, 'excel_file') and hasattr(self, 'save_directory'):
            self.convert_button.config(state=tk.NORMAL)

    def convert_to_pdf(self):
        try:
            # Чтение данных из Excel
            data = self.read_excel_data(self.excel_file)

            # Создание PDF A4
            pdf_a4_filename = os.path.join(self.save_directory, f"{data['Sheet Name']}_A4.pdf")
            self.create_pdf(pdf_a4_filename, data, landscape(A4))

            # Создание PDF A5
            pdf_a5_filename = os.path.join(self.save_directory, f"{data['Sheet Name']}_A5.pdf")
            self.create_pdf(pdf_a5_filename, data, A5)

            messagebox.showinfo("Успех", f"PDF-файлы успешно сохранены:\n{pdf_a4_filename}\n{pdf_a5_filename}")

        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка при конвертации: {e}")

    def read_excel_data(self, excel_file):
        workbook = load_workbook(excel_file)
        worksheet = workbook.active  # Или укажите конкретный лист, если необходимо

        # Пример извлечения данных из ячеек
        data = {
            "Sheet Name": worksheet['D1'].value or "default_name",
            "Order Number": worksheet['J1'].value,
            "Print Run": worksheet['B2'].value,
            "Finished Product Size": worksheet['E2'].value,
            "Quantity per Sheet": worksheet['H2'].value,
            "Printing Machine": worksheet['J2'].value,
            "Ink Manufacturer": worksheet['C4'].value,
            "Ink Section 1": [worksheet['C6'].value, worksheet['C7'].value],
            "Ink Section 2": [worksheet['D6'].value, worksheet['D7'].value],
            "Ink Section 3": [worksheet['E6'].value, worksheet['E7'].value],
            "Ink Section 4": [worksheet['F6'].value, worksheet['F7'].value],
            "Ink Section 5": [worksheet['G6'].value, worksheet['G7'].value],
            "Varnish": [worksheet['H6'].value, worksheet['H7'].value],
            "Alcohol": worksheet['C17'].value,
            "PH": [worksheet['B16'].value, worksheet['B17'].value],
            "Cleaner": [worksheet['D16'].value, worksheet['D17'].value],
            "Other": [worksheet['E16'].value, worksheet['E17'].value],
            "Material": worksheet['A20'].value,
            "Paper Size": worksheet['D20'].value,
            "Density": worksheet['E20'].value,
            "Stock Received": worksheet['F20'].value,
            "Printed": worksheet['G20'].value,
            "Remaining": worksheet['H20'].value,
            "Setup Waste": worksheet['I20'].value,
            "Plate Size": worksheet['G15'].value,
            "Plate Count": worksheet['H14'].value,
            "Offset Blanket": worksheet['J14'].value,
            "Date": worksheet['B1'].value
        }

        return data

    def create_pdf(self, filename, data, page_size):
        # Настройка полей и параметров в зависимости от размера страницы
        if page_size == A5:
            left_margin = 2 * cm  # Поле для сшивки
            right_margin = 1 * cm
            top_margin = 2 * cm
            bottom_margin = 2 * cm
            col_widths = [4 * cm, 2 * cm, 4 * cm, 1.8 * cm]  # Ширины колонок для A5
            font_size = 6
        else:  # A4
            left_margin = 2 * cm  # Поле для сшивки
            right_margin = 1 * cm
            top_margin = 2 * cm
            bottom_margin = 2 * cm
            col_widths = [6.2 * cm] * 4  # Ширины колонок для A4
            font_size = 10

        # Создаём документ с указанными размерами и полями
        doc = SimpleDocTemplate(
            filename,
            pagesize=page_size,
            leftMargin=left_margin,
            rightMargin=right_margin,
            topMargin=top_margin,
            bottomMargin=bottom_margin
        )

        elements = []

        # Получаем стили
        styles = getSampleStyleSheet()
        normal_style = styles['Normal']
        normal_style.fontName = 'DejaVuSans'
        normal_style.fontSize = font_size

        # Добавляем заголовок
        title_style = styles['Title']
        title_style.fontName = 'DejaVuSans-Bold'
        title_style.fontSize = font_size + 2  # Немного больше для заголовка
        title = Paragraph(f" {data['Sheet Name']}", title_style)
        elements.append(title)

        # Добавляем дату
        date_style = styles['Normal']
        date_style.fontName = 'DejaVuSans'
        date_style.fontSize = font_size
        date_paragraph = Paragraph(f"Дата: {data['Date']}", date_style)
        elements.append(date_paragraph)

        # Добавляем отступ
        elements.append(Paragraph("<br/><br/>", normal_style))

        # Данные для таблицы
        table_data = [
            ["Название заказа", data["Sheet Name"]],
            ["Номер заказа", data["Order Number"]],
            ["Тираж", data["Print Run"], "Размер готового изделия", data["Finished Product Size"]],
            ["Количество на листе", data["Quantity per Sheet"], "Машина на которой печатали", data["Printing Machine"]],
            ["Производитель краски/лака", data["Ink Manufacturer"], "Материал название", data["Material"]],
            ["Название краски на 1 секции", data["Ink Section 1"][0], "Расход краски на 1 секции", data["Ink Section 1"][1]],
            ["Название краски на 2 секции", data["Ink Section 2"][0], "Расход краски на 2 секции", data["Ink Section 2"][1]],
            ["Название краски на 3 секции", data["Ink Section 3"][0], "Расход краски на 3 секции", data["Ink Section 3"][1]],
            ["Название краски на 4 секции", data["Ink Section 4"][0], "Расход краски на 4 секции", data["Ink Section 4"][1]],
            ["Название краски на 5 секции", data["Ink Section 5"][0], "Расход краски на 5 секции", data["Ink Section 5"][1]],
            ["Лак название", data["Varnish"][0], "Лак расход", data["Varnish"][1]],
            ["PH название", data["PH"][0], "PH расход", data["PH"][1]],
            ["Очиститель название", data["Cleaner"][0], "Очиститель расход", data["Cleaner"][1]],
            ["Прочее название", data["Other"][0], "Прочее расход", data["Other"][1]],
            ["Формат бумаги", data["Paper Size"], "Спирт расход", data["Alcohol"]],
            ["Плотность", data["Density"], "Получено со склада материала", data["Stock Received"]],
            ["Отпечатано", data["Printed"], "Остаток", data["Remaining"]],
            ["Приладка/запуск", data["Setup Waste"], "Размер печатных форм", data["Plate Size"]],
            ["Количество печатных форм", data["Plate Count"], "Кол-во офсетных полотен", data["Offset Blanket"]],
        ]

        # Создаём таблицу
        table = Table(table_data, colWidths=col_widths)

        # Настраиваем стиль таблицы
        table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, 0), 'DejaVuSans-Bold'),  # Шрифт заголовка
            ('FONTNAME', (0, 1), (-1, -1), 'DejaVuSans'),      # Шрифт тела таблицы
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
            ('FONTSIZE', (0, 0), (-1, -1), font_size),
            # Объединение ячеек для более крупных колонок
            ('SPAN', (1, 0), (3, 0)),  # Span first two columns in the first row
            ('SPAN', (2, 0), (3, 0)),  # Span last two columns in the first row
            ('SPAN', (1, 1), (3, 1)),  # Span first two columns in the second row
            ('SPAN', (2, 1), (3, 1)),  # Span last two columns in the second row
            # Добавьте дополнительные объединения по необходимости

        ]))

        elements.append(table)

        # Сборка документа
        doc.build(elements)

def main():
    root = tk.Tk()
    app = ExcelToPDFConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()
