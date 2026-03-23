import tkinter as tk
from tkinter import ttk
import sqlite3
from database_handler import DatabaseHandler
from PIL import Image, ImageTk
from tkinter import messagebox


class ListJobs:
    def __init__(self, parent_frame, arcolad_app):
        self.arcolad_app = arcolad_app  # Сохраняем ссылку на ArcoladApp
        #self.offset_process = offset_process
        self.db_handler = DatabaseHandler()
        self.conn = sqlite3.connect('arcolad_database.db')
        self.cursor = self.conn.cursor()

        # Основной фрейм создания заказа
        self.f_list_jobs = tk.LabelFrame(parent_frame, text="Список заказов", bd=5, font=("Times", 13, "bold"), relief=tk.GROOVE, labelanchor='n')
        self.f_list_jobs.pack(expand=True, fill="both", ipadx=15, ipady=15)
        self.f_list_jobs.config(bg='#E4CFCF')

        # Создаем Treeview
        self.tree = ttk.Treeview(self.f_list_jobs)
        self.tree.pack(expand=True, fill="both")  # Устанавливаем side="top"
        self.f_button = tk.Frame(self.f_list_jobs, relief=tk.FLAT, width=50)
        self.f_button.pack(expand=True, fill="both")
        self.button_details = tk.Button(self.f_button, text="Подробнее", font=("Times", 13, "bold"), relief=tk.GROOVE, width=15, command=self.show_order_details_in_offset_process)
        self.button_details.pack(side="left", pady=2)
        self.button_cancel_list = tk.Button(self.f_button, text="Закрыть", font=("Times", 13, "bold"), relief=tk.GROOVE, width=15, command=self.on_close)
        self.button_cancel_list.pack(side="left", pady=2)
        self.button_delite_list = tk.Button(self.f_button, text="Удалить запись",  font=("Times", 13, "bold"), relief=tk.GROOVE, width=15, command=self.delete_selected_job)
        self.button_delite_list.pack(side="left", pady=2)
        

        # Получаем данные из таблицы printer
        self.data = self.db_handler.fetch_all_printer_data()
        #print(self.data)
        # Загружаем изображения
        self.prepare_images()

        # Заполняем Treeview данными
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
        # Добавляем данные в Treeview
        for idx, row in enumerate(self.data):
            id, name, date, number = row  # Поменяли порядок элементов в кортеже

            # Добавляем имя заказа с изображением
            name_id = self.tree.insert("", "end", text=name, image=self.name_icon, values=(id,))

            # Добавляем дату как подэлемент к имени заказа
            date_id = self.tree.insert(name_id, "end", text=date, image=self.date_icon, values=(id,))

            # Добавляем номер как подэлемент к дате
            number_id = self.tree.insert(date_id, "end", text=number, image=self.number_icon, values=(id,))

            # Добавляем id как подэлемент к номеру
            self.tree.insert(number_id, "end", text=str(id), image=self.id_icon, values=(id,))

            # Передаем id в функцию show_order_details_in_offset_process
            self.show_order_details_in_offset_process(id)


    
    def delete_selected_job(self):
        # Получаем выделенный заказ
        selected_item = self.tree.selection()
        if selected_item:  # Если что-то выделено
            # Получаем имя заказа из первого столбца
            name = self.tree.item(selected_item, 'text')
            # Удаляем заказ из базы данных
            self.db_handler.delete_print_job(name)
            # Удаляем заказ из Treeview
            self.tree.delete(selected_item)
            # При необходимости выводим сообщение об успешном удалении
            messagebox.showinfo("Успех", "Заказ успешно удален из базы данных.")
        else:
            # Если ничего не выделено, выводим сообщение
            messagebox.showwarning("Предупреждение", "Пожалуйста, выберите заказ для удаления.")


    #def show_order_details_in_offset_process(self):
    #    # Проверяем, что атрибут offset_process определен в arcolad_app
    #    if hasattr(self.arcolad_app, 'offset_process') and self.arcolad_app.offset_process is not None:
    #        # Получаем выделенный заказ
    #        selected_item = self.tree.selection()
    #        if selected_item:  # Если что-то выделено
    #            # Получаем имя заказа из первого столбца
    #            name = self.tree.item(selected_item, 'text')
    #            # Получаем подробности заказа из базы данных
    #            order_details = self.db_handler.fetch_order_details(name)
    #            # Передаем подробности заказа в класс OffsetProcess и заполняем поля
    #            self.arcolad_app.offset_process.fill_fields_with_order_details(order_details)
    #        else:
    #            # Если ничего не выделено, выводим сообщение
    #            messagebox.showwarning("Предупреждение", "Пожалуйста, выберите заказ для просмотра подробностей.")
    #    else:
    #        # Если атрибут offset_process не определен, выводим сообщение об ошибке или просто игнорируем вызов метода
    #        messagebox.showerror("Ошибка", "Не удалось открыть окно Офсетная печать . Пожалуйста, сначала откройте окно Офсетная печать.")
    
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
         
            else:

                # Если ничего не выделено, выводим сообщение
                messagebox.showwarning("Предупреждение", "Пожалуйста, выберите заказ для просмотра подробностей.")


        else:
           # Если атрибут offset_process не определен, выводим сообщение об ошибке или просто игнорируем вызов метода
            messagebox.showerror("Ошибка", "Не удалось открыть окно Офсетная печать . Пожалуйста, сначала откройте окно Офсетная печать.")


    def on_close(self):
        self.f_list_jobs.destroy()
        # Разблокировать кнопку в ArcoladApp
        self.arcolad_app.menu_archive_button.config(state=tk.NORMAL)
        self.arcolad_app.add_job_button.config(state=tk.NORMAL)
        # Сбросить флаг в False
        self.arcolad_app.list_jobs_created  = False
        
