# -*- coding: utf-8 -*-
# pip install PyMuPDF
# pip uninstall reportlab -y
# pip install reportlab==3.6.12

import tkinter as tk
from tkinter import PhotoImage, Canvas, filedialog
from threading import Thread
import time
from datetime import datetime as dt
from PIL import Image, ImageTk, ImageDraw
import fitz  # PyMuPDF
from order_of_colors import OrderOfColors
from job_entry_window import JobEntryWindow
from gradient import Gradient, GradientLabel, GradientButton
from database_handler import DatabaseHandler
from flashing_text import FlashingText
from menu_bar import MenuBar
from tkinter import WORD
from tkinter import END
from tkinter import BOTH
from tooltip import Tooltip
import subprocess
from tkinter import ttk
from ColorManager import ColorSpotManager#рабочий импорт
from list_jobs import ListJobs
from offset_process import OffsetProcess
from list_reports import ListReports
from creat_format import ImageCoverageCalculator

from tkinter import messagebox
#from Color_Manager_test.ColorManager import ColorSpotManager#новый импорт 
#from Color_Manager_test.logger_config import setup_logger#новый импорт

class ArcoladApp:
    def __init__(self):
        self.root = tk.Tk()
        self.menu_bar = MenuBar(self.root, self)
        self.db_handler = DatabaseHandler()
        self.root.img_pdf = PhotoImage(file='./image/pdf_icon.png')
       

        
        
        #self.root.geometry('1290x700')
        # Разворачиваем окно на полный экран
        self.root.wm_attributes('-fullscreen', 'false')

        # Обновляем геометрию окна (если нужно)
        self.root.geometry("{0}x{1}+0+0".format(self.root.winfo_screenwidth(), self.root.winfo_screenheight()))
        self.root.resizable(True, True)
        
        self.active_base_entry = None
        self.job_entry_window_created = False  # Флаг для отслеживания создания окна заказа
        self.list_jobs_created = False  # Флаг для отслеживания списка заказов
        self.offset_process_created = False # Флаг для отслеживания офсетного окна
        self.list_reports_created = False # 
        self.create_widgets()
        #self.create_list_jobs()

        # Обновляем отображение окна
        self.root.update_idletasks()

    def open_db_editor(self):
        # Укажите путь к исполняемому файлу вашего приложения для редактирования базы данных
        db_editor_path = r'C:\Program Files\DB Browser for SQLite\DB Browser for SQLite.exe'
        
        # Запуск приложения для редактирования базы данных
        subprocess.run([db_editor_path])


    def create_widgets(self):

        

        # Создание рамки для всего приложения
        self.app_frame = tk.Frame(self.root, bd=2, relief=tk.FLAT)
        self.app_frame.pack(expand=1, fill=BOTH)
        #self.flashing_text = FlashingText(self.app_frame)
        self.add_job = tk.PhotoImage(file='./image/add_folder.png')
        self.save_logo = tk.PhotoImage(file='./image/save_logo.png')
        self.ampg_icon = tk.PhotoImage(file='./image/ampg_icon.png')
        self.kalkulator = tk.PhotoImage(file='./image/kalkulator_icon.png')
        self.offset_logo = tk.PhotoImage(file='./image/offset.png')
        self.info_logo = tk.PhotoImage(file='./image/info.png')
        self.db_sync = tk.PhotoImage(file='./image/db_sync.png')
        self.serch_logo = tk.PhotoImage(file='./image/search.png')
        self.home_logo = tk.PhotoImage(file='./image/home.png')
        self.cmyk_logo = tk.PhotoImage(file='./image/cmyk_logo.png')
        #self.return_logo = tk.PhotoImage(file='./image/return.png')
        self.list_jobs_logo = tk.PhotoImage(file='./image/save_jobs.png')
        self.print_logo = tk.PhotoImage(file='./image/print.png')
        self.archive_logo = tk.PhotoImage(file='./image/menu_archive.png')
        self.format_logo = tk.PhotoImage(file='./image/format-1.png')
        self.document_information_logo = tk.PhotoImage(file='./image/Document Information.png')
        self.app_menu_frame = tk.LabelFrame(self.app_frame, bd=3, text="Приложения", bg="#D1DFDA", relief=tk.FLAT, labelanchor='nw')
        self.app_menu_frame.pack(side="top", fill="x")


        self.home_button = tk.Button(self.app_menu_frame, image=self.home_logo)
        self.home_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.home_button, "Главное окно приложения")
        self.add_job_button = tk.Button(self.app_menu_frame, image=self.add_job, takefocus=True, command=self.create_job_entry_window)
        self.add_job_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.add_job_button, "Новый заказ")
        self.save_button = tk.Button(self.app_menu_frame, image=self.save_logo, takefocus=True)
        self.save_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.save_button, "Сохранить значения")
        self.ampg_button = tk.Button(self.app_menu_frame, image=self.ampg_icon, takefocus=True)
        self.ampg_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.ampg_button, "Наша компания")
        self.kalc_button = tk.Button(self.app_menu_frame, image=self.kalkulator, takefocus=True, command=self.open_calkulator)
        self.kalc_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.kalc_button, "Калькулятор цветов")
        self.offset_button = tk.Button(self.app_menu_frame, image=self.offset_logo, takefocus=True, command=self.create_offset_process_window)
        self.offset_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.offset_button, "Офсетная печать")
        self.info_button = tk.Button(self.app_menu_frame, image=self.info_logo, takefocus=True)
        self.info_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.info_button, "Справка и инструкции")
        self.db_button = tk.Button(self.app_menu_frame, image=self.db_sync, takefocus=True, command=self.open_db_editor)
        self.db_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.db_button, "Редактор базы данных")
        self.serch_button = tk.Button(self.app_menu_frame, image=self.serch_logo, takefocus=True)
        self.serch_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.serch_button, "Поиск")
        self.cmyk_button = tk.Button(self.app_menu_frame, image=self.cmyk_logo, takefocus=True)
        self.cmyk_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.cmyk_button, "Полноцветная печать")
        self.list_jobs_button = tk.Button(self.app_menu_frame, image=self.list_jobs_logo, takefocus=True, command=self.create_list_reports)
        self.list_jobs_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.list_jobs_button, "Отчёты")
        #self.return_button = tk.Button(self.app_menu_frame, image=self.return_logo, takefocus=True)
        #self.return_button.pack(side="left", padx=2)
        #tooltip = Tooltip(self.return_button, "Назад")
        self.print_button = tk.Button(self.app_menu_frame, image=self.print_logo, takefocus=True)
        self.print_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.print_button, "Распечатать на принтере")

        self.menu_archive_button = tk.Button(self.app_menu_frame, image=self.archive_logo, takefocus=True, command=self.create_list_jobs)
        self.menu_archive_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.menu_archive_button, "Заказы архив")

        self.formats_button = tk.Button(self.app_menu_frame, image=self.format_logo, takefocus=True, command=self.open_calculator_format)
        self.formats_button.pack(side="left", padx=2)
        tooltip = Tooltip(self.formats_button, "Листовые форматы бумаги")

        self.document_information_button = tk.Button(self.app_menu_frame, image = self.document_information_logo, takefocus=True)
        self.document_information_button.pack(side='left', padx=2)

        self.current_time_label = tk.Label(self.app_menu_frame, text="", font=("Helvetica", 16), bg="#D1DFDA")
        self.current_time_label.pack(side="right", pady=10)
        tooltip = Tooltip(self.current_time_label, "Текущее время")
   

        # Создание PanedWindow с применением стиля
        self.work_aria_frame = tk.PanedWindow(self.app_frame, orient=tk.HORIZONTAL, sashwidth=2,
        bg="gray", sashpad=3, sashrelief=tk.FLAT, handlesize=3)
        self.work_aria_frame.pack(expand=True, fill=tk.BOTH)


        # Add these lines to initialize start_x and start_y
        self.start_x = None
        self.start_y = None
        
        # Создаем Frame для левой области
        left_frame = tk.Frame(self.work_aria_frame, bd=0, relief=tk.FLAT, width=700)
        self.work_aria_frame.add(left_frame, minsize=200)
        

        v_scrollbar_left = tk.Scrollbar(left_frame, orient="vertical")
        v_scrollbar_left.pack(side="right", fill="y")

        # Create horizontal scrollbar for left frame
        h_scrollbar_left = tk.Scrollbar(left_frame, orient="horizontal")
        h_scrollbar_left.pack(side="bottom", fill="x")

        # Create Canvas for left frame with scrollbars
        canvas_left = tk.Canvas(left_frame, yscrollcommand=v_scrollbar_left.set, xscrollcommand=h_scrollbar_left.set, bd=2, bg='light green', scrollregion=(0, 0, 1800, 2200))
        canvas_left.pack(side="left", fill=tk.BOTH, expand=True)

        # Configure scrollbars for left frame
        v_scrollbar_left.config(command=canvas_left.yview)
        h_scrollbar_left.config(command=canvas_left.xview)

        # Create Frame for the content of the left frame
        self.inner_frame_left = tk.Frame(canvas_left, bd=0, relief=tk.FLAT)
        canvas_left.create_window((0, 0), window=self.inner_frame_left, anchor="nw")
        

        # Create right frame
        right_frame = tk.Frame(self.work_aria_frame, bd=0, relief=tk.FLAT)
        self.work_aria_frame.add(right_frame, minsize=200)

        self.work_aria_frame.sash_place(0, 1100, 500)

        #self.work_aria_frame.paneconfigure(left_frame, minsize=int(self.app_frame.winfo_width() * 2 / 3))
        # Create vertical scrollbar for right frame
        v_scrollbar_right = tk.Scrollbar(right_frame, orient="vertical")
        v_scrollbar_right.pack(side="right", fill="y")

        # Create horizontal scrollbar for right frame
        h_scrollbar_right = tk.Scrollbar(right_frame, orient="horizontal")
        h_scrollbar_right.pack(side="bottom", fill="x")

        # Create Canvas for right frame with scrollbars
        canvas_right = tk.Canvas(right_frame, yscrollcommand=v_scrollbar_right.set, xscrollcommand=h_scrollbar_right.set, bg='#E4CFCF', scrollregion=(0, 0, 2800, 3200))
        canvas_right.pack(side="right", fill=tk.BOTH, expand=True)

        # Configure scrollbars for right frame
        v_scrollbar_right.config(command=canvas_right.yview)
        h_scrollbar_right.config(command=canvas_right.xview)


        # Create Frame for the content of the right frame
        self.inner_frame_right = tk.Frame(canvas_right, bd=0, relief=tk.FLAT)
        self.inner_frame_right.pack(side="right", fill="x", expand=True)  # Изменение параметров pack
        canvas_right.create_window((0, 0), window=self.inner_frame_right, anchor="nw")
        

        # Bind mouse events for dragging
        self.work_aria_frame.bind("<B1-Motion>", lambda event: self.drag(event, canvas_left, canvas_right, v_scrollbar_left, h_scrollbar_left, left_frame, right_frame))

    def drag(self, event, target_canvas, source_canvas, v_scrollbar, h_scrollbar, left_frame, right_frame):
        if self.start_x is None or self.start_y is None:
            self.start_x = event.x
            self.start_y = event.y
            return

        delta_x = target_canvas.canvasx(event.x) - target_canvas.canvasx(self.start_x)
        delta_y = target_canvas.canvasy(event.y) - target_canvas.canvasy(self.start_y)

        # Update the horizontal scrollbar
        h_scrollbar.set(target_canvas.xview()[0], target_canvas.xview()[1])
        source_canvas.xview_scroll(int(delta_x), "units")

        # Update the vertical scrollbar
        v_scrollbar.set(target_canvas.yview()[0], target_canvas.yview()[1])
        source_canvas.yview_scroll(int(delta_y), "units")

        # Update the starting point for the next drag event
        self.start_x = event.x
        self.start_y = event.y

    
   
    def create_job_entry_window(self):
        #print(f"Creating job entry window. job_entry_window_created: {self.job_entry_window_created}")
        if not self.job_entry_window_created:
            
            job_entry_window = JobEntryWindow(self.inner_frame_left, self, self.root)

                  
            # Устанавливаем флаг в True
            self.job_entry_window_created = True

            # Заблокировать кнопку "Новый заказ"
            self.add_job_button.config(state=tk.DISABLED)
            self.menu_archive_button.config(state=tk.DISABLED)
            # Установить цвет фона Canvas
            self.inner_frame_left.config(bg='light green')
            self.inner_frame_left.update_idletasks()  # Обновить виджет для применения цвета

    def create_list_jobs(self):
        #print(f"Creating list jobs. list_jobs_created: {self.list_jobs_created}")
        if not self.list_jobs_created:
            #print("Parent frame contents:", self.inner_frame_right.winfo_children())  # Вывод содержимого родительского фрейма
            self.list_jobs = ListJobs(self.inner_frame_right, self)
            
            self.list_jobs_created = True
            # Заблокировать кнопку "Новый заказ"
            self.add_job_button.config(state=tk.DISABLED)
            # Заблокировать кнопку "Список заказов"
            self.menu_archive_button.config(state=tk.DISABLED)

            # Установить цвет фона Canvas
            self.inner_frame_right.config(bg='#E4CFCF')
            self.inner_frame_right.update_idletasks()
    
    def create_offset_process_window(self):
        if not self.offset_process_created:
            # Создаем экземпляр класса OffsetProcess
            self.offset_process = OffsetProcess(self.inner_frame_left, self)

            # Устанавливаем флаг в True
            self.offset_process_created = True
        
            # Заблокировать кнопку офсетная печать
            self.offset_button.config(state=tk.DISABLED)

            # Заблокировать кнопку "Новый заказ"
            self.add_job_button.config(state=tk.DISABLED)
    
            # Установить цвет фона Canvas
            self.inner_frame_left.config(bg='light green')
            self.inner_frame_left.update_idletasks()  # Обновить виджет для применения цвета

    def create_list_reports(self):
        if not self.list_reports_created:
            # Создаем экземпляр класса ListReports
            self.list_reports = ListReports(self.inner_frame_left, self)

            # Устанавливаем флаг в True
            self.list_reports_created = True

            self.list_jobs_button.config(state=tk.DISABLED)
            # Установить цвет фона Canvas
            self.inner_frame_left.config(bg='light green')
            self.inner_frame_left.update_idletasks()  # Обновить виджет для применения цвета



    def open_calkulator(self):
        self.kalc_button.config(state=tk.DISABLED)
        calculator = ColorSpotManager(self.root, self.kalc_button)
       
    def update_current_time(self):
        current_time = time.strftime("%d.%m.%Y     %H:%M:%S")
        self.current_time_label.config(text=current_time)
        self.root.after(1000, self.update_current_time)  # Обновление каждую секунду
        tooltip = Tooltip(self.current_time_label, "Текущее время")

    def open_calculator_format(self):
        # Создаем новое окно для калькулятора
        calculator_window = tk.Toplevel(self.root)
        ImageCoverageCalculator(calculator_window)
   
    
    def run(self):
        self.root.title("AMPG-Главный экран")
        self.root.iconbitmap('./image/ampg.ico')
        self.root.state('zoomed')
        # Make the window initially fullscreen
        self.root.attributes('-fullscreen', True)
        self.root.attributes('-toolwindow', True)
        self.root.attributes('-topmost', False)
        self.update_current_time()  # Начать обновление времени
        self.root.mainloop()

if __name__ == '__main__':
    arcolad = ArcoladApp()
    arcolad.run()   
    
