import tkinter as tk
from tkinter import ttk
import sqlite3
from database_handler import DatabaseHandler
from PIL import Image, ImageTk
from tkinter import messagebox
from datetime import datetime

class ListJobs:
    def __init__(self, parent_frame, arcolad_app):
        self.arcolad_app = arcolad_app  # Сохраняем ссылку на ArcoladApp
        self.db_handler = DatabaseHandler()
        self.conn = sqlite3.connect('arcolad_database.db')
        self.cursor = self.conn.cursor()

        # Создаем стиль для Treeview
        style = ttk.Style()
        style.theme_use("default")
        
        # Настройка заголовков Treeview
        style.configure("Treeview.Heading", font=("Times", 13, "bold"), foreground="#008000", background="black")
        
        # Настройка общего стиля колонок
        style.configure("Treeview", font=("Times", 10), rowheight=25, borderwidth=1, relief='solid', background="white", foreground="black", fieldbackground="lightgrey")
        
        # Включение горизонтальных и вертикальных разделителей
        style.configure("Treeview", highlightthickness=1, bd=1, relief='solid')
        style.map("Treeview", background=[('selected', 'gray')], foreground=[('selected', 'white')])

        # Основной фрейм создания заказа
        self.f_list_jobs = tk.LabelFrame(parent_frame, text="Список заказов", bd=5, font=("Times", 13, "bold"), relief=tk.GROOVE, labelanchor='n')
        self.f_list_jobs.pack(expand=True, fill="both", ipadx=15, ipady=15)
        self.f_list_jobs.config(bg='#E4CFCF')

        # Создаем Treeview
        self.tree = ttk.Treeview(self.f_list_jobs, columns=("ID", "Name", "Date", "Number"), show="headings")
        
        # Определяем заголовки для колонок
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Название заказа")
        self.tree.heading("Date", text="Дата")
        self.tree.heading("Number", text="Заказ №:")
        
        # Определяем ширину колонок
        self.tree.column("ID", width=50, anchor=tk.CENTER)
        self.tree.column("Name", width=150, anchor=tk.W)
        self.tree.column("Date", width=100, anchor=tk.CENTER)
        self.tree.column("Number", width=100, anchor=tk.CENTER)
        
        self.tree.pack(expand=True, fill="both")
        
        self.f_button = tk.Frame(self.f_list_jobs, relief=tk.FLAT, width=50)
        self.f_button.pack(expand=True, fill="both")
        
        # Добавляем кнопки для сортировки
        self.sort_button_frame = tk.Frame(self.f_list_jobs)
        self.sort_button_frame.pack(expand=True, fill="both")
        
        self.sort_asc_button = tk.Button(self.sort_button_frame, bg="white", fg="black", text="Сортировать по дате возрастания", font=("Times", 13, "bold"), relief=tk.GROOVE, command=self.sort_by_date_asc)
        self.sort_asc_button.pack(side="left", padx=2, expand=True, fill='x')
        
        self.sort_desc_button = tk.Button(self.sort_button_frame, bg="white", fg="black", text="Сортировать по дате убывания", font=("Times", 13, "bold"), relief=tk.GROOVE, command=self.sort_by_date_desc)
        self.sort_desc_button.pack(side="left", padx=2, expand=True, fill='x')
        
        self.button_details = tk.Button(self.f_button, bg="white", fg="black", text="Подробнее", font=("Times", 13, "bold"), relief=tk.GROOVE, width=17, command=self.show_order_details_in_offset_process)
        self.button_details.pack(side="left", pady=2, expand=True, fill='x')
        self.button_cancel_list = tk.Button(self.f_button, bg="white", fg="black", text="Закрыть", font=("Times", 13, "bold"), relief=tk.GROOVE, width=17, command=self.on_close)
        self.button_cancel_list.pack(side="left", pady=2, expand=True, fill='x')
        self.button_delite_list = tk.Button(self.f_button, bg="white", fg="black", text="Удалить запись", font=("Times", 13, "bold"), relief=tk.GROOVE, width=17, command=self.delete_selected_job)
        self.button_delite_list.pack(side="left", pady=2, expand=True, fill='x')

        # Получаем данные из таблицы printer
        self.data = self.db_handler.fetch_all_printer_data()
        self.prepare_images()
        self.populate_treeview()

    def prepare_images(self):
        # Загрузка и изменение размера изображений
        name_icon = Image.open("./image/sheet_green.png")
        date_icon = Image.open("./image/date_logo.png")
        number_icon = Image.open("./image/number_job.png")
        id_icon = Image.open("./image/id_icon.png")
        # Изменяем размер изображений
        name_icon = name_icon.resize((20, 20))
        date_icon = date_icon.resize((20, 20))
        number_icon = number_icon.resize((20, 20))
        id_icon = id_icon.resize((20, 20))

        # Конвертируем изображения в формат, совместимый с Tkinter
        self.name_icon = ImageTk.PhotoImage(name_icon)
        self.date_icon = ImageTk.PhotoImage(date_icon)
        self.number_icon = ImageTk.PhotoImage(number_icon)
        self.id_icon = ImageTk.PhotoImage(id_icon)

    def populate_treeview(self):
        # Очистка Treeview перед добавлением новых данных
        self.tree.delete(*self.tree.get_children())
    
        # Добавляем данные в Treeview
        for row in self.data:
            id, name, date, number = row  # Порядок элементов должен соответствовать колонкам
    
            # Добавляем данные в Treeview
            self.tree.insert("", "end", values=(id, name, date, number))

    def sort_by_date_asc(self):
        try:
            self.data.sort(key=lambda x: datetime.strptime(x[2], '%d.%m.%Y'))  # Преобразуем дату в datetime и сортируем
            self.populate_treeview()
        except ValueError:
            messagebox.showerror("Ошибка", "Неверный формат даты. Ожидается формат %d-%m-%Y")

    def sort_by_date_desc(self):
        try:
            self.data.sort(key=lambda x: datetime.strptime(x[2], '%d.%m.%Y'), reverse=True)  # Преобразуем дату в datetime и сортируем в обратном порядке
            self.populate_treeview()
        except ValueError:
            messagebox.showerror("Ошибка", "Неверный формат даты. Ожидается формат %d-%m-%Y")

    def delete_selected_job(self):
        # Получаем выделенный заказ
        selected_item = self.tree.selection()
        if selected_item:  # Если что-то выделено
            # Получаем значения элемента
            item_values = self.tree.item(selected_item, 'values')
            if item_values:
                # Имя заказа находится в первом элементе списка item_values
                name = item_values[1]  # Используем индекс 1, если имя заказа находится на этом месте
                
                # Удаляем заказ из базы данных
                self.db_handler.delete_print_job(name)
                
                # Удаляем заказ из Treeview
                self.tree.delete(selected_item)
                
                # При необходимости выводим сообщение об успешном удалении
                messagebox.showinfo("Успех", f"Заказ '{name}' успешно удален из базы данных.")
            else:
                messagebox.showwarning("Предупреждение", "Не удалось получить данные заказа.")
        else:
            # Если ничего не выделено, выводим сообщение
            messagebox.showwarning("Предупреждение", "Пожалуйста, выберите заказ для удаления.")
    

    def show_order_details_in_offset_process(self, id=None):
        if hasattr(self.arcolad_app, 'offset_process') and self.arcolad_app.offset_process is not None:
            # Получаем выделенный заказ
            selected_item = self.tree.selection()
            if selected_item:  # Если что-то выделено
                # Получаем данные заказа из Treeview
                item = self.tree.item(selected_item)
                id = item['values'][0]  # Получаем id из первого столбца

                # Передаем подробности заказа в класс OffsetProcess и заполняем поля
                self.arcolad_app.offset_process.fill_fields_with_order_details(id)
                self.on_close()
            else:
                pass

        else:
            # Если атрибут offset_process не определен, выводим сообщение об ошибке или просто игнорируем вызов метода
            messagebox.showerror("Ошибка", "Не удалось открыть окно Офсетная печать. Пожалуйста, сначала откройте окно Офсетная печать.")

    def on_close(self):
        self.f_list_jobs.destroy()
        # Разблокировать кнопку в ArcoladApp
        self.arcolad_app.menu_archive_button.config(state=tk.NORMAL)
        self.arcolad_app.add_job_button.config(state=tk.NORMAL)
        # Сбросить флаг в False
        self.arcolad_app.list_jobs_created = False
