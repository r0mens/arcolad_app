# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk
from gradient import Gradient, GradientLabel, GradientButton
from tkinter import PhotoImage, Canvas, filedialog
import time
import fitz  # PyMuPDF
from datetime import datetime as dt
from tooltip import Tooltip
from tkinter import messagebox
from tkinter import *
from PIL import Image, ImageTk, ImageDraw
import os
from tkinter import Toplevel, Listbox, Frame, Label, Entry, Button, Scrollbar, EXTENDED, END
from order_of_colors import OrderOfColors  # Импортируем класс OrderOfColors из другого файла
from database_handler import DatabaseHandler
from datetime import datetime


class JobEntryWindow:
    def __init__(self, parent_frame, arcolad_app, master):
        self.arcolad_app = arcolad_app  # Сохраняем ссылку на ArcoladApp
        self.db_handler = DatabaseHandler()
        #self.current_page = 0
        self.scale_factor = 1.0  # Добавляем инициализацию scale_factor
        self.scale_factor_default = 1.0  # Значение по умолчанию для масштабного коэффициента
        self.pdf_document = None
        self.master = master  # Добавляем атрибут master
        self.popup_window = None  # Сначала устанавливаем значение None
        self.popup_window_created = False  # Добавляем флаг для отслеживания создания всплывающего окна
        #Основной фрейм создания заказа
        self.f_job = tk.LabelFrame(parent_frame, text="Создание нового заказа", bd=5, font=("Arial", 13, "bold"), relief=tk.FLAT, labelanchor='n')
        self.f_job.pack(expand=True, fill="both", ipadx=15, ipady=15)
        

        #Фрейм для названия номера и даты заказа
        self.name_number_f = tk.Frame(self.f_job, bd=2, relief=tk.FLAT)
        self.name_number_f.grid(row=0, column=0, columnspan=4, padx=5, pady=25, sticky=tk.W)
        #Надпись названия заказа
        gradient = Gradient(start_color=(120, 175, 235), end_color=(248, 247, 250))
        gradient_label_name_job = GradientLabel(self.name_number_f, width=150, height=15, font=("Helvetica", 10, "bold"), text="Название заказа:", gradient=gradient)
        gradient_label_name_job.pack(side="left", ipadx=2, ipady=2, padx=2, anchor='w')
        # Поле ввода названия заказа
        self.entry_name_job = tk.Entry(self.name_number_f, width=30, font=("Helvetica", 10, "bold"), insertwidth=3)
        self.entry_name_job.pack(side="left", ipadx=2, ipady=2, padx=4)
        self.setup_validation(self.entry_name_job, 100)

        gradient_label_number_job = GradientLabel(self.name_number_f, width=60, height=15, font=("Helvetica", 10, "bold"), text="Заказ №:", gradient=gradient)
        gradient_label_number_job.pack(side="left", ipadx=2, ipady=2, padx=2)
        self.entry_number_job = tk.Entry(self.name_number_f, width=10, font=("Helvetica", 10, "bold"), insertwidth=3)
        self.entry_number_job.pack(side="left", ipadx=2, ipady=2, padx=4)
        self.setup_validation(self.entry_number_job, 10)

        gradient_calendar_bt = GradientButton(self.name_number_f, width=57, height=15, text='Дата:➡', font=("Helvetica", 10, "bold"),
                                gradient=gradient, command=self.insert_date)
        gradient_calendar_bt.pack(side="left", ipadx=2, ipady=2, padx=2)
        tooltip = Tooltip(gradient_calendar_bt, "Текущая дата")

        self.entry_dt = tk.Entry(self.name_number_f, width=10, font=("Helvetica", 10, "bold"), insertwidth=3)
        self.entry_dt.pack(side="left", ipadx=2, ipady=2, padx=4)
        self.setup_validation(self.entry_dt, 10)
        
        self.paper_count_f = tk.Frame(self.f_job, bd=2, relief=tk.FLAT)
        self.paper_count_f.grid(row=1, column=0, columnspan=4, sticky=tk.W, padx=5, pady=5)

        gradient_label_material_job = GradientLabel(self.paper_count_f, width=150, height=15, font=("Helvetica", 10, "bold"), text="Материал(название):", gradient=gradient)
        gradient_label_material_job.pack(side="left", ipadx=2, ipady=2, padx=2)
        
        # Создайте Combobox

        
        self.materials = self.db_handler.fetch_all_materials()  
        self.combobox_material_job = ttk.Combobox(self.paper_count_f, values=self.materials, width=28, height=15)
        #self.combobox_material_job['style'] = 'Custom.TCombobox'  # Установка стиля
        self.combobox_material_job['font'] = ('Helvetica', 10, 'bold')  # Установка шрифта
        self.combobox_material_job.pack(side='left', ipadx=2, ipady=2, padx=4)
        #Создаём виджеты для ввода даты
        #self.calendar = tk.PhotoImage(file='./image/calendar.png')
        
        gradient_label_paper_count = GradientLabel(self.paper_count_f, width=50, height=15, font=("Helvetica", 10, "bold"), text="Тираж", gradient=gradient)
        gradient_label_paper_count.pack(side="left", ipadx=2, ipady=2, padx=2)

        self.entry_paper_count = tk.Entry(self.paper_count_f,  font=("Helvetica", 10, "bold"), width=10, insertwidth=3)
        self.entry_paper_count.pack(side="left", ipadx=2, ipady=2, padx=4)
        self.setup_validation(self.entry_paper_count, 10)

        self.select_button = tk.Button(self.paper_count_f, command=self.open_pdf)
        self.select_button.image = tk.PhotoImage(file='./image/pdf_icon.png')
        self.select_button.config(image=self.select_button.image)
        self.select_button.pack(side="left", ipadx=2, ipady=2, padx=2)

        #Путь к макету pdf
        self.filepath_field_f = tk.LabelFrame(self.f_job, text='Путь к макету pdf_document, оборудование', bd=0, fg='red', font=("Helvetica", 10, "bold"), relief="solid", labelanchor='n')
        self.filepath_field_f.grid(row=2, column=0, columnspan=2, sticky=tk.W+tk.E, padx=5, pady=5)
        
        self.filepath_field = tk.Entry(self.filepath_field_f,  width=60, font=("Helvetica", 10, "normal"))
        self.filepath_field.pack(side="left", ipadx=2, ipady=2, padx=2, pady=2)
        
        gradient_label_machine = GradientLabel(self.filepath_field_f, text="Машина:", width=60, height=15, font=("Helvetica", 10, "bold"), gradient=gradient)
        gradient_label_machine.pack(side="left", ipadx=2, ipady=2)


        self.machines = self.db_handler.fetch_all_machines()
        self.combobox_machines = ttk.Combobox(self.filepath_field_f, values=self.machines, width=28, height=15)
        self.combobox_material_job['style'] = 'Custom.TCombobox' 
        self.combobox_machines['font'] = ('Helvetica', 10, 'bold')  
        self.combobox_machines.pack(side='left', ipadx=2, ipady=2, padx=4)
       
        self.f_paper_thickness_density = tk.LabelFrame(self.f_job, text="Толщина, еденицы измерения, плотность материала и формат материала", bd=1, fg='red', font=("Helvetica", 10, "bold"), relief="solid", labelanchor='n')
        self.f_paper_thickness_density.grid(row=3, column=0, columnspan=2, sticky=tk.W+tk.E, padx=5, pady=5)
        
        self.thickness_density_f = tk.Frame(self.f_paper_thickness_density, relief=tk.FLAT)
        self.thickness_density_f.pack(side="left", padx=2, pady=2, expand=1, fill='x')

        self.l_thickness = tk.Label(self.thickness_density_f, height=15)
        self.l_thickness.image = tk.PhotoImage(file='./image/thickness.png')
        self.l_thickness.config(image=self.l_thickness.image)
        self.l_thickness.pack(side="left", ipadx=2, ipady=2, padx=2)
        tooltip = Tooltip(self.l_thickness, "Толщина материала")

        # Создайте Combobox
        thickness_value = ["мм", "μ"]  # Замените на ваши реальные материалы (подключить склад)
        self.combobox_thickness_job = ttk.Combobox(self.thickness_density_f, values=thickness_value, width=3, height=15, font=("Helvetica", 10, "bold"), justify=tk.CENTER)
        self.combobox_thickness_job.pack(side="left", ipadx=2, ipady=2, padx=2)
        self.setup_validation(self.combobox_thickness_job, 2)
        tooltip = Tooltip(self.combobox_thickness_job, "μ-микрон 1/1000мм.")
        # Установите значение по умолчанию
        self.combobox_thickness_job.set("мм")
        # Добавьте обработчик события изменения Combobox
        self.combobox_thickness_job.bind("<<ComboboxSelected>>", self.update_thickness_entry)

        self.entry_thickness_job = tk.Entry(self.thickness_density_f, width=5,  font=("Helvetica", 10, "bold"), justify=tk.CENTER)
        self.entry_thickness_job.pack(side="left", ipadx=2, ipady=2, padx=2)
       
        self.setup_validation(self.entry_thickness_job, 5)

        gradient_label_paper_density = GradientLabel(self.thickness_density_f, text="г/м²➡",width=38, height=15, font=("Helvetica", 12, "bold"), gradient=gradient)
        gradient_label_paper_density.pack(side="left", ipadx=2, ipady=2, padx=2)
        tooltip = Tooltip(gradient_label_paper_density, "Плотность материала")

        self.entry_density = tk.Entry(self.thickness_density_f, width=4,  font=("Helvetica", 10, "bold"), justify=tk.CENTER)
        self.entry_density.pack(side="left", ipadx=5, ipady=2, padx=2)
        self.setup_validation(self.entry_density, 4)

        self.f_paper_format = tk.Frame(self.f_paper_thickness_density, relief=tk.FLAT)
        self.f_paper_format.pack(side="left", ipadx=2, ipady=2, padx=2, pady=2, expand=1, fill='x')
        tooltip = Tooltip(self.f_paper_format, "Формат. 1е-значение - направление волокна(бумаги)")

        gradient_button_paper_format = GradientButton(self.f_paper_format, width=230, height=15, font=("Helvetica", 10, "bold"), text="Формат бумаги/картона ➡", gradient=gradient)
        gradient_button_paper_format.pack(side="left", ipadx=2, ipady=2, padx=2, pady=2)

        self.paper_format_before_x = tk.Entry(self.f_paper_format, width=4, font=("Helvetica", 10, "bold"))
        self.paper_format_before_x.pack(side="left", ipadx=2, ipady=2)
        self.setup_validation(self.paper_format_before_x, 4)

        gradient_label_paper_format_x = GradientLabel(self.f_paper_format, text="X",width=5, height=15, font=("Helvetica", 12, "bold"), gradient=gradient)
        gradient_label_paper_format_x.pack(side="left", ipadx=2, ipady=2, padx=2)

        self.paper_format_after_x = tk.Entry(self.f_paper_format, width=4, font=("Helvetica", 10, "bold"))
        self.paper_format_after_x.pack(side="left", ipadx=2, ipady=2, padx=2)
        self.setup_validation(self.paper_format_after_x, 4)

        gradient_label_paper_format_mm = GradientLabel(self.f_paper_format, text="мм.", width=50, height=15, font=("Helvetica", 10, "bold"), gradient=gradient)
        gradient_label_paper_format_mm.pack(side="left", ipadx=2, ipady=2, padx=2)
        
        #Печатные формы формат и количество, материал
        self.plate_arials = tk.LabelFrame(self.f_job, text="Печатные формы",  bd=1, fg='red', font=("Helvetica", 10, "bold"), relief="solid", labelanchor='n')
        self.plate_arials.grid(row=4, column=0, columnspan=2, sticky=tk.W+tk.E, padx=5, pady=5)

        label_plates_format = GradientLabel(self.plate_arials, width=250, height=30,  text="Размер печатной формы ➡ ", 
            font=("Helvetica", 10, "bold"), gradient=gradient)
        label_plates_format.pack(side="left", ipadx=2, ipady=2)

        self.plates_format_before_x = tk.Entry(self.plate_arials, width=4, font=("Helvetica", 10, "bold"))
        self.plates_format_before_x.pack(side="left", ipadx=2, ipady=2)
        self.setup_validation(self.plates_format_before_x, 4)

        gradient_label_plate_format_x = GradientLabel(self.plate_arials, text="X",width=5, height=15, font=("Helvetica", 12, "bold"), gradient=gradient)
        gradient_label_plate_format_x.pack(side="left", ipadx=2, ipady=2, padx=2)

        self.plates_format_after_x = tk.Entry(self.plate_arials, width=4, font=("Helvetica", 10, "bold"))
        self.plates_format_after_x.pack(side="left", ipadx=2, ipady=2, padx=2)
        self.setup_validation(self.plates_format_after_x, 4)

        gradient_label_plate_format_mm = GradientLabel(self.plate_arials, text="мм.", width=50, height=15, font=("Helvetica", 10, "bold"), gradient=gradient)
        gradient_label_plate_format_mm.pack(side="left", ipadx=2, ipady=2, padx=2)

        gradient_label_plate_count = GradientLabel(self.plate_arials, text="Количество форм ➡", width=150, height=15, font=("Helvetica", 10, "bold"), gradient=gradient)
        gradient_label_plate_count.pack(side="left", ipadx=5, ipady=2, padx=5)

        self.plate_count_entry = tk.Entry(self.plate_arials, width=2, font=("Helvetica", 10, "bold"))
        self.plate_count_entry.pack(side="left", ipadx=2, ipady=2)
        self.setup_validation(self.plate_count_entry, 2)

        gradient_label_plate_pices = GradientLabel(self.plate_arials, text="шт.", width=50, height=15, font=("Helvetica", 10, "bold"), gradient=gradient)
        gradient_label_plate_pices.pack(side="left", ipadx=2, ipady=2, padx=2)

        #Порядок наложения цветов
        self.order_of_colors_f = tk.LabelFrame(self.f_job, text="Порядок наложения цветов", bd=1, fg='red', font=("Helvetica", 10, "bold"), relief="solid", labelanchor='n')
        self.order_of_colors_f.grid(row=5, column=0, columnspan=4, padx=5, pady=5, sticky=tk.W+tk.E)

        self.button_orders_of_colors = tk.Button(self.order_of_colors_f)#, command=self.open_popup
        self.button_orders_of_colors.image = tk.PhotoImage(file='./image/print_aria.png')
        self.button_orders_of_colors.config(image=self.button_orders_of_colors.image)
        self.button_orders_of_colors.pack(side="left", ipadx=2, ipady=2)
        self.button_orders_of_colors.bind("<Button-1>", self.open_popup)
        tooltip = Tooltip(self.button_orders_of_colors, text='Порядок наложения цветов')

        self.label_show_update_of_colors = tk.Label(self.order_of_colors_f, text="Редактировать порядок наложения цветов", font=("Arial", 12, "bold"))
        self.label_show_update_of_colors.pack(side="left", ipadx=2, ipady=2)
        self.label_show_update_of_colors.bind("<Button-1>", self.on_label_click)
        tooltip = Tooltip(self.label_show_update_of_colors, text='Редактировать порядок наложения цветов')
        
        

        self.canvas_prev_f = tk.LabelFrame(self.f_job, text="Предпросмотр файла", bd=1, fg='red', font=("Helvetica", 10, "bold"), relief="solid", labelanchor='n')
        self.canvas_prev_f.grid(row=6, column=0, columnspan=2, sticky=tk.W+tk.E, padx=5, pady=5)

         # Create canvas for displaying images
        self.canvas_show_pdf = Canvas(self.canvas_prev_f, width=600, height=300, bg='light green')
        self.canvas_show_pdf.pack(side="left", ipadx=2, ipady=2)
        
        self.scrollbar = ttk.Scrollbar(self.canvas_prev_f, orient=tk.VERTICAL, command=self.canvas_show_pdf.yview)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        # Create buttons for zooming
        self.tools_canvas_f = tk.Frame(self.canvas_prev_f, bd=1, relief=tk.FLAT)
        self.tools_canvas_f.pack(side="left", ipadx=2, ipady=2)

        self.zoom_in_button = tk.Button(self.tools_canvas_f, command=self.zoom_in)
        self.zoom_in_button.image = tk.PhotoImage(file='./image/zoom_in.png')
        self.zoom_in_button.config(image=self.zoom_in_button.image)
        self.zoom_in_button.pack(side="top", ipadx=2, ipady=2)

        
        self.zoom_out_button = tk.Button(self.tools_canvas_f, command=self.zoom_out)
        self.zoom_out_button.image = tk.PhotoImage(file='./image/zoom_out.png')
        self.zoom_out_button.config(image=self.zoom_out_button.image)
        
        self.zoom_out_button.pack(side="bottom", ipadx=2, ipady=2)

     
        gradient_cancel_button = GradientButton(self.f_job, width=150, height=15, font=("Helvetica", 10, "bold"), text="Отменить", gradient=gradient, command=self.cancel_job)
        gradient_cancel_button.grid(row=7, column=1, padx=5, pady=20)
        gradient_save_button = GradientButton(self.f_job, width=150, height=15, font=("Helvetica", 10, "bold"), text="Сохранить", gradient=gradient, command=self.save_job)
        gradient_save_button.grid(row=7, column=0, padx=5, pady=20)

            # Получаем выбранную машину
        self.combobox_machines.bind("<<ComboboxSelected>>", self.on_machine_select)
         # Configure the canvas
        self.canvas_show_pdf.configure(yscrollcommand=self.scrollbar.set)
        self.canvas_show_pdf.bind('<Configure>', self.on_canvas_resize)

        # Store references to images to prevent garbage collection
        self.image_refs = []
    def on_canvas_resize(self, event):
        self.canvas_show_pdf.config(scrollregion=self.canvas_show_pdf.bbox("all"))

    def on_machine_select(self, event):
        selected_machine = self.combobox_machines.get()
        if selected_machine:
            plates_format = self.db_handler.get_plates_format_for_machine(selected_machine)
            if plates_format and 'X' in plates_format:
                plates_before, plates_after = plates_format.split('X')
                self.plates_format_before_x.delete(0, tk.END)
                self.plates_format_before_x.insert(0, plates_before)
                self.plates_format_after_x.delete(0, tk.END)
                self.plates_format_after_x.insert(0, plates_after)
            else:
                # Обработка случая, когда формат формы не найден или не содержит 'X'
                pass  


    def on_label_click(self, event):
        self.create_popup_window(event)
        self.search_and_display_colors()

    def search_and_display_colors(self):
        entry_values = self.entry_name_job.get()
        folder_path = "./order_of_colors"
        filename = os.path.join(folder_path, entry_values + ".txt")
        
        if os.path.exists(filename):
            # Файл существует, читаем его содержимое
            with open(filename, 'r') as f:
                colors = f.read().splitlines()
            # Выводим содержимое файла в метку
            self.label_show_update_of_colors.config(text=", ".join(colors))
        else:
            # Файл не существует, очищаем метку
            self.label_show_update_of_colors.config(text="")
    
    

    def open_popup(self, event):
        if not self.popup_window_created:
            self.create_popup_window(event)
            self.popup_window_created = True
            self.master.update_idletasks()

    def create_popup_window(self, event):
        self.popup_window = OrderOfColors(self.master, self.entry_name_job.get())

        self.popup_window_created = False
        self.master.update_idletasks()

    def close_popup(self, event):
        if self.popup_window:
            self.popup_window.destroy()
            self.popup_window = None

            #self.popup_window_created = False  # Сбрасываем флаг после закрытия окна
            #self.popup_window_created = True   # Устанавливаем флаг в True после создания окна
            self.master.update_idletasks()
    def open_pdf(self):
        pdf_file_path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
        self.pdf_file_path = pdf_file_path  # Обновляем атрибут pdf_file_path
        self.filepath_field.delete(0, END)
        self.filepath_field.insert(0, pdf_file_path)

        self.entry_name_job.delete(0, END)
        filename, _ = os.path.splitext(os.path.basename(pdf_file_path))
        self.entry_name_job.insert(0, filename if pdf_file_path else "")
        if pdf_file_path:
            self.show_pdf_on_canvas()  # Вызываем без аргументов

    
    def show_pdf_on_canvas(self, scale_factor=None):
       
        if not hasattr(self, "pdf_file_path"):
            return  # Если путь к файлу PDF не определен, выходим из функции

        doc = fitz.open(self.pdf_file_path)

        # Установите максимальные размеры холста
        max_canvas_width = 800
        max_canvas_height = 400
        y_position = 0  # Начальная позиция по оси Y на холсте
        # Удаление предыдущего изображения, если оно существует
        if hasattr(self, "image_item"):
            self.canvas_show_pdf.delete(self.image_item)

        for i in range(doc.page_count):
            page = doc.load_page(i)
            pix = page.get_pixmap()

            pil_img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            pil_img = pil_img.convert("RGBA")

            # Масштабируйте изображение пропорционально
            img_width, img_height = pil_img.size
            if scale_factor is None:
                scale_factor = self.scale_factor_default
            new_width = int(img_width * scale_factor)
            new_height = int(img_height * scale_factor)
            pil_img = pil_img.resize((new_width, new_height))

            # Convert PIL image to Tkinter PhotoImage
            tk_image = ImageTk.PhotoImage(pil_img)

            # Display the image on the canvas
            canvas_image_item = self.canvas_show_pdf.create_image(0, 0, anchor=tk.NW, image=tk_image)
            #self.canvas_show_pdf.image = tk_image  # Keep a reference to prevent garbage collection
            #self.image_item = canvas_image_item  # Set the image_item attribute
            self.image_refs.append(tk_image)  # Keep a reference to prevent garbage collection
            y_position += new_height + 10  # Обновляем y_position для следующей страницы

            # Bind mouse events to the canvas for moving the image
            self.canvas_show_pdf.bind("<ButtonPress-1>", self.on_canvas_click)
            self.canvas_show_pdf.bind("<B1-Motion>", self.on_canvas_drag)
        

        
    def zoom_in(self):
        if not hasattr(self, "pdf_file_path"):        
            return  # Если путь к файлу PDF не определен, выходим из функции
        # Увеличение масштабного коэффициента на 10%
        self.scale_factor *= 1.1       
        # Повторное отображение PDF с новым масштабом
        self.show_pdf_on_canvas(self.scale_factor)
    

    def zoom_out(self):
        if not hasattr(self, "pdf_file_path"):
            return  # Если путь к файлу PDF не определен, выходим из функции

        # Уменьшение масштабного коэффициента на 10%
        self.scale_factor *= 0.9
   
        # Повторное отображение PDF с новым масштабом
        self.show_pdf_on_canvas(self.scale_factor)

       

    
    



    def on_canvas_click(self, event):
        self.start_x = event.x
        self.start_y = event.y

    def on_canvas_drag(self, event):
        delta_x = event.x - self.start_x
        delta_y = event.y - self.start_y

        #self.canvas_show_pdf.move(self.image_item, delta_x, delta_y)
        self.canvas_show_pdf.move(tk.CURRENT, delta_x, delta_y)

        self.start_x = event.x
        self.start_y = event.y

   

    def update_thickness_entry(self, event):
        # Получите выбранное значение из Combobox
        selected_unit = self.combobox_thickness_job.get()

        # Получите текущее значение из Entry
        current_value = self.entry_thickness_job.get()

        # Пересчитайте в микроны, если выбраны миллиметры
        try:
            if selected_unit == "мм":
                value_in_microns = float(current_value) / 1000
                self.entry_thickness_job.delete(0, tk.END)
                self.entry_thickness_job.insert(0, f"{value_in_microns:.3f}")
                #self.setup_validation(self.entry_thickness_job, 5)
            else:
                # Если выбраны микроны, пересчитайте в миллиметры
                value_in_millimeters = float(current_value) * 1000
                self.entry_thickness_job.delete(0, tk.END)
                self.entry_thickness_job.insert(0, f"{value_in_millimeters:.0f}")
                #self.setup_validation(self.entry_thickness_job, 5)
        except ValueError:
            # Обработайте случай, когда ввод некорректен
            pass

    def insert_date(self):
        # Get the current date and insert it into the Entry
        current_date = dt.now().date()
        formatted_date = current_date.strftime('%d.%m.%Y')
        self.entry_dt.insert(0, formatted_date)
        self.entry_dt.focus_set()  # Set focus on the date entry
        return formatted_date  # Возвращаем форматированную дату


    def validate_date(self, new_text):
        # Validate date format (dd.mm.yyyy)
        return re.match(r'^\d{1,2}\.\d{1,2}\.\d{4}$', new_text) is not None 

    def save_paper_format(self):
        # Concatenate the values entered before and after 'X' and save to the database...
        before_x = self.paper_format_before_x.get()
        after_x = self.paper_format_after_x.get()
        paper_format = f"{before_x}X{after_x}"
        return paper_format
        

    def save_plates_format(self):
        # Concatenate the values entered before and after 'X' and save to the database...
        plates_before = self.plates_format_before_x.get()
        plates_after = self.plates_format_after_x.get()
        plates_format = f"{plates_before}X{plates_after}" 
        return plates_format
        

    def save_job(self):
        # Add code to save job details to the database...
        name = self.entry_name_job.get()
        number = self.entry_number_job.get()
        date = self.entry_dt.get()
        machine = self.combobox_machines.get()
        material = self.combobox_material_job.get()
        paper_format = self.save_paper_format()
        count_sheets = self.entry_paper_count.get()
        paper_thickness = self.entry_thickness_job.get()
        paper_density = self.entry_density.get()
        count_plates = self.plate_count_entry.get()
        plates_format = self.save_plates_format()
        count_colors_names = self.label_show_update_of_colors.cget("text")
        description = " без дополнения"
        pdf_content = self.filepath_field.get()

    
      
        
        # Проверяем, пустое ли name
        if not name:
            # Отображаем диалоговое окно с предупреждением
            answer = messagebox.askyesno("Предупреждение", "Название заказа не заполнено. Хотите использовать значение по умолчанию?")
            if answer:
                # Если пользователь согласился использовать значение по умолчанию, генерируем новое имя с префиксом 'D' и текущим временем
                current_time = datetime.now().strftime('%H%M%S')
                name = 'D' + current_time
            else:
                # Если пользователь отказался         
                return

        # Вставляем данные в базу данных
        self.db_handler.insert_print_job(name, date, number, machine, material, paper_format, count_sheets, paper_thickness,
                             paper_density, count_plates, plates_format, count_colors_names, description, pdf_content)
   
        # Закрываем соединение с базой данных
        self.db_handler.close_connection()                  

        # Отображаем сообщение об успешном сохранении
        messagebox.showinfo("Сохранение", "Данные сохранены в базе данных")
        
        # Удалить фрейм
        self.f_job.destroy()

        # Разблокировать кнопку в ArcoladApp
        self.arcolad_app.add_job_button.config(state=tk.NORMAL)
        self.arcolad_app.menu_archive_button.config(state=tk.NORMAL)
        # Сбросить флаг в False
        self.arcolad_app.job_entry_window_created = False

    def cancel_job(self):
        self.f_job.destroy()
        # Разблокировать кнопку в ArcoladApp
        self.arcolad_app.add_job_button.config(state=tk.NORMAL)
        self.arcolad_app.menu_archive_button.config(state=tk.NORMAL)
        # Сбросить флаг в False
        self.arcolad_app.job_entry_window_created = False


    def setup_validation(self, widget, max_length, validate_func=None):
        if validate_func is None:
            validate_func = self.validate_entry  # Use default validation if none provided
        validation_cmd = widget.register(lambda P, max_length=max_length: validate_func(P, max_length))
        widget.config(validate="key", validatecommand=(validation_cmd, '%P'))

    def validate_entry(self, new_text, max_length):
        if len(new_text) > max_length:
            # Выводите сообщение об ошибке с информацией о предельной длине символов
            messagebox.showerror("Ошибка", f"Превышена максимальная длина ввода ({max_length} символов)", parent=self.f_job)  # Изменение: добавлен параметр parent
            return False
        return True

