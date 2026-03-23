# pip install pyserial
# pip install openpyxl
# pip install pillow 
# pip install tkcolorpicker
# pip install pyperclip
# pip install reportlab


# pip install 

import sqlite3
import tkinter as tk
from tkinter import *
from tkinter import filedialog
import atexit
import openpyxl
from openpyxl.styles import Border, Side
from openpyxl.styles import Alignment
from PIL import Image, ImageTk, ImageDraw
from tkinter import ttk
from tooltip import Tooltip
from database_handler_manager import DatabaseHandler
import os
from tkinter import messagebox
import serial
import serial.tools.list_ports
from tkcolorpicker import askcolor
import pyperclip
import time
import win32print
import win32api
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from number_keyboard import NumberKeyboard
from text_keyboard import TextKeyboard
from kalc_custom import CalcFunctionsCustom
from decimal import Decimal, InvalidOperation
from text_manager import TextManager
from entry_manager import EntryManager

# 1. Класс SerialConnection
class SerialConnection:
    def __init__(self):
        self.serial_conn = None

    def connect_serial(self, port, baudrate, bytesize, parity, stopbits):
        try:
            self.serial_conn = serial.Serial(port, baudrate, bytesize=bytesize, parity=parity, stopbits=stopbits, timeout=0.3)
            print(f"Connected to port {port} with baudrate {baudrate}, {bytesize} data bits, {parity} parity, and {stopbits} stop bits")
            return True
        except serial.SerialException as e:
            print(f"Failed to connect to port {port}: {e}")
            return False

    def disconnect_serial(self):
        if self.serial_conn is not None:
            self.serial_conn.close()
            self.serial_conn = None
            print("Disconnected from serial port")

# 2. Класс SerialSettingsWindow
class SerialSettingsWindow:
    def __init__(self, root, serial_connection):
        self.root = root
        self.serial_connection = serial_connection
        self.settings_window = tk.Toplevel(root)
        self.settings_window.title("Настройки COM-порта")
        # Делаем окно всегда поверх всех
        self.settings_window.attributes('-topmost', True)
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.settings_window, text="Порт").grid(row=0, column=0)
        tk.Label(self.settings_window, text="Скорость (baudrate)").grid(row=1, column=0)
        tk.Label(self.settings_window, text="Биты данных (bytesize)").grid(row=2, column=0)
        tk.Label(self.settings_window, text="Паритет (parity)").grid(row=3, column=0)
        tk.Label(self.settings_window, text="Стоп-биты (stopbits)").grid(row=4, column=0)

        self.port_var = tk.StringVar()
        self.baudrate_var = tk.IntVar(value=1200)
        self.bytesize_var = tk.IntVar(value=serial.SEVENBITS)
        self.parity_var = tk.StringVar(value=serial.PARITY_ODD)
        self.stopbits_var = tk.DoubleVar(value=serial.STOPBITS_ONE)

        self.update_ports()  # Обновляем список портов

        self.port_menu = ttk.Combobox(self.settings_window, textvariable=self.port_var, values=self.available_ports)
        self.port_menu.grid(row=0, column=1)

        baudrates = [300, 600, 1200, 2400, 4800, 9600, 14400, 19200, 38400, 57600, 115200]
        self.baudrate_menu = ttk.Combobox(self.settings_window, textvariable=self.baudrate_var, values=baudrates)
        self.baudrate_menu.grid(row=1, column=1)

        bytesizes = [serial.FIVEBITS, serial.SIXBITS, serial.SEVENBITS, serial.EIGHTBITS]
        self.bytesize_menu = ttk.Combobox(self.settings_window, textvariable=self.bytesize_var, values=bytesizes)
        self.bytesize_menu.grid(row=2, column=1)

        parities = [serial.PARITY_NONE, serial.PARITY_EVEN, serial.PARITY_ODD, serial.PARITY_MARK, serial.PARITY_SPACE]
        self.parity_menu = ttk.Combobox(self.settings_window, textvariable=self.parity_var, values=parities)
        self.parity_menu.grid(row=3, column=1)

        stopbits = [serial.STOPBITS_ONE, serial.STOPBITS_ONE_POINT_FIVE, serial.STOPBITS_TWO]
        self.stopbits_menu = ttk.Combobox(self.settings_window, textvariable=self.stopbits_var, values=stopbits)
        self.stopbits_menu.grid(row=4, column=1)

        self.connect_button = tk.Button(self.settings_window, text="Подключиться", command=self.connect)
        self.connect_button.grid(row=5, column=0, padx=5, pady=10)
        self.disconnect_button = tk.Button(self.settings_window, text="Отключить", command=self.serial_connection.disconnect_serial)
        self.disconnect_button.grid(row=5, column=1, padx=5, pady=10)

    def update_ports(self):
        ports = serial.tools.list_ports.comports()
        self.available_ports = [port.device for port in ports]

    def connect(self):
        port = self.port_var.get()
        baudrate = self.baudrate_var.get()
        bytesize = self.bytesize_var.get()
        parity = self.parity_var.get()
        stopbits = self.stopbits_var.get()

        if self.serial_connection.connect_serial(port, baudrate, bytesize, parity, stopbits):
            messagebox.showinfo("Успех", f"Подключено к {port}")
        else:
            messagebox.showerror("Ошибка", f"Не удалось подключиться к {port}")

# 3. Класс MenuBar
class MenuBar:
    def __init__(self, root, app):
        self.root = root
        self.app = app
        self.serial_connection = SerialConnection()

        # Создаем меню и привязываем его к атрибуту
        self.menubar = tk.Menu(root)

        file_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Файл", menu=file_menu)

        format_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Цветовые палитры", menu=format_menu)

        com_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Подключение весов", menu=com_menu)

        help_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Помощь", menu=help_menu)

        file_menu.add_command(label="Изменить", command=self.dummy_command)
        file_menu.add_command(label="Вставить", command=self.dummy_command)
        file_menu.add_command(label="Сохранить", command=self.dummy_command)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.app.on_close)

        self.palettes = {"Pantone® библиотека": "Pantone", "Палитры RAL": "RAL", "Свои цвета: flexo": "Flexo", "Свои цвета: офсет": "Custom"}
        self.selected_palette = tk.StringVar()
        self.selected_palette.set("Pantone")

        for palette in self.palettes:
            format_menu.add_radiobutton(label=palette, variable=self.selected_palette, value=self.palettes[palette], command=self.update_palettes)

        com_menu.add_command(label="COM-ports", command=self.open_serial_settings)

        help_menu.add_command(label="Инструкция пользователя", command=self.dummy_command)
        help_menu.add_command(label="Связь с разработчиками", command=self.dummy_command)
        help_menu.add_separator()
        help_menu.add_command(label="Справка", command=self.dummy_command)

    def update_palettes(self):
        selected_palette = self.selected_palette.get()
        print(f"Selected palette: {selected_palette}")
        # Обновляем текст метки в основном приложении
        if selected_palette == "Pantone":
            self.app.update_label_text("Pantone® : ")
        elif selected_palette == "Custom":
            self.app.update_label_text("Офсетные цвета:")
            self.app.show_all_custom_colors()
        elif selected_palette == "Flexo":
            self.app.update_label_text("Флексо цвета:")

    def dummy_command(self):
        print("This is a dummy command.")

    def open_serial_settings(self):
        SerialSettingsWindow(self.root, self.serial_connection)


class ColorSpotManager:
    def __init__(self, master, kalc_button):
        self.conn = sqlite3.connect('pantone_data.db')
        self.cursor = self.conn.cursor()
        self.win = tk.Toplevel(master)
        self.kalc_button = kalc_button
        self.win.title("Менеджер цвета")
        self.win.iconbitmap('./image/kalkulator_icon.ico')
        self.win.attributes('-fullscreen', False)
        self.menu_bar = MenuBar(self.win, self)  # Инициализируем объект MenuBar
        self.win.config(menu=self.menu_bar.menubar)  # Привязываем созданное меню к Toplevel

        self.last_10_values = []  # Для хранения последних 10 значений
        self.selected_output_field = None
        self.read_serial_data()
        self.reading_data = False  # Флаг для отслеживания состояния приема данных
     
        #self.win.attributes('-toolwindow', False)

        self.selected_hex_code = None# Устанавливаем значение по умолчанию
        self.win.attributes('-topmost', True)
        self.win.geometry("{0}x{0}+0+0".format(self.win.winfo_screenwidth(), self.win.winfo_screenheight()))
        #self.win.geometry('1600x700+0+0')
        self.win.resizable(True, True)
        self.win.overrideredirect(False)  # Disable window decorations
        self.db_handler = DatabaseHandler(win=self.win)
        self.create_widgets()
        self.listbox = None
        self.win.protocol("WM_DELETE_WINDOW", self.on_close)  # Привязываем функцию on_close к закрытию окна
        #self.number_keyboard = NumberKeyboard(self.win)
        #self.text_keyboard = TextKeyboard(self.win)


        self.calc_functions_custom = CalcFunctionsCustom(
            self.Entry2, self.percent1, self.percent2, self.percent3, self.percent4,
            self.percent5, self.percent6, self.percent7, self.percent8, self.percent9,
            self.percent10, self.mass1, self.mass2, self.mass3, self.mass4, self.mass5, 
            self.mass6, self.mass7, self.mass8, self.mass9, self.mass10, self.var
        )
        
        self.bind_events()


    # Зарегистрируем метод close_connection для вызова при завершении программы
        atexit.register(self.close_connection)
        self.win.mainloop()
       
    def create_widgets(self):
        self.save_logo = tk.PhotoImage(file='./image/db_add.png')
        self.delite_color_im = tk.PhotoImage(file='./image/db_remove.png')
        self.calculate_im = tk.PhotoImage(file='./image/calc.png')
        self.clean_im = tk.PhotoImage(file='./image/CLEANER.png')
        self.update_im = tk.PhotoImage(file='./image/db_update.png')
        self.rb_im = tk.PhotoImage(file='./image/r01.png')
        self.rb_im1 = tk.PhotoImage(file='./image/r001.png')
        self.rb_im2 = tk.PhotoImage(file='./image/r0001.png')
        self.rb_im01 = tk.PhotoImage(file='./image/GREEN01.png')
        self.rb_im001 = tk.PhotoImage(file='./image/GREEN001.png')
        self.rb_im0001 = tk.PhotoImage(file='./image/GREEN0001.png')
        self.var = IntVar()
        self.var.set(3)
        
        
        self.label_f = tk.LabelFrame(self.win, text='Заказ, название цвета, цветопроба', fg='red', font=("Helvetica", 12, "bold"), labelanchor='n')
        self.label_f.grid(row=0, column=0, columnspan=3, sticky=tk.W+tk.E, padx=5, pady=5)

        self.label_name_color = tk.Label(self.label_f, text='Pantone ® : ', font=("Helvetica", 10, "bold"))
        self.label_name_color.grid(row=0, column=0, padx=2, pady=2, sticky='e')
        #self.label_name_color.bind('<Button-1>', self.show_all_custom_colors)


        self.label_total_massa = tk.Label(self.label_f, text='Общая масса краски:', font=("Helvetica", 10, "bold"))
        self.label_total_massa.grid(row=1, column=0, rowspan=2, padx=2, pady=2, sticky='e')

        self.Entry2 = tk.Entry(self.label_f, font=("Helvetica", 34, "bold"), width=27, justify='center')
        self.Entry2.grid(row=1, column=1, rowspan=3, columnspan=3, padx=2, pady=2, ipadx=2, ipady=2, sticky='w')
        self.entry_manager = EntryManager(self.Entry2)  # Передаем Frame в EntryManager
        #self.Entry2.bind('<Button-1>', lambda event: self.number_keyboard.open_keyboard_number(self.Entry2))
        #self.Entry2.bind('<Return>', self.calculate_pantone)
        #self.setup_validation(self.Entry2, 10)


        self.Entry1 = tk.Entry(self.label_f, font=("Helvetica", 12, "bold"), width=75)#, style="Custom.TEntry"
        self.Entry1.grid(row=0, column=1, columnspan=3, padx=2, pady=2, ipadx=2, ipady=2, sticky='w')
        self.entry_manager = EntryManager(self.Entry1)  # Передаем Frame в EntryManager
        #self.Entry1.bind('<Button-1>', lambda event: self.text_keyboard.open_keyboard_text(self.Entry1))
        self.setup_validation(self.Entry1, 160)
        self.Entry1.bind('<Return>', self.handle_selection)#self.handle_selection

        self.label_simple_color1 = tk.Label(self.label_f, text='Образец  цвета 1:', font=("Helvetica", 10, "bold"), height=2)
        self.label_simple_color1.grid(row=0, column=4, padx=5, pady=5)
        self.simple_color = tk.Label(self.label_f,  font=("Helvetica", 10, "bold"), bg='#ABCDEF', relief=tk.GROOVE, width=45, height=2)
        self.simple_color.grid(row=0, column=5, padx=5, pady=5, ipady=2)
        self.simple_color.configure(bg="white")
        self.simple_color.bind("<Button-1>", self.select_color)


        self.label_simple_color2 = tk.Label(self.label_f, text='Образец  цвета 2:', font=("Helvetica", 10, "bold"), height=2)
        self.label_simple_color2.grid(row=1, column=4, padx=5, pady=5)
        self.simple_color2 = tk.Label(self.label_f,  font=("Helvetica", 10, "bold"), bg='#ABCDEF', relief=tk.GROOVE, width=45, height=2)
        self.simple_color2.grid(row=1, column=5, padx=5, pady=5, ipady=2)
        self.simple_color2.configure(bg="white")
        

        self.label_simple_color3 = tk.Label(self.label_f, text='Образец  цвета 3:', font=("Helvetica", 10, "bold"), height=2)
        self.label_simple_color3.grid(row=2, column=4, padx=5, pady=5)
        self.simple_color3 = tk.Label(self.label_f,  font=("Helvetica", 10, "bold"), bg='#ABCDEF', relief=tk.GROOVE, width=45, height=2)
        self.simple_color3.grid(row=2, column=5, padx=5, pady=5, ipady=2)
        self.simple_color3.configure(bg="white")
        #self.simple_color.configure(bg=hex_code)
        #Таблица с цветами
        self.label_window_app = tk.LabelFrame(self.win, text='Название краски, процент содержания, количество краски', bg='white', fg='red', font=("Helvetica", 12, "bold"),  labelanchor='n')
        self.label_window_app.grid(row=1, column=0, columnspan=7, sticky='we', padx=5, pady=5)
        
        self.id_number_color = tk.Label(self.label_window_app, text='№', bg='gray', fg='white', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=4)
        self.id_number_color.grid(row=0, column=1, sticky='we')

        self.label_name_color_base = tk.Label(self.label_window_app, text='Название краски(цвет)', bg='gray', fg='white', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65)
        self.label_name_color_base.grid(row=0, column=2, sticky='we')

        self.label_percent_color = tk.Label(self.label_window_app, text='%', bg='gray',  fg='white',relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=4)
        self.label_percent_color.grid(row=0, column=3, sticky='we')

        self.label_massa_color = tk.Label(self.label_window_app, text='Масса краски расчетная', bg='gray', fg='white', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=26)
        self.label_massa_color.grid(row=0, column=4, sticky='we')

        self.label_massa_count_color = tk.Label(self.label_window_app, text='Масса краски реальная', bg='dark red', fg='white', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=26)
        self.label_massa_count_color.grid(row=0, column=5, columnspan=2, sticky='we')

        self.label_description_color = tk.Label(self.label_window_app, text='Примечания', bg='gray', fg='white', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=40)
        self.label_description_color.grid(row=0, column=7, sticky='we')

        self.id_number_color1 = tk.Label(self.label_window_app, text='1.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color1.grid(row=1, column=1, sticky='we')

        self.id_number_color2 = tk.Label(self.label_window_app, text='2.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color2.grid(row=2, column=1, sticky='we')

        self.id_number_color3 = tk.Label(self.label_window_app, text='3.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color3.grid(row=3, column=1, sticky='we')

        self.id_number_color4 = tk.Label(self.label_window_app, text='4.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color4.grid(row=4, column=1, sticky='we')

        self.id_number_color5 = tk.Label(self.label_window_app, text='5.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color5.grid(row=5, column=1, sticky='we')

        self.id_number_color6 = tk.Label(self.label_window_app, text='6.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color6.grid(row=6, column=1, sticky='we')

        self.id_number_color7 = tk.Label(self.label_window_app, text='7.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color7.grid(row=7, column=1, sticky='we')

        self.id_number_color8 = tk.Label(self.label_window_app, text='8.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color8.grid(row=8, column=1, sticky='we')

        self.id_number_color9 = tk.Label(self.label_window_app, text='9.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color9.grid(row=9, column=1, sticky='we')

        self.id_number_color10 = tk.Label(self.label_window_app, text='10.', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=2, justify='center')
        self.id_number_color10.grid(row=10, column=1, sticky='we')

        self.ink1 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink1.grid(row=1, column=2, sticky='we')
        #self.ink1.bind('<Button-1>', lambda event: self.text_keyboard.open_keyboard_text(self.ink1))
        self.entry_manager = EntryManager(self.ink1)  # Передаем Frame в TextManager
        self.ink2 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink2.grid(row=2, column=2, sticky='we')
        self.entry_manager = EntryManager(self.ink2)  # Передаем Frame в TextManager

        self.ink3 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink3.grid(row=3, column=2, sticky='we')
        self.entry_manager = EntryManager(self.ink3)  # Передаем Frame в TextManager

        self.ink4 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink4.grid(row=4, column=2, sticky='we')
        self.entry_manager = EntryManager(self.ink4)  # Передаем Frame в TextManager

        self.ink5 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink5.grid(row=5, column=2, sticky='we')
        self.entry_manager = EntryManager(self.ink5)  # Передаем Frame в TextManager

        self.ink6 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink6.grid(row=6, column=2, sticky='we')
        self.entry_manager = EntryManager(self.ink6)  # Передаем Frame в TextManager

        self.ink7 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink7.grid(row=7, column=2, sticky='we')
        self.entry_manager = EntryManager(self.ink7)  # Передаем Frame в TextManager

        self.ink8 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink8.grid(row=8, column=2, sticky='we')
        self.entry_manager = EntryManager(self.ink8)  # Передаем Frame в TextManager

        self.ink9 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink9.grid(row=9, column=2, sticky='we')
        self.entry_manager = EntryManager(self.ink9)  # Передаем Frame в TextManager

        self.ink10 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink10.grid(row=10, column=2, sticky='we')
        self.entry_manager = EntryManager(self.ink10)  # Передаем Frame в TextManager
        
        self.percent1 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent1.grid(row=1, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent1)
        #self.tooltip1 = Tooltip(self.percent1, "Остаток процентов: 100")
        #self.percent1.bind("<Enter>", lambda event, tooltip=self.tooltip1: self.check_sum(event, tooltip))

        self.percent2 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent2.grid(row=2, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent2)
        #self.tooltip2 = Tooltip(self.percent2, "Остаток процентов: 100")
        #self.percent2.bind("<Enter>", lambda event, tooltip=self.tooltip2: self.check_sum(event, tooltip))
        #self.percent2.bind("<Enter>", lambda event, tooltip=self.tooltip2: self.check_sum(event, tooltip))

        self.percent3 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent3.grid(row=3, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent3)
        #self.tooltip3 = Tooltip(self.percent3, "Остаток процентов: 100")
        #self.percent3.bind("<Enter>", lambda event, tooltip=self.tooltip3: self.check_sum(event, tooltip))

        self.percent4 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent4.grid(row=4, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent4)
        #self.tooltip4 = Tooltip(self.percent4, "Остаток процентов: 100")
        #self.percent4.bind("<Enter>", lambda event, tooltip=self.tooltip4: self.check_sum(event, tooltip))

        self.percent5 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent5.grid(row=5, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent5)
        #self.tooltip5 = Tooltip(self.percent5, "Остаток процентов: 100")
        #self.percent5.bind("<Enter>", lambda event, tooltip=self.tooltip5: self.check_sum(event, tooltip))

        self.percent6 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent6.grid(row=6, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent6)
        #self.tooltip6 = Tooltip(self.percent6, "Остаток процентов: 100")
        #self.percent6.bind("<Enter>", lambda event, tooltip=self.tooltip6: self.check_sum(event, tooltip))

        self.percent7 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent7.grid(row=7, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent7)
        #self.tooltip7 = Tooltip(self.percent7, "Остаток процентов: 100")
        #self.percent7.bind("<Enter>", lambda event, tooltip=self.tooltip7: self.check_sum(event, tooltip))

        self.percent8 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent8.grid(row=8, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent8)
        #self.tooltip8 = Tooltip(self.percent8, "Остаток процентов: 100")
        #self.percent8.bind("<Enter>", lambda event, tooltip=self.tooltip8: self.check_sum(event, tooltip))

        self.percent9 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent9.grid(row=9, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent9)
        #self.tooltip9 = Tooltip(self.percent9, "Остаток процентов: 100")
        #self.percent9.bind("<Enter>", lambda event, tooltip=self.tooltip9: self.check_sum(event, tooltip))

        self.percent10 = tk.Entry(self.label_window_app, width=4, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent10.grid(row=10, column=3, sticky='we')
        self.entry_manager = EntryManager(self.percent10)
        #self.tooltip10 = Tooltip(self.percent10, "Остаток процентов: 100")
        #self.percent10.bind("<Enter>", lambda event, tooltip=self.tooltip10: self.check_sum(event, tooltip))

        self.mass1 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass1.grid(row=1, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass1)

        self.mass2 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')#
        self.mass2.grid(row=2, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass2)

        self.mass3 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass3.grid(row=3, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass3)

        self.mass4 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass4.grid(row=4, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass4)

        self.mass5 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass5.grid(row=5, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass5)
        
        self.mass6 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass6.grid(row=6, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass6)

        self.mass7 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass7.grid(row=7, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass7)

        self.mass8 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass8.grid(row=8, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass8)

        self.mass9 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass9.grid(row=9, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass9)

        self.mass10 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass10.grid(row=10, column=4, sticky='we')
        self.entry_manager = EntryManager(self.mass10)

        self.entries = {}
        for i in range(1, 11):
            entry = tk.Entry(self.label_window_app, fg='red', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=14, justify='center')
            entry.grid(row=i, column=5, columnspan=2, sticky='we')
            entry.bind("<Enter>", lambda event, e=entry: self.select_output_field(e))
            entry.bind("<Button-1>", lambda event, e=entry: self.select_output_field(e))
            self.entries[i] = entry

        self.var_mass = tk.IntVar()
        self.var_mass.set(1)
        
        self.radio_buttons = []
        for i in range(1, 11):
            rb = tk.Radiobutton(self.label_window_app, text=str(i), width=2, bg='#F5D258', variable=self.var_mass, value=i)
            rb.grid(row=i, column=6, sticky='e')
            self.radio_buttons.append(rb)


      
        self.description_color_text = tk.Text(self.label_window_app, wrap=tk.WORD, font=("Helvetica", 10, "bold"),  width=26, height=15)
        self.description_color_text.grid(row=1, column=7, rowspan=10, sticky='nswe')
        self.text_manager = TextManager(self.description_color_text)  # Передаем Frame в TextManager
        
        self.buttons_frame = tk.Frame(self.win)
        self.buttons_frame.grid(row=2, column=0, columnspan=6, sticky='we', padx=5, pady=5)

        self.save_bt = tk.Button(self.buttons_frame, text="Сохранить цвет в базу данных", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', height=2, command=self.save_data_to_database)#, image=self.save_logo,command=self.save_data_to_database
        self.save_bt.grid(row=0, column=0, padx=5, pady=5)
        self.tooltip_save_bt = Tooltip(self.save_bt, "Сохранить цвет в базе данных")

        self.update_bt = tk.Button(self.buttons_frame, text="Обновить цвет в базе данных", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', height=2, command=self.update_data)#image=self.update_im,
        self.update_bt.grid(row=0, column=1, padx=5, pady=5)
        self.tooltip = Tooltip(self.update_bt, "Обновить цвет в базе данных")

        self.delite_color = tk.Button(self.buttons_frame, text="Удалить цвет из базы данных", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', height=2, command=self.delete_color)#image=self.delite_color_im,
        self.delite_color.grid(row=0, column=2, padx=5, pady=5)
        self.tooltip = Tooltip(self.delite_color, "Удалить цвет из базы данных")

        self.calculate_button = tk.Button(self.buttons_frame, text="Калькуляция", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', width=25, height=2, command=self.calculate_pantone)#image=self.calculate_im,
        self.calculate_button.grid(row=0, column=4, padx=5, pady=5)
        self.tooltip = Tooltip(self.calculate_button, "Расчетать значения")

        self.calculate_percent_bt = tk.Button(self.buttons_frame, text="Проценты по массе", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', width=25, height=2, command=self.calculate_percent)#image=self.clean_im, command=self.clear_all_entries
        self.calculate_percent_bt.grid(row=1, column=4, padx=(5, 5), pady=(5, 5))
        self.tooltip = Tooltip(self.calculate_percent_bt, "Расчёт процентов по массе", )
     
        self.clean = tk.Button(self.buttons_frame, text="Очистить всё", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', width=25, height=2, command=self.clear_all_entries)#image=self.clean_im, command=self.clear_all_entries
        self.clean.grid(row=0, column=3, padx=(5, 5), pady=(5, 5))
        self.tooltip = Tooltip(self.clean, "Очистить все поля")

        self.rb1 = tk.Radiobutton(self.buttons_frame, image=self.rb_im, selectimage=self.rb_im01, variable=self.var, value=1, width=48, indicatoron=False)
        self.rb1.grid(row=0, column=5, padx=5, pady=5)
        tooltip = Tooltip(self.rb1, "Округление до десятых")
        self.rb2 = tk.Radiobutton(self.buttons_frame, image=self.rb_im1, selectimage=self.rb_im001, variable=self.var, value=2, width=48, indicatoron=False)
        self.rb2.grid(row=0, column=6, padx=5, pady=5)
        tooltip = Tooltip(self.rb2, "Округление до сотых")
        self.rb3 = tk.Radiobutton(self.buttons_frame, image=self.rb_im2,  selectimage=self.rb_im0001, variable=self.var, value=3, width=48, indicatoron=False)
        self.rb3.grid(row=0, column=7, padx=5, pady=5)
        tooltip = Tooltip(self.rb3, "Округление до тысячных")

        self.print_pdf_bt = tk.Button(self.buttons_frame, text="Печать в PDF", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', width=26, height=2, command=self.save_to_pdf)
        self.print_pdf_bt.grid(row=1, column=0, padx=5, pady=5)

#    def open_number_keyboard_for_entry2(self, event):
#        self.number_keyboard.open_keyboard_number(self.Entry2)
#
#    def open_text_keyboard_for_entry1(self, event):
#        self.text_keyboard.open_keyboard_text(self.Entry1)

    def bind_events(self):
        for mass in [self.mass1, self.mass2, self.mass3, self.mass4, self.mass5, self.mass6, self.mass7, self.mass8, self.mass9, self.mass10]:
            mass.bind('<Return>', self.calc_functions_custom.update_entry_values)

    #Функции калькуляции
    def calculate_pantone(self):
        self.calc_functions_custom.calculate_ink_custom()

    def calculate_percent(self):
        self.calc_functions_custom.calculate_percent_custom()

    def update_label_text(self, new_text):
        self.label_name_color.config(text=new_text)

    def clear_all_entries(self):
        self.percent1.delete(0, tk.END)
        self.percent2.delete(0, tk.END)
        self.percent3.delete(0, tk.END)
        self.percent4.delete(0, tk.END)
        self.percent5.delete(0, tk.END)
        self.percent6.delete(0, tk.END)
        self.percent7.delete(0, tk.END)
        self.percent8.delete(0, tk.END)
        self.percent9.delete(0, tk.END)
        self.percent10.delete(0, tk.END)
        self.Entry2.delete(0, tk.END)
        self.Entry1.delete(0, tk.END)
        self.ink1.delete(0, tk.END)
        self.ink2.delete(0, tk.END)
        self.ink3.delete(0, tk.END)
        self.ink4.delete(0, tk.END)
        self.ink5.delete(0, tk.END)
        self.ink6.delete(0, tk.END)
        self.ink7.delete(0, tk.END)
        self.ink8.delete(0, tk.END)
        self.ink9.delete(0, tk.END)
        self.ink10.delete(0, tk.END)
        self.mass1.delete(0, tk.END)
        self.mass2.delete(0, tk.END)
        self.mass3.delete(0, tk.END)
        self.mass4.delete(0, tk.END)
        self.mass5.delete(0, tk.END)
        self.mass6.delete(0, tk.END)
        self.mass7.delete(0, tk.END)
        self.mass8.delete(0, tk.END)
        self.mass9.delete(0, tk.END)
        self.mass10.delete(0, tk.END)
        # Очистка всех полей, хранящихся в словаре self.entries
        for i in range(1, 11):
            self.entries[i].delete(0, tk.END)
        #self.entry_job_number.delete(0, tk.END)
        self.description_color_text.delete(1.0, tk.END)
        self.simple_color.configure(bg='white')
        self.simple_color2.configure(bg='white')
        self.simple_color3.configure(bg='white')

    def change_palette(self, palette_name):
        self.menu_bar.selected_palette.set(palette_name)
        self.clear_entries()
        if palette_name == "Custom":
            self.show_all_custom_colors()
        elif self.listbox:
            self.listbox.destroy()
            self.listbox = None
            self.clear_entries()
        

    def show_suggestions(self, event):
        query = self.Entry1.get()
        if len(query) >= 2:
            suggestions = self.fetch_suggestions(query)
            if suggestions:
                if not self.listbox:  # Create listbox if not exists
                    self.listbox = tk.Listbox(self.win, width=80, height=len(suggestions), relief=tk.FLAT, bg='#FCE85F')
                    self.listbox.place(x=320, y=80)
                    self.listbox.bind('<ButtonRelease-1>', self.select_suggestion)

                self.listbox.delete(0, tk.END)
                for suggestion in suggestions:
                    self.listbox.insert(tk.END, suggestion[0])
            elif self.listbox:
                self.listbox.destroy()
                self.listbox = None
    
    def fetch_suggestions(self, query):
        query = f'%{query}%'
        selected_palette = self.menu_bar.selected_palette.get()
        suggestions = []

        if selected_palette == "Pantone":
            for table_name in ['new_pantone_colors1', 'new_pantone_colors2', 'new_pantone_colors3']:
                self.cursor.execute(f"SELECT name FROM {table_name} WHERE name LIKE ?", (query,))
                suggestions.extend(self.cursor.fetchall())
        elif selected_palette == "Custom":
            self.cursor.execute("SELECT name FROM Castom_color_palette WHERE name LIKE ?", (query,))
            suggestions.extend(self.cursor.fetchall())
        elif selected_palette == "Flexo":

            self.cursor.execute("SELECT name FROM flexo_color_palette WHERE name LIKE ?", (query,))
            suggestions.extend(self.cursor.fetchall())


        return suggestions
    def show_all_custom_colors(self): #event
        self.cursor.execute("SELECT name FROM Castom_color_palette")
        saved_colors = self.cursor.fetchall()

        if not self.listbox:
            self.listbox = tk.Listbox(self.win, width=80, height=len(saved_colors), relief=tk.FLAT, bg='#FCE85F')
            self.listbox.place(x=320, y=80)
            self.listbox.bind('<ButtonRelease-1>', self.select_suggestion)

        self.listbox.delete(0, tk.END)

        for color in saved_colors:
            self.listbox.insert(tk.END, color[0])



    def label_name_color_clicked(self, event):
        if self.selected_palette.get() == "Custom":
            self.show_all_custom_colors()
    def select_suggestion(self, event):
        selected_index = self.listbox.curselection()
        if selected_index:
            selected_suggestion = self.listbox.get(selected_index[0])
            self.Entry1.delete(0, tk.END)
            self.Entry1.insert(tk.END, selected_suggestion)
            self.listbox.destroy()
            self.listbox = None
            self.fill_ink_info()
    def fill_ink_info(self):
        name = self.Entry1.get()
        selected_palette = self.menu_bar.selected_palette.get()
    
        if selected_palette == "Pantone":
            info = self.get_pantone_info(name)
            if info:
                self.process_pantone_info(info)
        elif selected_palette == "Custom":
            info = self.get_custom_info(name)
            if info:
                self.process_custom_info(info)
        elif selected_palette =="Flexo":
            info = self.get_flexo_info(name)
            if info:
                self.process_flexo_info(info)
    
    def get_pantone_info(self, name):
        for table_name in ['new_pantone_colors1', 'new_pantone_colors2', 'new_pantone_colors3']:
            query = f"SELECT * FROM {table_name} WHERE name = ?"
            self.cursor.execute(query, (name,))
            info = self.cursor.fetchone()
            if info:
                return info
        return None
    
    def get_custom_info(self, name):
        query = "SELECT * FROM Castom_color_palette WHERE name = ?"
        self.cursor.execute(query, (name,))
        return self.cursor.fetchone()

    def get_flexo_info(self, name):
        query = "SELECT * FROM flexo_color_palette WHERE name = ?"
        self.cursor.execute(query, (name,))
        return self.cursor.fetchone()
    
    def process_pantone_info(self, info):
        count_info = len(info)
        print(f"count_info: {count_info}")
         # Очищаем поле описания перед вставкой новых значений
        self.description_color_text.delete(1.0, tk.END)

        if count_info == 7:
            hex_code = info[1]
            base_color1 = info[2]
            percent_color1 = info[3]
            base_color2 = info[4]
            percent_color2 = info[5]
            description_color_text = info[6]
    
            # Обновление значений в полях ввода
            self.ink1.delete(0, tk.END)
            self.ink1.insert(tk.END, base_color1)
            self.percent1.delete(0, tk.END)
            self.percent1.insert(tk.END, percent_color1)
    
            self.ink2.delete(0, tk.END)
            self.ink2.insert(tk.END, base_color2)
            self.percent2.delete(0, tk.END)
            self.percent2.insert(tk.END, percent_color2)
    
            self.ink3.delete(0, tk.END)
            self.ink3.insert(tk.END, "")
            self.percent3.delete(0, tk.END)
            self.percent3.insert(tk.END, "")
    
            self.ink4.delete(0, tk.END)
            self.ink4.insert(tk.END, "")
            self.percent4.delete(0, tk.END)
            self.percent4.insert(tk.END, "")
    
        elif count_info == 9:
            hex_code = info[1]
            base_color1 = info[2]
            percent_color1 = info[3]
            base_color2 = info[4]
            percent_color2 = info[5]
            base_color3 = info[6]
            percent_color3 = info[7]
            description_color_text = info[8]
    
            # Обновление значений в полях ввода
            self.ink1.delete(0, tk.END)
            self.ink1.insert(tk.END, base_color1)
            self.percent1.delete(0, tk.END)
            self.percent1.insert(tk.END, percent_color1)
    
            self.ink2.delete(0, tk.END)
            self.ink2.insert(tk.END, base_color2)
            self.percent2.delete(0, tk.END)
            self.percent2.insert(tk.END, percent_color2)
    
            self.ink3.delete(0, tk.END)
            self.ink3.insert(tk.END, base_color3)
            self.percent3.delete(0, tk.END)
            self.percent3.insert(tk.END, percent_color3)
    
            self.ink4.delete(0, tk.END)
            self.ink4.insert(tk.END, "")
            self.percent4.delete(0, tk.END)
            self.percent4.insert(tk.END, "")
    
        elif count_info == 11:
            hex_code = info[1]
            base_color1 = info[2]
            percent_color1 = info[3]
            base_color2 = info[4]
            percent_color2 = info[5]
            base_color3 = info[6]
            percent_color3 = info[7]
            base_color4 = info[8]
            percent_color4 = info[9]
            description_color_text = info[10]
    
            # Обновление значений в полях ввода
            self.ink1.delete(0, tk.END)
            self.ink1.insert(tk.END, base_color1)
            self.percent1.delete(0, tk.END)
            self.percent1.insert(tk.END, percent_color1)
    
            self.ink2.delete(0, tk.END)
            self.ink2.insert(tk.END, base_color2)
            self.percent2.delete(0, tk.END)
            self.percent2.insert(tk.END, percent_color2)
    
            self.ink3.delete(0, tk.END)
            self.ink3.insert(tk.END, base_color3)
            self.percent3.delete(0, tk.END)
            self.percent3.insert(tk.END, percent_color3)
    
            self.ink4.delete(0, tk.END)
            self.ink4.insert(tk.END, base_color4)
            self.percent4.delete(0, tk.END)
            self.percent4.insert(tk.END, percent_color4)
        
        else:
            # В случае, если длина кортежа не соответствует ожидаемым значениям, можно просто выйти из функции
            print("Unexpected tuple length.")
            return
    
        # Обновление цвета фона
        self.simple_color.configure(bg=hex_code)
    
        if description_color_text:
            self.description_color_text.delete(1.0, tk.END)
            self.description_color_text.insert(tk.END, description_color_text)

    
    def process_custom_info(self, info):
        hex_code = info[1]
        base_color1 = info[2]
        percent_color1 = info[3]
        base_color2 = info[4]
        percent_color2 = info[5]
        base_color3 = info[6] if len(info) > 6 else ""
        percent_color3 = info[7] if len(info) > 7 else ""
        base_color4 = info[8] if len(info) > 8 else ""
        percent_color4 = info[9] if len(info) > 9 else ""
        base_color5 = info[10] if len(info) > 10 else ""
        percent_color5 = info[11] if len(info) > 11 else ""
        base_color6 = info[12] if len(info) > 12 else ""
        percent_color6 = info[13] if len(info) > 13 else ""
        base_color7 = info[14] if len(info) > 14 else ""
        percent_color7 = info[15] if len(info) > 15 else ""
        base_color8 = info[16] if len(info) > 16 else ""
        percent_color8 = info[17] if len(info) > 17 else ""
        base_color9 = info[18] if len(info) > 18 else ""
        percent_color9 = info[19] if len(info) > 19 else ""
        base_color10 = info[20] if len(info) > 20 else ""
        percent_color10 = info[21] if len(info) > 21 else ""
        description_color_text = info[22] if len(info) > 22 else ""
        self.update_entries(hex_code, base_color1, percent_color1, base_color2, percent_color2,
                            base_color3, percent_color3, base_color4, percent_color4,
                            base_color5, percent_color5, base_color6, percent_color6,
                            base_color7, percent_color7, base_color8, percent_color8,
                            base_color9, percent_color9, base_color10, percent_color10, description_color_text)
    def process_flexo_info(self, info):
        hex_code = info[1]
        base_color1 = info[2]
        percent_color1 = info[3]
        base_color2 = info[4]
        percent_color2 = info[5]
        base_color3 = info[6] if len(info) > 6 else ""
        percent_color3 = info[7] if len(info) > 7 else ""
        base_color4 = info[8] if len(info) > 8 else ""
        percent_color4 = info[9] if len(info) > 9 else ""
        base_color5 = info[10] if len(info) > 10 else ""
        percent_color5 = info[11] if len(info) > 11 else ""
        base_color6 = info[12] if len(info) > 12 else ""
        percent_color6 = info[13] if len(info) > 13 else ""
        base_color7 = info[14] if len(info) > 14 else ""
        percent_color7 = info[15] if len(info) > 15 else ""
        base_color8 = info[16] if len(info) > 16 else ""
        percent_color8 = info[17] if len(info) > 17 else ""
        base_color9 = info[18] if len(info) > 18 else ""
        percent_color9 = info[19] if len(info) > 19 else ""
        base_color10 = info[20] if len(info) > 20 else ""
        percent_color10 = info[21] if len(info) > 21 else ""
        description_color_text = info[22] if len(info) > 22 else ""
        self.update_entries(hex_code, base_color1, percent_color1, base_color2, percent_color2,
                            base_color3, percent_color3, base_color4, percent_color4,
                            base_color5, percent_color5, base_color6, percent_color6,
                            base_color7, percent_color7, base_color8, percent_color8,
                            base_color9, percent_color9, base_color10, percent_color10, description_color_text)
    
    def update_entries(self, hex_code, base_color1, percent_color1, base_color2, percent_color2,
                       base_color3, percent_color3, base_color4, percent_color4,
                       base_color5=None, percent_color5=None, base_color6=None, percent_color6=None,
                       base_color7=None, percent_color7=None, base_color8=None, percent_color8=None,
                       base_color9=None, percent_color9=None, base_color10=None, percent_color10=None,
                       description_color_text=None):
        entries = [self.ink1, self.ink2, self.ink3, self.ink4, self.ink5, self.ink6, self.ink7, self.ink8, self.ink9, self.ink10]
        percents = [self.percent1, self.percent2, self.percent3, self.percent4, self.percent5, self.percent6, self.percent7, self.percent8, self.percent9, self.percent10]
        colors = [base_color1, base_color2, base_color3, base_color4, base_color5, base_color6, base_color7, base_color8, base_color9, base_color10]
        percents_values = [percent_color1, percent_color2, percent_color3, percent_color4, percent_color5, percent_color6, percent_color7, percent_color8, percent_color9, percent_color10]
    
        for entry, percent, color, percent_value in zip(entries, percents, colors, percents_values):
            entry.delete(0, tk.END)
            entry.insert(tk.END, color if color else "")
            percent.delete(0, tk.END)
            percent.insert(tk.END, percent_value if percent_value else "")
    
        self.simple_color.configure(bg=hex_code)
        self.Entry1.focus()
    
        if description_color_text:
            self.description_color_text.delete(1.0, tk.END)
            self.description_color_text.insert(tk.END, description_color_text)
    def handle_selection(self, event=None):
        self.show_suggestions(event)
        self.fill_ink_info()

    def select_color(self, event):
        # Получаем текущий цвет из фона метки simple_color
        current_color = self.simple_color.cget('bg')  # Получаем текущий цвет фона
        
        # Копируем текущий цвет в буфер обмена перед открытием color picker
        if current_color:  # Проверяем, есть ли цвет
            pyperclip.copy(current_color)  # Копируем цвет в буфер обмена
            print(f"Цвет {current_color} скопирован в буфер обмена.")  # Отладочная информация
    
        # Открываем диалоговое окно выбора цвета
        color = askcolor(color=current_color, parent=self.win, title="Выбор цвета")  # Указываем родительское окно
        
        if color[1]:  # Если цвет был выбран
            self.simple_color.configure(bg=color[1])  # Устанавливаем выбранный цвет в качестве фона метки
            self.selected_hex_code = color[1]  # Сохраняем выбранный цвет как hex-код
            print(f"Выбран цвет: {self.selected_hex_code}")  # Отладочная информация
        else:
            self.selected_hex_code = None  # Если цвет не был выбран, обнуляем значение
            try:
                messagebox.showerror(
                    "Ошибка",
                    "Цвет не был выбран. Пожалуйста, выберите цвет.",
                    parent=self.win  # Указываем родительское окно для сообщения
                )
            except TclError:
                # Если окно `self.win` не существует, сообщение выводится без привязки к родительскому
                messagebox.showerror("Ошибка", "Цвет не был выбран. Пожалуйста, выберите цвет.")


    
    def save_data_to_database(self):
        name = self.Entry1.get()
        base_colors = [self.ink1.get(), self.ink2.get(), self.ink3.get(), self.ink4.get(), self.ink5.get(), self.ink6.get(), self.ink7.get(), self.ink8.get(), self.ink9.get(), self.ink10.get()]
        percent_colors = [self.percent1.get(), self.percent2.get(), self.percent3.get(), self.percent4.get(), self.percent5.get(), self.percent6.get(), self.percent7.get(), self.percent8.get(), self.percent9.get(), self.percent10.get()]
        desc = self.description_color_text.get("1.0", tk.END).strip()
        
        if not name:
            messagebox.showerror("Ошибка", "Имя не может быть пустым. Пожалуйста, введите имя.", parent=self.win)
            return
        if not self.selected_hex_code:
            messagebox.showerror("Ошибка", "Цвет не был выбран. Пожалуйста, выберите цвет.", parent=self.win)
            return

        selected_palette = self.menu_bar.selected_palette.get()
        
        data = {
            'name': name,
            'hex_code': self.selected_hex_code,
            'base_color1': base_colors[0],
            'percent_color1': percent_colors[0],
            'base_color2': base_colors[1],
            'percent_color2': percent_colors[1],
            'base_color3': base_colors[2],
            'percent_color3': percent_colors[2],
            'base_color4': base_colors[3],
            'percent_color4': percent_colors[3],
            'base_color5': base_colors[4],
            'percent_color5': percent_colors[4],
            'base_color6': base_colors[5],
            'percent_color6': percent_colors[5],
            'base_color7': base_colors[6],
            'percent_color7': percent_colors[6],
            'base_color8': base_colors[7],
            'percent_color8': percent_colors[7],
            'base_color9': base_colors[8],
            'percent_color9': percent_colors[8],
            'base_color10': base_colors[9],
            'percent_color10': percent_colors[9],
            'description': desc # Описание цвета
        }
    
        if selected_palette == "Custom":
            if self.db_handler.check_unique_name(name):
                messagebox.showerror("Ошибка", "Имя уже существует. Пожалуйста, введите другое имя.", parent=self.win)
                return
            self.db_handler.insert_new_data("Castom_color_palette", data)
            self.clear_entries_cast()
    
        elif selected_palette == "Flexo":
            if self.db_handler.check_unique_name_flex(name):
                messagebox.showerror("Ошибка", "Имя уже существует. Пожалуйста, введите другое имя.", parent=self.win)
                return
            self.db_handler.insert_new_data("flexo_color_palette", data)
            self.clear_entries_cast()


    def update_data(self):
        name = self.Entry1.get()
        base_colors = [self.ink1.get(), self.ink2.get(), self.ink3.get(), self.ink4.get(), self.ink5.get(), self.ink6.get(), self.ink7.get(), self.ink8.get(), self.ink9.get(), self.ink10.get()]
        percent_colors = [self.percent1.get(), self.percent2.get(), self.percent3.get(), self.percent4.get(), self.percent5.get(), self.percent6.get(), self.percent7.get(), self.percent8.get(), self.percent9.get(), self.percent10.get()]
        desc = self.description_color_text.get("1.0", tk.END).strip()  # Получаем описание цвета
    
        #if self.win and self.win.winfo_exists():
        #    messagebox.showinfo("Успех", "Данные успешно обновлены.", parent=self.win)
        #else:
        #    return
        #    #messagebox.showinfo("Успех", "Данные успешно обновлены.")  # Без привязки к окну

    
        #if not self.db_handler.check_unique_name(name):
        #    messagebox.showerror("Ошибка", f"Цвет с именем '{name}' не существует. Пожалуйста, введите существующее имя или используйте кнопку для создания нового цвета.", parent=self.win)
        #    return

        selected_palette = self.menu_bar.selected_palette.get()
        data = {
            'name': name,
            'hex_code': self.selected_hex_code,
            'base_color1': base_colors[0],
            'percent_color1': percent_colors[0],
            'base_color2': base_colors[1],
            'percent_color2': percent_colors[1],
            'base_color3': base_colors[2],
            'percent_color3': percent_colors[2],
            'base_color4': base_colors[3],
            'percent_color4': percent_colors[3],
            'base_color5': base_colors[4],
            'percent_color5': percent_colors[4],
            'base_color6': base_colors[5],
            'percent_color6': percent_colors[5],
            'base_color7': base_colors[6],
            'percent_color7': percent_colors[6],
            'base_color8': base_colors[7],
            'percent_color8': percent_colors[7],
            'base_color9': base_colors[8],
            'percent_color9': percent_colors[8],
            'base_color10': base_colors[9],
            'percent_color10': percent_colors[9],
            'description': desc
        }
        if selected_palette == "Custom":         
            self.db_handler.update_existing_data("Castom_color_palette", data)
            if self.win and self.win.winfo_exists():
                messagebox.showinfo("Успех", "Данные успешно обновлены.", parent=self.win)
            else:
                return

            self.clear_entries_cast()
    
        elif selected_palette == "Flexo":   
            self.db_handler.update_existing_data("flexo_color_palette", data)
            if self.win and self.win.winfo_exists():
                messagebox.showinfo("Успех", "Данные успешно обновлены.", parent=self.win)
            else:
                return
            self.clear_entries_cast()
        
        
        

    def delete_color(self):
        # Получаем имя для удаления из поля ввода
        name = self.Entry1.get()
        
        if not name:
            messagebox.showerror("Ошибка", "Пожалуйста, введите имя цвета для удаления.", parent=self.win)
            return
    
        # Показываем диалоговое окно с подтверждением удаления
        confirm = messagebox.askokcancel("Подтверждение удаления", f"Вы уверены, что хотите удалить цвет '{name}'?", parent=self.win)
        
        if confirm:
            # Определяем выбранную палитру
            selected_palette = self.menu_bar.selected_palette.get()
            
            # Удаляем данные из соответствующей таблицы в зависимости от палитры
            if selected_palette == "Custom":
                self.db_handler.delete_castom_color(name)
            elif selected_palette == "Flexo":
                self.db_handler.delete_flexo_color(name)
            else:
                messagebox.showerror("Ошибка", "Выберите корректную палитру для удаления.", parent=self.win)
                return
    
            self.clear_entries_cast()  # Очистка полей ввода
            messagebox.showinfo("Успех", f"Цвет '{name}' успешно удалён из базы данных.", parent=self.win)




    def clear_entries_cast(self):
        for ink_entry, percent_entry in zip([self.ink1, self.ink2, self.ink3, self.ink4, self.ink5, self.ink6, self.ink7, self.ink8, self.ink9, self.ink10],
                                            [self.percent1, self.percent2, self.percent3, self.percent4, self.percent5, self.percent6, self.percent7, self.percent8, self.percent9, self.percent10]):
            ink_entry.delete(0, tk.END)
            percent_entry.delete(0, tk.END)
        self.simple_color.configure(bg='white')
        self.description_color_text.delete(1.0, tk.END)
        self.Entry1.delete(0, tk.END)

    def setup_validation(self, widget, max_length, validate_func=None):
        if validate_func is None:
            validate_func = self.validate_entry  # Use default validation if none provided
        validation_cmd = widget.register(lambda P, max_length=max_length: validate_func(P, max_length))
        widget.config(validate="key", validatecommand=(validation_cmd, '%P'))
    
    def validate_entry(self, new_text, max_length):
        if len(new_text) > max_length:
            messagebox.showerror("Ошибка", f"Превышена максимальная длина ввода ({max_length} символов)", parent=self.win)
            return False
        return True

    def read_serial_data(self):
        if self.menu_bar.serial_connection.serial_conn is not None and self.reading_data:
            data = self.menu_bar.serial_connection.serial_conn.readline()
            if data:
                try:
                    data_str = data.decode('ascii').strip()
                    #print(data_str)
                    if data_str.startswith('+'):
                        data_str = data_str[1:].strip()

                    # Извлечение числовой части из строки
                    #data_str = ''.join(filter(lambda x: x.isdigit() or x == '.', data_str))

                    # Запись значения в выбранное поле ввода
                    selected_index = self.var_mass.get()
                    if selected_index and selected_index in self.entries:
                        entry = self.entries[selected_index]
                        entry.delete(0, tk.END)
                        entry.insert(0, data_str)

                except (UnicodeDecodeError, ValueError) as e:
                    print(f"Error decoding or processing data: {e}")
        self.win.after(100, self.read_serial_data)  # Обновляем метод с помощью self.win.after
        
    def save_to_pdf(self):
        #self.win.lift()  # Повышаем окно до переднего плана
        #self.win.attributes('-topmost', True)  # Делает окно всегда поверх других
        #self.win.attributes('-topmost', False)  # Возвращаем окно обратно в обычный режим
        ink1_value = self.ink1.get()
        ink2_value = self.ink2.get()
        ink3_value = self.ink3.get()
        ink4_value = self.ink4.get()
        ink5_value = self.ink5.get()
        ink6_value = self.ink6.get()
        ink7_value = self.ink7.get()
        ink8_value = self.ink8.get()
        ink9_value = self.ink9.get()
        ink10_value = self.ink10.get()
        #entry1_value = self.Entry1.get().replace("p", "", 1)  # Удаление первой буквы "p" из значения Entry1
        #entry1_replace = self.Entry1.get().replace("p", "Pantone ", 1)
        entry1_value = self.Entry1.get()
        entry1_replace = "Pantone " + entry1_value

        # Получение данных из полей
        data = {
            "Pantone Name": entry1_value,
            "Masses": [self.mass1.get(), self.mass2.get(), self.mass3.get(), self.mass4.get(), self.mass5.get(), self.mass6.get(), self.mass7.get(), self.mass8.get(), self.mass9.get(), self.mass10.get()],
            "Percents": [self.percent1.get(), self.percent2.get(), self.percent3.get(), self.percent4.get(), self.percent5.get(), self.percent6.get(), self.percent7.get(), self.percent8.get(), self.percent9.get(), self.percent10.get()],
            "Inks": [ink1_value, ink2_value, ink3_value, ink4_value, ink5_value, ink6_value, ink7_value, ink8_value, ink9_value, ink10_value],
            "Total Mass": self.Entry2.get()
        }

    
        pdf_filename = filedialog.asksaveasfilename(parent=self.win, defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf")], initialfile=f"{entry1_replace}.pdf")


     
       #file_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel Files", "*.xlsx")], initialfile=f"{sheet_name}.xlsx")

        if pdf_filename:
            self.create_pdf(pdf_filename, data)
            #self.print_pdf(pdf_filename)
            messagebox.showinfo("Сохранение", f"Файл сохранён: {pdf_filename}", parent=self.win)
        else:
            print("Отменено сохранение файла.")


    def create_pdf(self, filename, data):
        # Create PDF document
        doc = SimpleDocTemplate(filename, pagesize=letter)
        elements = []

        # Register DejaVu Sans fonts
        pdfmetrics.registerFont(TTFont('DejaVuSans', 'DejaVuSans.ttf'))
        pdfmetrics.registerFont(TTFont('DejaVuSans-Bold', 'DejaVuSans-Bold.ttf'))

        # Add title
        styles = getSampleStyleSheet()
        title_style = styles['Title']
        title_style.fontName = 'DejaVuSans-Bold'
        title = Paragraph(f"Рецепт краски: Pantone {data['Pantone Name']} C", title_style)
        elements.append(title)

        # Table data
        table_data = [
            ["Базовые цвета", "%", "Масса краски"],
        ]

        for i in range(4):
            if data["Inks"][i]:
                table_data.append([data["Inks"][i], data["Percents"][i], data["Masses"][i]])

        # Add total mass row
        table_data.append(["Общее количество краски:", "", data["Total Mass"]])

        # Create Table
        table = Table(table_data)
        table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, 0), 'DejaVuSans-Bold'),  # Header font
            ('FONTNAME', (0, 1), (-1, -2), 'DejaVuSans'),      # Body font
            ('FONTNAME', (0, -1), (-1, -1), 'DejaVuSans-Bold'), # Total row font
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('BACKGROUND', (0, -1), (-1, -1), colors.yellow),
            ('SPAN', (0, -1), (1, -1)),  # Span the last row
        ]))

        elements.append(table)
        
        doc.build(elements)
#    def print_pdf(self, filename):
#        # Specify the name of the printer
#        printer_name = win32print.GetDefaultPrinter()
#        
#        # Use the default printer or specify a specific printer
#        win32api.ShellExecute(
#            0,
#            "print",
#            filename,
#            f'/d:"{printer_name}"',
#            ".",
#            0
#        )
    def select_output_field(self, entry):
        self.selected_output_field = entry
        self.reading_data = True  # Возобновляем прием данных при выборе нового виджета

    def close_connection(self):
        if self.conn:
            self.cursor.close()
            self.conn.close()
            print("Соединение с базой данных закрыто.")

    def on_close(self):
        self.win.destroy()
        self.win = None  # Обнуляем ссылку на окно
        self.kalc_button.config(state=tk.NORMAL)  # Восстанавливаем состояние кнопки
 
    def run(self):
        #self.win.state('zoomed')
        self.win.mainloop()

if __name__ == '__main__':
    calculator = ColorSpotManager()
    calculator.run()
