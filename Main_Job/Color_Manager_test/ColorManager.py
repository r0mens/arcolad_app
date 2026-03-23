# -*- coding: utf-8 -*-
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
from .tooltip import Tooltip
from .tooltip_percent import TooltipPercent
from .database_handler import DatabaseHandlerColor
import os
from tkinter import messagebox
import serial
from tkcolorpicker import askcolor
from .ink_dropdown import InkDropdown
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
from .menu_bar import MenuBar
from .number_keyboard import NumberKeyboard
from .text_keyboard import TextKeyboard
#from kalc import CalcFunctions
from .kalc_custom import CalcFunctionsCustom
from decimal import Decimal, InvalidOperation
from .text_manager import TextManager
from .entry_manager import EntryManager
from .text_keyboard_all import TextKeyboardAll
from .number_keyboard_percent import NumberKeyboardPercent 
from .number_keyboard_all import NumberKeyboardAll
from .keyboard_for_text import KeyboardText
from tkinter import simpledialog
from tkinter import messagebox
#from login_passwor impot LoginDialog
from .logger_config import setup_logger
from .ui_dialogs import show_error, show_info, show_warning, ask_ok_cancel

logger = setup_logger()
logger.info("=== Application started ===")



class ColorSpotManager:
    def __init__(self, master, kalc_button):

        self.conn = sqlite3.connect('pantone_data.db')
        self.cursor = self.conn.cursor()
        self.win = tk.Toplevel(master)
        self.kalc_button = kalc_button
        self.win.title("Менеджер цвета")
        self.win.iconbitmap('./image/kalkulator_icon.ico')
        self.win.attributes('-fullscreen', False)
        # 🔥 ВАЖНО
        self.win.transient(master)
        self.win.grab_set()
        self.win.attributes('-topmost', True)
        self.menu_bar = MenuBar(self.win, self)
        self.last_10_values = []  # Для хранения последних 10 значений
        self.selected_output_field = None
        self.read_serial_data()
        self.reading_data = False  # Флаг для отслеживания состояния приема данных
     
        self.win.attributes('-toolwindow', False)
        self.listbox = None
        self.selected_hex_code = None# Устанавливаем значение по умолчанию
        #self.win.attributes('-topmost', True)
        self.win.geometry("{0}x{0}+0+0".format(self.win.winfo_screenwidth(), self.win.winfo_screenheight()))
        #self.win.geometry('1600x700+0+0')
        self.win.resizable(True, True)
        self.win.overrideredirect(False)  # Disable window decorations
        self.db_handler = DatabaseHandlerColor()
        self.create_widgets()
        self.listbox = None
        self.text_keyboard = TextKeyboard(self.win, self.handle_selection)
        self.text_keyboard_all = TextKeyboardAll(self.win)
        self.number_keyboard_percent = NumberKeyboardPercent(self.win)
        self.number_keyboard_all = NumberKeyboardAll(self.win, self.bind_events)
        self.keyboard_for_text = KeyboardText(self.win)
        self.number_keyboard = NumberKeyboard(self.win)
        self.current_keyboard = None  # Track the currently open keyboard
        self.active_base_entry = None
        self.ink_dropdown = InkDropdown(self.win, self.db_handler)
        
        self.win.bind("<Button-1>", self.hide_ink_list, add="+")
        

        self.calc_functions_custom = CalcFunctionsCustom(
            self.Entry2, self.percent1, self.percent2, self.percent3, self.percent4,
            self.percent5, self.percent6, self.percent7, self.percent8, self.percent9,
            self.percent10, self.mass1, self.mass2, self.mass3, self.mass4, self.mass5, 
            self.mass6, self.mass7, self.mass8, self.mass9, self.mass10, self.var
        )
        
        self.bind_events()

        #Tooltip(self.Entry1, self.get_component_tooltip)



    # Зарегистрируем метод close_connection для вызова при завершении программы
        atexit.register(self.close_connection)
        #self.win.mainloop()
   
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
        
        
        #self.text_widget = tk.Text(self.win, wrap="word", width=160, height=19, bg='yellow', font=("Helvetica", 12, 'bold'))
        #self.text_widget.grid(row=0, column=0, stick="ne")
        self.label_f = tk.LabelFrame(self.win, text='Название цвета, цветопроба', fg='red', font=("Helvetica", 12, "bold"), labelanchor='n')
        self.label_f.grid(row=0, column=0, columnspan=3, sticky=tk.W+tk.E, padx=5, pady=5)

        self.label_name_color = tk.Label(self.label_f, text='Pantone ® : ', font=("Helvetica", 10, "bold"))
        self.label_name_color.grid(row=0, column=0, padx=2, pady=2, sticky='e')
        #self.label_name_color.bind('<Button-1>', self.show_all_custom_colors)


        self.label_total_massa = tk.Label(self.label_f, text='Общая масса краски:', font=("Helvetica", 10, "bold"))
        self.label_total_massa.grid(row=1, column=0, rowspan=2, padx=2, pady=2, sticky='e')

        self.Entry2 = tk.Entry(self.label_f, font=("Helvetica", 34, "bold"), width=27, justify='center')
        self.Entry2.grid(row=1, column=1, rowspan=3, columnspan=3, padx=2, pady=2, ipadx=2, ipady=2, sticky='w')
        self.entry_manager = EntryManager(self.Entry2)  # Передаем Frame в EntryManager
        self.Entry2.bind('<Button-1>', self.open_number_keyboard_for_entry2)
        

        self.Entry1 = tk.Entry(self.label_f, font=("Helvetica", 12, "bold"), width=75)#, style="Custom.TEntry"
        self.Entry1.grid(row=0, column=1, columnspan=3, padx=2, pady=2, ipadx=2, ipady=2, sticky='w')
        self.entry_manager = EntryManager(self.Entry1)  # Передаем Frame в EntryManager
        self.Entry1.bind('<Button-1>', self.open_text_keyboard_for_entry1)
        #self.Entry1.bind('<FocusOut>', lambda event: self.text_keyboard.bind_focusout(self.Entry1))
        self.setup_validation(self.Entry1, 160)
        #self.Entry1.bind('<Return>', self.handle_selection)#self.handle_selection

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

        self.label_percent_color = tk.Label(self.label_window_app, text='%', bg='gray',  fg='white',relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=5)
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
        self.ink1.bind("<FocusIn>", self.set_active_base_entry)
        self.ink1.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink1))
        self.entry_manager = EntryManager(self.ink1)  # Передаем Frame в TextManager

        self.ink2 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink2.grid(row=2, column=2, sticky='we')
        self.ink2.bind("<FocusIn>", self.set_active_base_entry)
        self.ink2.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink2))
        self.entry_manager = EntryManager(self.ink2)  # Передаем Frame в TextManager

        self.ink3 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink3.grid(row=3, column=2, sticky='we')
        self.ink3.bind("<FocusIn>", self.set_active_base_entry)
        self.ink3.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink3))
        self.entry_manager = EntryManager(self.ink3)  # Передаем Frame в TextManager

        self.ink4 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink4.grid(row=4, column=2, sticky='we')
        self.ink4.bind("<FocusIn>", self.set_active_base_entry)
        self.ink4.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink4))
        self.entry_manager = EntryManager(self.ink4)  # Передаем Frame в TextManager

        self.ink5 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink5.grid(row=5, column=2, sticky='we')
        self.ink5.bind("<FocusIn>", self.set_active_base_entry)
        self.ink5.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink5))
        self.entry_manager = EntryManager(self.ink5)  # Передаем Frame в TextManager

        self.ink6 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink6.grid(row=6, column=2, sticky='we')
        self.ink6.bind("<FocusIn>", self.set_active_base_entry)
        self.ink6.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink6))
        self.entry_manager = EntryManager(self.ink6)  # Передаем Frame в TextManager

        self.ink7 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink7.grid(row=7, column=2, sticky='we')
        self.ink7.bind("<FocusIn>", self.set_active_base_entry)
        self.ink7.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink7))
        self.entry_manager = EntryManager(self.ink7)  # Передаем Frame в TextManager

        self.ink8 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink8.grid(row=8, column=2, sticky='we')
        self.ink8.bind("<FocusIn>", self.set_active_base_entry)
        self.ink8.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink8))
        self.entry_manager = EntryManager(self.ink8)  # Передаем Frame в TextManager

        self.ink9 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink9.grid(row=9, column=2, sticky='we')
        self.ink9.bind("<FocusIn>", self.set_active_base_entry)
        self.ink9.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink9))
        self.entry_manager = EntryManager(self.ink9)  # Передаем Frame в TextManager

        self.ink10 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=65, justify='center')
        self.ink10.grid(row=10, column=2, sticky='we')
        self.ink10.bind("<FocusIn>", self.set_active_base_entry)
        self.ink10.bind('<Button-1>', lambda event: self.text_keyboard_all.open_keyboard_text_all(self.ink10))
        self.entry_manager = EntryManager(self.ink10)  # Передаем Frame в TextManager
        
        self.percent1 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent1.grid(row=1, column=3, sticky='we')#, ipadx=2, ipady=2
        self.tooltip1 = TooltipPercent(self.percent1, "100")
        self.percent1.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent1, lambda: self.check_sum(None, self.tooltip1)))
        self.entry_manager = EntryManager(self.percent1)
        

        self.percent2 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent2.grid(row=2, column=3, sticky='we')
        self.tooltip2 = TooltipPercent(self.percent2, "100")
        self.percent2.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent2, lambda: self.check_sum(None, self.tooltip2)))
        self.entry_manager = EntryManager(self.percent2)
        #self.tooltip2 = Tooltip(self.percent2, "Остаток процентов: 100")
        #self.percent2.bind("<Enter>", lambda event, tooltip=self.tooltip2: self.check_sum(event, tooltip))
        #self.percent2.bind("<Enter>", lambda event, tooltip=self.tooltip2: self.check_sum(event, tooltip))

        self.percent3 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent3.grid(row=3, column=3, sticky='we')
        self.tooltip3 = TooltipPercent(self.percent3, "100")
        self.percent3.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent3, lambda: self.check_sum(None, self.tooltip3)))
        self.entry_manager = EntryManager(self.percent3)
        #self.tooltip3 = Tooltip(self.percent3, "Остаток процентов: 100")
        #self.percent3.bind("<Enter>", lambda event, tooltip=self.tooltip3: self.check_sum(event, tooltip))

        self.percent4 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent4.grid(row=4, column=3, sticky='we')
        self.tooltip4 = TooltipPercent(self.percent4, "100")
        self.percent4.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent4, lambda: self.check_sum(None, self.tooltip4)))
        #self.entry_manager = EntryManager(self.percent4)
        #self.tooltip4 = Tooltip(self.percent4, "Остаток процентов: 100")
        #self.percent4.bind("<Enter>", lambda event, tooltip=self.tooltip4: self.check_sum(event, tooltip))

        self.percent5 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent5.grid(row=5, column=3, sticky='we')
        self.tooltip5 = TooltipPercent(self.percent5, "100")
        self.percent5.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent5, lambda: self.check_sum(None, self.tooltip5)))
        #self.entry_manager = EntryManager(self.percent5)
        #self.tooltip5 = Tooltip(self.percent5, "Остаток процентов: 100")
        #self.percent5.bind("<Enter>", lambda event, tooltip=self.tooltip5: self.check_sum(event, tooltip))

        self.percent6 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent6.grid(row=6, column=3, sticky='we')
        self.tooltip6 = TooltipPercent(self.percent6, "100")
        self.percent6.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent6, lambda: self.check_sum(None, self.tooltip6)))
        #self.entry_manager = EntryManager(self.percent6)
        #self.tooltip6 = Tooltip(self.percent6, "Остаток процентов: 100")
        #self.percent6.bind("<Enter>", lambda event, tooltip=self.tooltip6: self.check_sum(event, tooltip))

        self.percent7 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent7.grid(row=7, column=3, sticky='we')
        self.tooltip7 = TooltipPercent(self.percent7, "100")
        self.percent7.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent7, lambda: self.check_sum(None, self.tooltip7)))
        self.entry_manager = EntryManager(self.percent7)
        #self.tooltip7 = Tooltip(self.percent7, "Остаток процентов: 100")
        #self.percent7.bind("<Enter>", lambda event, tooltip=self.tooltip7: self.check_sum(event, tooltip))

        self.percent8 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent8.grid(row=8, column=3, sticky='we')
        self.tooltip8 = TooltipPercent(self.percent8, "100")
        self.percent8.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent8, lambda: self.check_sum(None, self.tooltip8)))
        self.entry_manager = EntryManager(self.percent8)
        #self.tooltip8 = Tooltip(self.percent8, "Остаток процентов: 100")
        #self.percent8.bind("<Enter>", lambda event, tooltip=self.tooltip8: self.check_sum(event, tooltip))

        self.percent9 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent9.grid(row=9, column=3, sticky='we')
        self.tooltip9 = TooltipPercent(self.percent9, "100")
        self.percent9.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent9, lambda: self.check_sum(None, self.tooltip9)))
        self.entry_manager = EntryManager(self.percent9)
        #self.tooltip9 = Tooltip(self.percent9, "Остаток процентов: 100")
        #self.percent9.bind("<Enter>", lambda event, tooltip=self.tooltip9: self.check_sum(event, tooltip))

        self.percent10 = tk.Entry(self.label_window_app, width=5, font=("Helvetica", 10, 'bold'), fg='red', relief=tk.GROOVE, justify='center')
        self.percent10.grid(row=10, column=3, sticky='we')
        self.tooltip10 = TooltipPercent(self.percent10, "100")
        self.percent10.bind('<Button-1>', lambda event: self.number_keyboard_percent.open_keyboard_number(self.percent10, lambda: self.check_sum(None, self.tooltip10)))
        self.entry_manager = EntryManager(self.percent10)
        #self.tooltip10 = Tooltip(self.percent10, "Остаток процентов: 100")
        #self.percent10.bind("<Enter>", lambda event, tooltip=self.tooltip10: self.check_sum(event, tooltip))

        self.mass1 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass1.grid(row=1, column=4, sticky='we')
        self.mass1.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass1))
        self.entry_manager = EntryManager(self.mass1)

        self.mass2 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')#
        self.mass2.grid(row=2, column=4, sticky='we')
        self.mass2.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass2))
        self.entry_manager = EntryManager(self.mass2)

        self.mass3 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass3.grid(row=3, column=4, sticky='we')
        self.mass3.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass3))
        self.entry_manager = EntryManager(self.mass3)

        self.mass4 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass4.grid(row=4, column=4, sticky='we')
        self.mass4.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass4))
        self.entry_manager = EntryManager(self.mass4)

        self.mass5 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass5.grid(row=5, column=4, sticky='we')
        self.mass5.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass5))
        self.entry_manager = EntryManager(self.mass5)
        
        self.mass6 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass6.grid(row=6, column=4, sticky='we')
        self.mass6.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass6))
        self.entry_manager = EntryManager(self.mass6)

        self.mass7 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass7.grid(row=7, column=4, sticky='we')
        self.mass7.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass7))
        self.entry_manager = EntryManager(self.mass7)

        self.mass8 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass8.grid(row=8, column=4, sticky='we')
        self.mass8.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass8))
        self.entry_manager = EntryManager(self.mass8)

        self.mass9 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass9.grid(row=9, column=4, sticky='we')
        self.mass9.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass9))
        self.entry_manager = EntryManager(self.mass9)

        self.mass10 = tk.Entry(self.label_window_app, relief=tk.GROOVE, font=("Helvetica", 10, "bold"), width=16, justify='center')
        self.mass10.grid(row=10, column=4, sticky='we')
        self.mass10.bind('<Button-1>', lambda event: self.number_keyboard_all.open_keyboard_number_all(self.mass10))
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


      
        self.description_color_text = tk.Text(self.label_window_app, wrap=tk.WORD, font=("Helvetica", 10, "bold"), width=50, height=15)
        self.description_color_text.grid(row=1, column=7, rowspan=10, sticky='nswe')
        self.description_color_text.bind('<Button-1>', lambda event: self.keyboard_for_text.keyboard_text_open(self.description_color_text))
        #self.text_manager = TextManager(self.description_color_text)  # Передаем Frame в TextManager
        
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
     
        self.clean = tk.Button(self.buttons_frame, text="Очистить всё", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', width=25, height=2, command=self.clear_all_entries)#image=self.clean_im, command=self.clear_all_entries
        self.clean.grid(row=0, column=3, padx=(5, 5), pady=(5, 5))
        self.tooltip = Tooltip(self.clean, "Очистить все поля")

        self.calculate_percent_bt = tk.Button(self.buttons_frame, text="Проценты по массе", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', width=25, height=2, command=self.calculate_percent)#image=self.clean_im, command=self.clear_all_entries
        self.calculate_percent_bt.grid(row=1, column=4, padx=(5, 5), pady=(5, 5))
        self.tooltip = Tooltip(self.calculate_percent_bt, "Расчёт процентов по массе", )

        #self.update_mass_bt = tk.Button(self.buttons_frame, text="Обновление массы", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', width=25, height=2, command=self.update_mass_values)
        #self.update_mass_bt.grid(row=1, column=3, padx=(5, 5), pady=(5, 5))

        self.rb_frame = tk.LabelFrame(self.buttons_frame, text="Округление значений после запятой")
        self.rb_frame.grid(row=0, rowspan=2, column=5, columnspan=3, padx=5, pady=5)
        self.rb1 = tk.Radiobutton(self.rb_frame, image=self.rb_im, selectimage=self.rb_im01, variable=self.var, value=1, width=48, indicatoron=False)
        self.rb1.pack(side=LEFT, padx=5, pady=5)
        #tooltip = Tooltip(self.rb1, "Округление до десятых")
        self.rb2 = tk.Radiobutton(self.rb_frame, image=self.rb_im1, selectimage=self.rb_im001, variable=self.var, value=2, width=48, indicatoron=False)
        self.rb2.pack(side=LEFT, padx=5, pady=5)
        #tooltip = Tooltip(self.rb2, "Округление до сотых")
        self.rb3 = tk.Radiobutton(self.rb_frame, image=self.rb_im2,  selectimage=self.rb_im0001, variable=self.var, value=3, width=48, indicatoron=False)
        self.rb3.pack(side=LEFT, padx=5, pady=5)
        #tooltip = Tooltip(self.rb3, "Округление до тысячных")

        self.print_pdf_bt = tk.Button(self.buttons_frame, text="Печать в PDF", cursor='hand2', relief=tk.GROOVE, font=("Helvetica", 10, "bold"), bg='gray', width=26, height=2, command=self.save_to_pdf)
        self.print_pdf_bt.grid(row=1, column=0, padx=5, pady=5)
        self.tooltip = Tooltip(self.print_pdf_bt, "Сохранить отчёт в pdf")
    
    def set_active_base_entry(self, event):
        self.active_base_entry = event.widget


    def show_base_ink_list(self):
        if not self.active_base_entry:
            show_warning(self.win, "Выбор поля", "Сначала выберите поле базовой краски")
            return
    
        self.ink_dropdown.show(self.active_base_entry)
    
    
    def hide_ink_list(self, event):
        if not isinstance(event.widget, tk.Entry):
            self.ink_dropdown.hide()
     

    def open_number_keyboard_for_entry2(self, event):
        self.number_keyboard.open_keyboard_number(self.Entry2)

    def open_text_keyboard_for_entry1(self, event):
        self.text_keyboard.open_keyboard_text(self.Entry1)

    def bind_events(self):
        for mass in [self.mass1, self.mass2, self.mass3, self.mass4, self.mass5, self.mass6, self.mass7, self.mass8, self.mass9, self.mass10]:
            mass.bind('<Button-2>', self.calc_functions_custom.update_entry_values)
    
    def close_all_toplevels_except(self, keep_window):
        """Закрывает все окна Toplevel, кроме указанного."""
        for window in self.root.winfo_children():
            if isinstance(window, tk.Toplevel) and window != keep_window:
                window.destroy()
    
    #Функции калькуляции
    def calculate_pantone(self):
        self.calc_functions_custom.calculate_ink_custom()

    def calculate_percent(self):
        self.calc_functions_custom.calculate_percent_custom()

    def update_label_text(self, new_text):
        self.label_name_color.config(text=new_text)

    def check_sum(self, event, tooltip):
        total = Decimal(0)
        entries = [
            self.percent1, self.percent2, self.percent3, self.percent4,
            self.percent5, self.percent6, self.percent7, self.percent8,
            self.percent9, self.percent10
        ]
        
        for entry in entries:
            try:
                value = Decimal(entry.get())
                total += value
            except InvalidOperation:
                pass  # Пропускаем значения, которые не являются числами
    
        logger.debug("Total: %s", total)  # Отладка: проверка суммы
    
        if total > Decimal(100):
            if total > Decimal(100):
                show_warning(
                    self.win,  # передаёшь self.win при вызове
                    "Предупреждение",
                    "Сумма процентов превышает значение 100."
                )
        else:
            logger.info("Remaining: %s", 100 - total)
    
        remaining = Decimal(100) - total
        tooltip.text = f"{remaining}"
        tooltip.show_tooltip()
    # Очистка всех полей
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

        if palette_name == "Flexo":
            self.show_all_flexo_colors()

        elif self.listbox:
            self.listbox.destroy()
            self.listbox = None
            self.clear_entries()

#Универсальный показ цветов:            
    def show_all_colors(self):
        palette = self.menu_bar.selected_palette.get()
        colors = self.db_handler.get_color_names(palette)
    
        if not colors:
            return
    
        if not self.listbox:
            self.listbox = tk.Listbox(self.win, width=80, relief=tk.FLAT, bg="#FCE85F")
            self.listbox.bind("<<ListboxSelect>>", self.select_suggestion)
    
        self.listbox.place(x=300, y=80)
        self.listbox.delete(0, tk.END)
    
        for color in colors:
            self.listbox.insert(tk.END, color[0])
        self.listbox.bind("<Button-1>", lambda e: e.widget.focus_set())

#Закрытие списка Listbox:
    def hide_listbox(self, event=None):
        if self.listbox:
            self.listbox.destroy()#place_forget()
            self.listbox = None
  
#🔹 Подсказки при вводе:    
    def show_suggestions(self, event=None):
        query = self.Entry1.get().strip()
    
        # если меньше 2 символов — скрываем список
        if len(query) < 2:
            if self.listbox:
                self.listbox.destroy()#place_forget()
                self.listbox = None
            return
    
        palette = self.menu_bar.selected_palette.get()
        suggestions = self.db_handler.get_color_names(palette, query)
    
        if not suggestions:
            if self.listbox:
                self.listbox.destroy()#place_forget()
            return
    
        if not self.listbox:
            self.listbox = tk.Listbox(
                self.win,
                width=80,
                relief=tk.FLAT,
                bg="#FCE85F"
            )
            self.listbox.bind("<<ListboxSelect>>", self.select_suggestion)
    
        self.listbox.place(x=320, y=80)
        self.listbox.delete(0, tk.END)
    
        for s in suggestions:
            self.listbox.insert(tk.END, s[0])
    

#🔹 Выбор цвета:    
    def select_suggestion(self, event):
        if not self.listbox.curselection():
            return
    
        value = self.listbox.get(self.listbox.curselection()[0])
        self.Entry1.delete(0, tk.END)
        self.Entry1.insert(0, value)
        logger.info("Entry1: %s", value)
        #self.listbox.place_forget()
        self.listbox.destroy()
        self.listbox = None
        self.fill_ink_info()
    
#🔹 Заполнение данных:    
    def fill_ink_info(self):
        name = self.Entry1.get()
        palette = self.menu_bar.selected_palette.get()
    
        info = self.db_handler.get_color_info(palette, name)
        if not info:
            return
    
        if palette == "Pantone":
            self.process_pantone_info(info)
        elif palette == "Custom":
            self.process_custom_info(info)
        elif palette == "Flexo":
            self.process_flexo_info(info)
    

    
    def process_pantone_info(self, info):
        count_info = len(info)
        logger.debug("count_info=%r", count_info)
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
            logger.info("Unexpected tuple length.")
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

        current_color = self.simple_color.cget('bg')
    
        if current_color:
            pyperclip.copy(current_color)
    
        # 🔒 временно поднимаем окно
        self.win.attributes('-topmost', True)
        self.win.update_idletasks()
    
        color = askcolor(
            color=current_color,
            parent=self.win
        )
    
        # возвращаем нормальный режим (но остаётся поверх master)
        self.win.attributes('-topmost', True)
    
        if color and color[1]:
            self.simple_color.configure(bg=color[1])
            self.selected_hex_code = color[1]
        else:
            self.selected_hex_code = None
            show_error(self.win,
                "Ошибка",
                "Цвет не был выбран."
                
            )
    

    
    def save_data_to_database(self):
        name = self.Entry1.get().strip()
        
        base_colors = [
            self.ink1.get(), self.ink2.get(), self.ink3.get(), self.ink4.get(),
            self.ink5.get(), self.ink6.get(), self.ink7.get(), self.ink8.get(),
            self.ink9.get(), self.ink10.get()
        ]
    
        percent_colors = [
            self.percent1.get(), self.percent2.get(), self.percent3.get(), self.percent4.get(),
            self.percent5.get(), self.percent6.get(), self.percent7.get(), self.percent8.get(),
            self.percent9.get(), self.percent10.get()
        ]
    
        # убираем пустые
        used_inks = [c.strip() for c in base_colors if c.strip()]
    
        # проверка дубликатов
        if len(used_inks) != len(set(used_inks)):
            show_error(self.win, 
                "Ошибка",
                "В составе есть повторяющиеся названия красок.\n"
                "Каждая краска должна быть уникальной."
            )
            return
    
        desc = self.description_color_text.get("1.0", tk.END).strip()
    
        if not name:
            show_error(self.win, "Ошибка", "Имя не может быть пустым.")
            return
    
        if not self.selected_hex_code:
            show_error(self.win, "Ошибка", "Цвет не был выбран.")
            return
    
        palette = self.menu_bar.selected_palette.get()
    
        data = {
            'name': name,
            'hex_code': self.selected_hex_code,
            'base_color1': base_colors[0], 'percent_color1': percent_colors[0],
            'base_color2': base_colors[1], 'percent_color2': percent_colors[1],
            'base_color3': base_colors[2], 'percent_color3': percent_colors[2],
            'base_color4': base_colors[3], 'percent_color4': percent_colors[3],
            'base_color5': base_colors[4], 'percent_color5': percent_colors[4],
            'base_color6': base_colors[5], 'percent_color6': percent_colors[5],
            'base_color7': base_colors[6], 'percent_color7': percent_colors[6],
            'base_color8': base_colors[7], 'percent_color8': percent_colors[7],
            'base_color9': base_colors[8], 'percent_color9': percent_colors[8],
            'base_color10': base_colors[9], 'percent_color10': percent_colors[9],
            'description': desc
        }
    
        # ===== СОХРАНЕНИЕ РЕЦЕПТА =====
        if palette == "Custom":
            if self.db_handler.check_unique_name(name):
                show_error(self.win, "Ошибка", "Имя уже существует.")
                return
            self.db_handler.insert_new_data("Castom_color_palette", data)
    
        elif palette == "Flexo":
            if self.db_handler.check_unique_name_flex(name):
                show_error(self.win, "Ошибка", "Имя уже существует.")
                return
            self.db_handler.insert_new_data("flexo_color_palette", data)
    
        else:
            return
    
    
        self.clear_entries_cast()
        self.clear_all_entries()
    
    

    def update_data(self):
        name = self.Entry1.get()
        base_colors = [self.ink1.get(), self.ink2.get(), self.ink3.get(), self.ink4.get(), self.ink5.get(), self.ink6.get(), self.ink7.get(), self.ink8.get(), self.ink9.get(), self.ink10.get()]
        percent_colors = [self.percent1.get(), self.percent2.get(), self.percent3.get(), self.percent4.get(), self.percent5.get(), self.percent6.get(), self.percent7.get(), self.percent8.get(), self.percent9.get(), self.percent10.get()]
        desc = self.description_color_text.get("1.0", tk.END).strip()  # Получаем описание цвета
    
        if not name:
            show_error(self.win, "Ошибка", "Имя не может быть пустым. Пожалуйста, введите имя.")
            return
    
        #if not self.db_handler.check_unique_name(name): #if not self.db_handler.check_unique_name(name):
        #    messagebox.showerror("Ошибка", f"Цвет с именем '{name}' не существует. Пожалуйста, введите существующее имя или используйте кнопку для создания нового цвета.")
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
            self.clear_entries_cast()
            show_info(self.win, "Успех", "Данные успешно обновлены.")
    
        elif selected_palette == "Flexo":   
            self.db_handler.update_existing_data("flexo_color_palette", data)
            self.clear_entries_cast()
            show_info(self.win, "Успех", "Данные успешно обновлены.")
        
        
        

    def delete_color(self):
        # Получаем имя для удаления из поля ввода
        name = self.Entry1.get()
        
        if not name:
            show_error(self.win, "Ошибка", "Пожалуйста, введите имя цвета для удаления.")
            return
    
        # Показываем диалоговое окно с подтверждением удаления
        confirm = ask_ok_cancel(
            self.win,
            "Подтверждение удаления",
            f"Вы уверены, что хотите удалить цвет '{name}'?"
        )
        if not confirm:
            return  # пользователь нажал Cancel
        
        if confirm:
            # Определяем выбранную палитру
            selected_palette = self.menu_bar.selected_palette.get()
            
            # Удаляем данные из соответствующей таблицы в зависимости от палитры
            if selected_palette == "Custom":
                self.db_handler.delete_castom_color(name)
            elif selected_palette == "Flexo":
                self.db_handler.delete_flexo_color(name)
            else:
                show_error(self.win, "Ошибка", "Выберите корректную палитру для удаления.")
                show_error(self.win, "Ошибка", "Палитра Pantone не должна редактироваться.")
                return
    
            self.clear_entries_cast()  # Очистка полей ввода
            show_info(self.win, "Успех", f"Цвет '{name}' успешно удалён из базы данных.")


    def clear_entries(self):
        for widget in self.win.winfo_children():
            if isinstance(widget, tk.Entry):
                widget.delete(0, tk.END)
    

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
            show_error(self.win, "Ошибка", f"Превышена максимальная длина ввода ({max_length} символов)")
            return False
        return True

    def read_serial_data(self):
        if self.menu_bar.serial_connection.serial_conn is not None and self.reading_data:
            data = self.menu_bar.serial_connection.serial_conn.readline()
            if data:
                try:
                    data_str = data.decode("ascii", errors="ignore").strip()
                    if data_str:
                        logger.info("SERIAL >> %s", data_str)
                except Exception:
                    logger.exception("Ошибка декодирования данных с COM-порта")
                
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
                    logger.exception("Error decoding or processing data")
        self.win.after(100, self.read_serial_data)  # Обновляем метод с помощью self.win.after
    def save_to_pdf(self):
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

    
        pdf_filename = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf")], initialfile=f"{entry1_replace}.pdf")


     
       #file_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel Files", "*.xlsx")], initialfile=f"{sheet_name}.xlsx")

        if pdf_filename:
            self.create_pdf(pdf_filename, data)
            self.print_pdf(pdf_filename)
            show_info(self.win, "Сохранение", f"Файл сохранён: {pdf_filename}")
        else:
            logger.info("Отменено сохранение файла.")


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
    def print_pdf(self, filename):
        # Specify the name of the printer
        printer_name = win32print.GetDefaultPrinter()
        
        # Use the default printer or specify a specific printer
        win32api.ShellExecute(
            0,
            "print",
            filename,
            f'/d:"{printer_name}"',
            ".",
            0
        )
    def select_output_field(self, entry):
        self.selected_output_field = entry
        self.reading_data = True  # Возобновляем прием данных при выборе нового виджета

    def close_connection(self):
        if self.conn:
            self.cursor.close()
            self.conn.close()
            logger.info("Соединение с базой данных закрыто.")
    def on_close(self):
        self.win.destroy()
        self.win = None  # Обнуляем ссылку на окно
        self.kalc_button.config(state=tk.NORMAL)  # Восстанавливаем состояние кнопки
 
    def run(self):
        #self.win.state('zoomed')
        self.win.mainloop()

if __name__ == '__main__':
    calculator = ColorSpotManager()#заменить на код ниже для создания пароля
    calculator.run()#заменить на код ниже для создания пароля
# root = tk.Tk()
    # root.geometry("0x0+0+0")  # маленькое невидимое окно
    # root.lift()  # поднимаем поверх всех окон
    # root.attributes('-topmost', True)
    # 
#    показываем окно логина
    # login = LoginDialog(root, correct_password="1234")
# 
    # if login.success:
        # root.destroy()
        # app = ColorSpotManager()
        # app.run()
    # else:
        # root.destroy()