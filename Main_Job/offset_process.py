# -*- coding: utf-8 -*-
import tkinter as tk
from database_handler import DatabaseHandler
from tkinter import messagebox
import fitz  # PyMuPDF
from PIL import Image, ImageTk, ImageDraw
from tkinter import filedialog
import datetime
import time
from datetime import datetime as dt
import openpyxl
import os
from tkinter import END
from openpyxl.styles import Border, Side
from openpyxl.styles import Alignment
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.units import cm
from text_manager import TextManager
from reportlab.lib.pagesizes import A5
from entry_manager import EntryManager
from ink_dropdown import InkDropdown

class OffsetProcess:
    def __init__(self, parent_frame, arcolad_app):
        self.db_handler = DatabaseHandler()
        self.arcolad_app = arcolad_app  # Сохраняем ссылку на ArcoladApp
        self.ink_dropdown = InkDropdown(parent_frame.winfo_toplevel(), self.db_handler)
        self.active_base_entry = None   # ← ДОБАВИТЬ ЭТУ СТРОКУ
        #Основной фрейм создания заказа
        self.f_ofset_job = tk.LabelFrame(parent_frame, text="Офсетная печать", bd=5, font=("Times", 13, "bold"), relief=tk.FLAT, labelanchor='n')
        self.f_ofset_job.pack(expand=True, fill="both", ipadx=15, ipady=15)
          
         #Фрейм для названия номера и даты заказа
        self.ofset_name_number_f = tk.LabelFrame(self.f_ofset_job, bd=3, relief="solid")
        self.ofset_name_number_f.grid(row=0, column=0, rowspan=3, columnspan=4, padx=5, pady=5, sticky=tk.W+tk.E)
        #Название заказа
        self.entry1_var = tk.StringVar()
        self.entry1_label = tk.Label(self.ofset_name_number_f, text='Название заказа: ')
        self.entry1 = tk.Entry(self.ofset_name_number_f, textvariable=self.entry1_var, width=60, insertwidth=3)
        self.entry_manager = EntryManager(self.entry1)  # Передаем Frame в EntryManager

         # Встраиваем TextManager в другой интерфейс
        #self.text_manager = TextManager(self.entry1)  # Передаем Frame в TextManager
        self.entry1_label.grid(row=0, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry1.grid(row=0, column=1, padx=3, pady=3)
        self.setup_validation(self.entry1, 100)

        self.entry_date_var = tk.StringVar()
        self.entry_date_label = tk.Label(self.ofset_name_number_f, text='Дата:')
        self.entry_date_label.bind('<Button-1>', self.insert_date)
        self.entry_date = tk.Entry(self.ofset_name_number_f, textvariable=self.entry_date_var, width=10)
        self.entry_date_label.grid(row=0, column=6,padx=3, pady=3, sticky=tk.E)
        self.entry_date.grid(row=0, column=7, padx=3, pady=3)
        # Номер заказа 
        self.entry2_var = tk.StringVar()
        self.entry2_label = tk.Label(self.ofset_name_number_f, text='Номер заказа №:')
        self.entry2 = tk.Entry(self.ofset_name_number_f, textvariable=self.entry2_var, width=12, insertwidth=3)
        self.entry_manager = EntryManager(self.entry2)  # Передаем Frame в EntryManager
        self.entry2_label.grid(row=0, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry2.grid(row=0, column=3, padx=3, pady=3, sticky=tk.W)
        self.setup_validation(self.entry2, 10)
        # Машина
        self.entry6_var = tk.StringVar()
        self.entry6_label = tk.Label(self.ofset_name_number_f, text='Машина: ')
        self.entry6 = tk.Entry(self.ofset_name_number_f, textvariable=self.entry6_var, width=12, insertwidth=3)
        self.entry6_label.grid(row=0, column=4, padx=3, pady=3, sticky=tk.E)
        self.entry6.grid(row=0, column=5, padx=3, pady=3, sticky=tk.W)

        # Тираж
        self.entry3_var = tk.StringVar()
        self.entry3_label = tk.Label(self.ofset_name_number_f, text='Тираж: ')
        self.entry3 = tk.Entry(self.ofset_name_number_f, textvariable=self.entry3_var, width=12, insertwidth=3)
        self.entry3_label.grid(row=1, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry3.grid(row=1, column=1, padx=3, pady=3, sticky=tk.W)

         # Размер готового изделия (мм):
        self.entry4_var = tk.StringVar()
        self.entry4_label = tk.Label(self.ofset_name_number_f, text='Размер готового изделия (мм): ')
        self.entry4 = tk.Entry(self.ofset_name_number_f, textvariable=self.entry4_var, width=12, insertwidth=3)
        self.entry4_label.grid(row=1, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry4.grid(row=1, column=3, padx=3, pady=3, sticky=tk.W)

          # Штук на листе:
        self.entry5_var = tk.StringVar()
        self.entry5_label = tk.Label(self.ofset_name_number_f, text='Кол-во на листе: ')
        self.entry5 = tk.Entry(self.ofset_name_number_f, textvariable=self.entry5_var, width=5, insertwidth=3)
        self.entry5_label.grid(row=1,  column=4, padx=3, pady=3, sticky=tk.E)
        self.entry5.grid(row=1, column=5, padx=3, pady=3, sticky=tk.W)
        self.setup_validation(self.entry5, 4)

        # Материал (название)
        self.entry_name_var = tk.StringVar()
        self.entry_name_label = tk.Label(self.ofset_name_number_f, text='Материал (название):')
        self.entry_name = tk.Entry(self.ofset_name_number_f, textvariable=self.entry_name_var, width=40, insertwidth=3)
        self.entry_manager = EntryManager(self.entry_name)  # Передаем Frame в EntryManager
        self.entry_name_label.grid(row=2, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry_name.grid(row=2, column=1, padx=3, pady=3, sticky=tk.W)
        

        # Формат(мм)
        self.entry_size_var = tk.StringVar()
        self.entry_size_label = tk.Label(self.ofset_name_number_f, text='Формат(мм):')
        self.entry_size = tk.Entry(self.ofset_name_number_f, textvariable=self.entry_size_var, width=12, insertwidth=3)
        self.entry_size_label.grid(row=2, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_size.grid(row=2, column=3, padx=3, pady=3, sticky=tk.W)
        

        # Плотность
        self.entry_density_var = tk.StringVar()
        self.entry_density_label = tk.Label(self.ofset_name_number_f, text='Плотность(г/м²):')
        self.entry_density = tk.Entry(self.ofset_name_number_f, textvariable=self.entry_density_var, width=5, insertwidth=3)
        self.entry_density_label.grid(row=2, column=4, padx=3, pady=5, sticky=tk.E)
        self.entry_density.grid(row=2, column=5, padx=3, pady=5, sticky=tk.W)
        self.setup_validation(self.entry_density, 3)
        
         # Получено со склада
        self.entry_countstock_var = tk.StringVar()
        self.entry_countstock_label = tk.Label(self.f_ofset_job, text='Получено со склада:')
        self.entry_countstock = tk.Entry(self.f_ofset_job, textvariable=self.entry_countstock_var, width=12, insertwidth=3)
        self.entry_countstock_label.grid(row=3, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countstock.grid(row=3, column=3, padx=3, pady=3, sticky=tk.W)


        # Отпечатано:
        self.entry_countprint_var = tk.StringVar()
        self.entry_countprint_label = tk.Label(self.f_ofset_job, text='Отпечатано:')
        self.entry_countprint = tk.Entry(self.f_ofset_job, textvariable=self.entry_countprint_var, width=12)
        self.entry_countprint_label.grid(row=4, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countprint.grid(row=4, column=3, padx=3, pady=3, sticky=tk.W)
        

        # создание поля ввода с Label
        self.entry_countprintend_var = tk.StringVar()
        self.entry_countprintend_label = tk.Label(self.f_ofset_job, text='Остаток:')
        self.entry_countprintend = tk.Entry(self.f_ofset_job, textvariable=self.entry_countprintend_var, width=12)
        self.entry_countprintend_label.grid(row=5, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countprintend.grid(row=5, column=3, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry_countprintsetup_var = tk.StringVar()
        self.entry_countprintsetup_label = tk.Label(self.f_ofset_job, text='Приладка/запуск:')
        self.entry_countprintsetup = tk.Entry(self.f_ofset_job, textvariable=self.entry_countprintsetup_var, width=12)
        self.entry_countprintsetup_label.grid(row=6, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countprintsetup.grid(row=6, column=3, padx=3, pady=3, sticky=tk.W)


         # создание поля ввода с Label
        self.entry_sizeplate_var = tk.StringVar()
        self.entry_sizeplate_label = tk.Label(self.f_ofset_job, text='Размер печатных форм(мм):')
        self.entry_sizeplate = tk.Entry(self.f_ofset_job, textvariable=self.entry_sizeplate_var, width=12)
        self.entry_sizeplate_label.grid(row=7, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_sizeplate.grid(row=7, column=3, padx=3, pady=3, sticky=tk.W)

          # создание поля ввода с Label
        self.entry_countplate_var = tk.StringVar()
        self.entry_countplate_label = tk.Label(self.f_ofset_job, text='Количество печатных форм:')
        self.entry_countplate = tk.Entry(self.f_ofset_job, textvariable=self.entry_countplate_var, width=5)
        self.entry_countplate_label.grid(row=8, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countplate.grid(row=8, column=3, padx=3, pady=3, sticky=tk.W)

        
          # создание поля ввода с Label
        self.entry_rabberofset_var = tk.StringVar()
        self.entry_rabberofset_label = tk.Label(self.f_ofset_job, text='Офсетная резина(шт):')
        self.entry_rabberofset = tk.Entry(self.f_ofset_job, textvariable=self.entry_rabberofset_var, width=5)
        self.entry_rabberofset_label.grid(row=9, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_rabberofset.grid(row=9, column=3, padx=3, pady=3, sticky=tk.W)
        
        # создание поля ввода с Label
        self.entry14_var = tk.StringVar()
        self.entry14_label = tk.Label(self.f_ofset_job, text='Расход спирта: ')
        self.entry14 = tk.Entry(self.f_ofset_job, textvariable=self.entry14_var, width=5)
        self.entry14_label.grid(row=10, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry14.grid(row=10, column=3, padx=3, pady=3, sticky=tk.W)


         # создание поля ввода с Label
        self.entry15_var = tk.StringVar()
        self.entry15_label = tk.Label(self.f_ofset_job, text='PH название:')
        self.entry15 = tk.Entry(self.f_ofset_job, textvariable=self.entry15_var, width=35, insertwidth=3)
        self.entry_manager = EntryManager(self.entry15)  # Передаем Frame в EntryManager
        self.entry15_label.grid(row=11, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry15.grid(row=11, column=3, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry16_var = tk.StringVar()
        self.entry16_label = tk.Label(self.f_ofset_job, text='PH количество:')
        self.entry16 = tk.Entry(self.f_ofset_job, textvariable=self.entry16_var, width=5, insertwidth=3)
        self.entry16_label.grid(row=12, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry16.grid(row=12, column=3, padx=3, pady=3, sticky=tk.W)
        #self.f_label_ink = tk.LabelFrame(self.f_ofset_job, text='Расход краски/лака', bd=2, relief=tk.FLAT, labelanchor='nw')
        #self.f_label_ink.grid(row=3, column=0)
         # создание поля ввода с Label
        self.entry7_var = tk.StringVar()
        self.entry7_label = tk.Label(self.f_ofset_job, text='Производитель краски/лака: ')
        self.entry7 = tk.Entry(self.f_ofset_job, textvariable=self.entry7_var, width=60, insertwidth=3)
        self.entry_manager = EntryManager(self.entry7)  # Передаем Frame в EntryManager
        self.entry7_label.grid(row=3, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry7.grid(row=3, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry8_1_var = tk.StringVar()
        self.entry8_1_label = tk.Label(self.f_ofset_job, text='Название краски/лака 1секция: ')
        self.entry8_1 = tk.Entry(self.f_ofset_job, textvariable=self.entry8_1_var, width=50, insertwidth=3)
        self.entry8_1.bind("<Button-1>", self.show_base_ink_list)
        self.entry_manager = EntryManager(self.entry8_1)  # Передаем Frame в EntryManager
        self.entry8_1_label.grid(row=4, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry8_1.grid(row=4, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry8_var = tk.StringVar()
        self.entry8_label = tk.Label(self.f_ofset_job, text='Расход краски/лака 1секция: ')
        self.entry8 = tk.Entry(self.f_ofset_job, textvariable=self.entry8_var, width=5, insertwidth=3)
        self.entry_manager = EntryManager(self.entry8)  # Передаем Frame в EntryManager
        self.entry8_label.grid(row=5, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry8.grid(row=5, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry9_1_var = tk.StringVar()
        self.entry9_1_label = tk.Label(self.f_ofset_job, text='Название краски/лака 2секция: ')
        self.entry9_1 = tk.Entry(self.f_ofset_job, textvariable=self.entry9_1_var, width=50, insertwidth=3)
        self.entry9_1.bind("<Button-1>", self.show_base_ink_list)
        self.entry_manager = EntryManager(self.entry9_1)  # Передаем Frame в EntryManager
        self.entry9_1_label.grid(row=6, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry9_1.grid(row=6, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry9_var = tk.StringVar()
        self.entry9_label = tk.Label(self.f_ofset_job, text='Расход краски/лака 2секция: ')
        self.entry9 = tk.Entry(self.f_ofset_job, textvariable=self.entry9_var, width=5, insertwidth=3)
        self.entry_manager = EntryManager(self.entry9)  # Передаем Frame в EntryManager
        self.entry9_label.grid(row=7, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry9.grid(row=7, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry10_1_var = tk.StringVar()
        self.entry10_1_label = tk.Label(self.f_ofset_job, text='Название краски/лака 3секция: ')
        self.entry10_1 = tk.Entry(self.f_ofset_job, textvariable=self.entry10_1_var, width=50, insertwidth=3)
        self.entry10_1.bind("<Button-1>", self.show_base_ink_list)
        self.entry_manager = EntryManager(self.entry10_1)  # Передаем Frame в EntryManager
        self.entry10_1_label.grid(row=8, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry10_1.grid(row=8, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry10_var = tk.StringVar()
        self.entry10_label = tk.Label(self.f_ofset_job, text='Расход краски/лака 3секция: ')
        self.entry10 = tk.Entry(self.f_ofset_job, textvariable=self.entry10_var, width=5, insertwidth=3)
        self.entry_manager = EntryManager(self.entry10)  # Передаем Frame в EntryManager
        self.entry10_label.grid(row=9, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry10.grid(row=9, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry11_1_var = tk.StringVar()
        self.entry11_1_label = tk.Label(self.f_ofset_job, text='Название краски/лака 4секция: ')
        self.entry11_1 = tk.Entry(self.f_ofset_job, textvariable=self.entry11_1_var, width=50, insertwidth=3)
        self.entry11_1.bind("<Button-1>", self.show_base_ink_list)
        self.entry_manager = EntryManager(self.entry11_1)  # Передаем Frame в EntryManager
        self.entry11_1_label.grid(row=10, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry11_1.grid(row=10, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry11_var = tk.StringVar()
        self.entry11_label = tk.Label(self.f_ofset_job, text='Расход краски/лака 4секция: ')
        self.entry11 = tk.Entry(self.f_ofset_job, textvariable=self.entry11_var, width=5, insertwidth=3)
        self.entry_manager = EntryManager(self.entry11)  # Передаем Frame в EntryManager
        self.entry11_label.grid(row=11, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry11.grid(row=11, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry12_1_var = tk.StringVar()
        self.entry12_1_label = tk.Label(self.f_ofset_job, text='Название краски/лака 5секция: ')
        self.entry12_1 = tk.Entry(self.f_ofset_job, textvariable=self.entry12_1_var, width=50, insertwidth=3)
        self.entry12_1.bind("<Button-1>", self.show_base_ink_list)
        self.entry_manager = EntryManager(self.entry12_1)  # Передаем Frame в EntryManager
        self.entry12_1_label.grid(row=12, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry12_1.grid(row=12, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry12_var = tk.StringVar()
        self.entry12_label = tk.Label(self.f_ofset_job, text='Расход краски/лака 5секция: ')
        self.entry12 = tk.Entry(self.f_ofset_job, textvariable=self.entry12_var, width=5, insertwidth=3)
        self.entry_manager = EntryManager(self.entry12)  # Передаем Frame в EntryManager
        self.entry12_label.grid(row=13, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry12.grid(row=13, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry13_1_var = tk.StringVar()
        self.entry13_1_label = tk.Label(self.f_ofset_job, text='Лак название: ')
        self.entry13_1 = tk.Entry(self.f_ofset_job, textvariable=self.entry13_1_var, width=50, insertwidth=3)
        self.entry13_1.bind("<Button-1>", self.show_base_ink_list)
        self.entry_manager = EntryManager(self.entry13_1)  # Передаем Frame в EntryManager
        self.entry13_1_label.grid(row=14, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry13_1.grid(row=14, column=1, padx=3, pady=3, sticky=tk.W)
        
        # создание поля ввода с Label
        self.entry13_var = tk.StringVar()
        self.entry13_label = tk.Label(self.f_ofset_job, text='Лак расход: ')
        self.entry13 = tk.Entry(self.f_ofset_job, textvariable=self.entry13_var, width=5, insertwidth=3)
        self.entry_manager = EntryManager(self.entry13)  # Передаем Frame в EntryManager
        self.entry13_label.grid(row=15, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry13.grid(row=15, column=1, padx=3, pady=3, sticky=tk.W)


        # создание поля ввода с Label
        self.entry17_var = tk.StringVar()
        self.entry17_label = tk.Label(self.f_ofset_job, text='Очиститель название:')
        self.entry17 = tk.Entry(self.f_ofset_job, textvariable=self.entry17_var, width=50, insertwidth=3)
        self.entry_manager = EntryManager(self.entry17)  # Передаем Frame в EntryManager
        self.entry17_label.grid(row=16, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry17.grid(row=16, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry18_var = tk.StringVar()
        self.entry18_label = tk.Label(self.f_ofset_job, text='Очиститель количество:')
        self.entry18 = tk.Entry(self.f_ofset_job, textvariable=self.entry18_var, width=5, insertwidth=3)
        self.entry_manager = EntryManager(self.entry18)  # Передаем Frame в EntryManager
        self.entry18_label.grid(row=17, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry18.grid(row=17, column=1, padx=3, pady=3, sticky=tk.W)

 # создание поля ввода с Label
        self.entry19_var = tk.StringVar()
        self.entry19_label = tk.Label(self.f_ofset_job, text='Прочее название:')
        self.entry19 = tk.Entry(self.f_ofset_job, textvariable=self.entry19_var, width=35, insertwidth=3)
        self.entry_manager = EntryManager(self.entry19)  # Передаем Frame в EntryManager
        self.entry19_label.grid(row=13, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry19.grid(row=13, column=3, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry20_var = tk.StringVar()
        self.entry20_label = tk.Label(self.f_ofset_job, text='Прочее количество:')
        self.entry20 = tk.Entry(self.f_ofset_job, textvariable=self.entry20_var, width=5, insertwidth=3)
        self.entry_manager = EntryManager(self.entry20)  # Передаем Frame в EntryManager
        self.entry20_label.grid(row=14, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry20.grid(row=14, column=3, padx=3, pady=3, sticky=tk.W)

          # создание поля ввода с Label
        self.entry21_var = tk.StringVar()
        self.entry21_label = tk.Label(self.f_ofset_job, text='Повтор заказа:')
        self.entry21 = tk.Entry(self.f_ofset_job, textvariable=self.entry21_var, width=5, insertwidth=3)
        self.entry21_label.grid(row=15, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry21.grid(row=15, column=3, padx=3, pady=3, sticky=tk.W)

          # создание поля ввода с Label
        self.entry22_var = tk.StringVar()
        self.entry22_label = tk.Label(self.f_ofset_job, text='Толщина')
        self.entry22 = tk.Entry(self.f_ofset_job, textvariable=self.entry22_var, width=5, insertwidth=3)
        self.entry22_label.grid(row=16, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry22.grid(row=16, column=3, padx=3, pady=3, sticky=tk.W)

          # создание поля ввода с Label
        self.entry23_var = tk.StringVar()
        self.entry23_button = tk.Button(self.f_ofset_job, text='Путь к .COL файлу:', command=self.open_file_col)
        self.entry23 = tk.Entry(self.f_ofset_job, textvariable=self.entry23_var, width=65, insertwidth=3)
        self.entry_manager = EntryManager(self.entry23)  # Передаем Frame в EntryManager
        self.entry23_button.grid(row=17, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry23.grid(row=17, column=3, padx=3, pady=3, sticky=tk.W)

        self.entry24_var = tk.StringVar()
        self.entry24_button = tk.Button(self.f_ofset_job, text='Путь к .PDF-файлу:', command=self.open_file_dialog)
        self.entry24 = tk.Entry(self.f_ofset_job, textvariable=self.entry24_var, width=65, insertwidth=3)
        self.entry_manager = EntryManager(self.entry24)  # Передаем Frame в EntryManager
        self.entry24_button.grid(row=18, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry24.grid(row=18, column=3, padx=3, pady=3, sticky=tk.W)
        
        self.pdf_button = tk.Button(self.f_ofset_job, text=' PDF предосмотр  ', command=self.open_pdf)
        self.pdf_button.grid(row=19, column=2, padx=3, pady=3, sticky=tk.E)

        self.entry_desc_var = tk.StringVar()
        self.description_label = tk.Label(self.f_ofset_job, text='Примечания')
        self.description_text = tk.Entry(self.f_ofset_job, text=self.entry_desc_var, width=65)
        self.entry_manager = EntryManager(self.description_text)  # Передаем Frame в EntryManager
        self.description_label.grid(row=18, column=0, padx=3, pady=3, sticky=tk.E)
        self.description_text.grid(row=18, column=1, padx=3, pady=3, sticky=tk.W)

        self.count_color_var =tk.StringVar()
        self.count_color_label = tk.Label(self.f_ofset_job, text='Порядок наложения цветов')
        self.count_color_entry = tk.Entry(self.f_ofset_job, text=self.count_color_var, width=65)
        self.entry_manager = EntryManager(self.count_color_entry)  # Передаем Frame в EntryManager
        self.count_color_label.grid(row=19, column=0, padx=3, pady=3, sticky=tk.E)
        self.count_color_entry.grid(row=19, column=1, columnspan=5, pady=3, sticky=tk.W)

        

        self.frame_tools_offset = tk.LabelFrame(self.f_ofset_job, bd=2, relief="solid")
        self.frame_tools_offset.grid(row=20, column=0, columnspan=4, padx=5, pady=5, sticky=tk.W+tk.E)
        
        self.button_tools_offset = tk.Button(self.frame_tools_offset, command= self.on_close)
        self.button_tools_offset.image = tk.PhotoImage(file='./image/cancel.png')
        self.button_tools_offset.config(image=self.button_tools_offset.image)
        self.button_tools_offset.pack(side="left", ipadx=2, ipady=2)
        self.save_button = tk.Button(self.frame_tools_offset, text="Создать отчёт в Excel", width=20, command=self.save_to_excel)
        #self.save_button.image = tk.PhotoImage(file='./image/01 Excel.png')
        #self.save_button.config(image=self.save_button.image)
        self.save_button.pack(side="left", ipadx=2, ipady=2)

        self.save_button_pdf = tk.Button(self.frame_tools_offset, text="Создать отчёт в PDF", width=20, command=self.save_to_pdf)
        #self.save_button_pdf.image = tk.PhotoImage(file='./image/acrobat_6_document.png')
        #self.save_button_pdf.config(image=self.save_button_pdf.image)
        self.save_button_pdf.pack(side="left", ipadx=2, ipady=2)
        self.update_button = tk.Button(self.frame_tools_offset, text="Обновить", width=20, command=self.update_data)
        self.update_button.pack(side="left", ipadx=2, ipady=2)

        self.button_clean = tk.Button(self.frame_tools_offset, text="Очистить", width=20, command=self.clear_all_entries)
        self.button_clean.pack(side="left", ipadx=2, ipady=2)

        self.button_save_db = tk.Button(self.frame_tools_offset, text="Сохранить", width=20, command=self.insert_data)
        self.button_save_db.pack(side="left", ipadx=2, ipady=2)

    def insert_date(self, event):
        # Get the current date and insert it into the Entry
        current_date = dt.now().date()
        formatted_date = current_date.strftime('%d.%m.%Y')
        self.entry_date.delete(0, END)
        self.entry_date.insert(0, formatted_date)
        self.entry_date.focus_set()  # Set focus on the date entry
        return formatted_date  # Возвращаем форматированную дату
    def set_active_base_entry(self, event):
        self.active_base_entry = event.widget


    def show_base_ink_list(self, event):
        self.active_base_entry = event.widget
        self.ink_dropdown.show(self.active_base_entry)
    
    
    def hide_ink_list(self, event):
        if not isinstance(event.widget, tk.Entry):
            self.ink_dropdown.hide()

    def validate_date(self, new_text):
        # Validate date format (dd.mm.yyyy)
        return re.match(r'^\d{1,2}\.\d{1,2}\.\d{4}$', new_text) is not Non
    def setup_validation(self, widget, max_length, validate_func=None):
        if validate_func is None:
            validate_func = self.validate_entry  # Use default validation if none provided
        validation_cmd = widget.register(lambda P, max_length=max_length: validate_func(P, max_length))
        widget.config(validate="key", validatecommand=(validation_cmd, '%P'))

    def validate_entry(self, new_text, max_length):
        if len(new_text) > max_length:
            # Выводите сообщение об ошибке с информацией о предельной длине символов
            messagebox.showerror("Ошибка", f"Превышена максимальная длина ввода ({max_length} символов)", parent=self.f_ofset_job)  # Изменение: добавлен параметр parent
            return False
        return True

    def open_file_dialog(self):
        
        pdf_file_path = self.entry24_var.get()  # Получаем путь к PDF-файлу из поля entry24
        # Если поле пустое, открываем диалоговое окно для выбора файла
        if not pdf_file_path:
               # Устанавливаем начальный каталог на папку PDF_JOBS
            initial_dir_pdf = os.path.join(os.getcwd(), 'PDF_JOBS')
        
            # Открываем диалоговое окно с указанным начальным каталогом
            pdf_file_path = filedialog.askopenfilename(initialdir=initial_dir_pdf, filetypes=[("PDF files", "*.pdf")])
             # Если пользователь выбрал файл, обновляем поле и переменную
            if pdf_file_path:
                self.entry24_var.set(pdf_file_path)
                self.entry24.delete(0, tk.END)
                self.entry24.insert(0, pdf_file_path) 
                self.open_pdf()
            else:
                return 
    
    def open_file_col(self):
        col_file_path = self.entry23_var.get()# Получаем путь к COL-файлу из поля entry23
        if not col_file_path:
            initial_dir_col = os.path.join(os.getcwd(), 'Col_files')
            col_file_path = filedialog.askopenfilename(initialdir=initial_dir_col, filetypes=[("COL files", "*.col")])
            if col_file_path:
                self.entry23_var.set(col_file_path)
                self.entry23.delete(0, tk.END)
                self.entry23.insert(0, col_file_path)
            else:
                return

    
        
                
    def open_pdf(self):
        pdf_file_path = self.entry24_var.get()  # Получаем путь к PDF-файлу из поля entry24
        if not pdf_file_path:
            return
    
        # Создаем новое окно Toplevel
        self.pdf_window = tk.Toplevel(self.f_ofset_job)
        self.pdf_window.title("PDF Viewer")
    
        # Создаем холст на новом окне
        self.canvas_show_pdf = tk.Canvas(self.pdf_window, width=800, height=400)
        self.canvas_show_pdf.pack()
    
        # Показываем PDF-файл на холсте
        self.show_pdf_on_canvas(pdf_file_path)
    
    def show_pdf_on_canvas(self, pdf_file_path):
        doc = fitz.open(pdf_file_path)
    
        for i in range(doc.page_count):
            page = doc.load_page(i)
            pix = page.get_pixmap()
            pil_img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            pil_img = pil_img.convert("RGBA")
    
            # Convert PIL image to Tkinter PhotoImage
            tk_image = ImageTk.PhotoImage(pil_img)
    
            # Update the canvas size to fit the new image
            self.canvas_show_pdf.config(width=tk_image.width(), height=tk_image.height())
    
            # Display the image on the canvas
            canvas_image_item = self.canvas_show_pdf.create_image(0, 0, anchor=tk.NW, image=tk_image)
            self.canvas_show_pdf.image = tk_image  # Keep a reference to prevent garbage collection
            self.image_item = canvas_image_item  # Set the image_item attribute
    
            # Bind mouse events to the canvas for moving the image
            self.canvas_show_pdf.bind("<ButtonPress-1>", self.on_canvas_click)
            self.canvas_show_pdf.bind("<B1-Motion>", self.on_canvas_drag)
    
    def on_canvas_click(self, event):
            self.start_x = event.x
            self.start_y = event.y

    def on_canvas_drag(self, event):
        delta_x = event.x - self.start_x
        delta_y = event.y - self.start_y

        self.canvas_show_pdf.move(self.image_item, delta_x, delta_y)

        self.start_x = event.x
        self.start_y = event.y

    # Очистка всех полей
    def clear_all_entries(self):

        self.entry1.delete(0, END)
        self.entry_date.delete(0, END)
        self.entry2.delete(0, END)
        self.entry6.delete(0, END)
        self.entry_name.delete(0, END)
        self.entry_size.delete(0, END)
        self.entry3.delete(0, END)
        self.entry22.delete(0, END)
        self.entry_density.delete(0, END)
        self.entry_countplate.delete(0, END)
        self.entry_sizeplate.delete(0, END)
        self.count_color_entry.delete(0, END)
        self.description_text.delete(0, END)
        self.entry_countprint.delete(0, END)
        self.entry_countstock.delete(0, END)
        self.entry_countprintend.delete(0, END)
        self.entry_countprintsetup.delete(0, END)
        self.entry17.delete(0, END)
        self.entry18.delete(0, END)
        self.entry7.delete(0, END)
        self.entry8_1.delete(0, END)
        self.entry8.delete(0, END)
        self.entry9_1.delete(0, END)
        self.entry9.delete(0, END)
        self.entry10_1.delete(0, END)
        self.entry10.delete(0, END)
        self.entry11_1.delete(0, END)
        self.entry11.delete(0, END)
        self.entry12_1.delete(0, END)
        self.entry12.delete(0, END)
        self.entry13_1.delete(0, END)
        self.entry13.delete(0, END)
        self.entry14.delete(0, END)
        self.entry15.delete(0, END)
        self.entry16.delete(0, END)
        self.entry19.delete(0, END)
        self.entry20.delete(0, END)
        self.entry24.delete(0, END)
        self.entry23.delete(0, END)
        self.entry5.delete(0, END)
        self.entry4.delete(0, END)

    def insert_data(self):
        # Сбор данных из полей формы
        name = self.entry1_var.get()
        date = self.entry_date_var.get()
        number = self.entry2_var.get()
        machine = self.entry6_var.get()
        material = self.entry_name_var.get()
        paper_format = self.entry_size_var.get()
        count_sheets = self.entry3_var.get()
        paper_thickness = self.entry22_var.get()
        paper_density = self.entry_density_var.get()
        count_plates = self.entry_countplate_var.get()
        plates_format = self.entry_sizeplate_var.get()
        count_colors_names = self.count_color_var.get()
        description = self.entry_desc_var.get()
        count_material = self.entry_countprint_var.get()
        count_stock_material = self.entry_countstock_var.get()
        remainder_material = self.entry_countprintend_var.get()
        setup_material = self.entry_countprintsetup_var.get()
        inks_print_name = self.entry17_var.get()
        inks_print_job = self.entry18_var.get()
        inks_print_name_factory = self.entry7_var.get()
        inks_print_job_name1 = self.entry8_1_var.get()
        inks_print_job_count1 = self.entry8_var.get()
        inks_print_job_name2 = self.entry9_1_var.get()
        inks_print_job_count2 = self.entry9_var.get()
        inks_print_job_name3 = self.entry10_1_var.get()
        inks_print_job_count3 = self.entry10_var.get()
        inks_print_job_name4 = self.entry11_1_var.get()
        inks_print_job_count4 = self.entry11_var.get()
        inks_print_job_name5 = self.entry12_1_var.get()
        inks_print_job_count5 = self.entry12_var.get()
        inks_print_job_name_lack = self.entry13_1_var.get()
        inks_print_job_count_lack = self.entry13_var.get()
        alco_print_count = self.entry14_var.get()
        pH_print_name = self.entry15_var.get()
        pH_print_count = self.entry16_var.get()
        other_materials_name = self.entry19_var.get()
        other_materials_count = self.entry20_var.get()
        pdf_content = self.entry24_var.get()
        col_file = self.entry23_var.get()
        count_label = self.entry5_var.get()
        size_label = self.entry4_var.get()
    
        # Данные для вставки в таблицу printer
        data = (name, date, number, machine, material, paper_format, count_sheets, paper_thickness, paper_density,
                count_plates, plates_format, count_colors_names, description, count_material, count_stock_material,
                remainder_material, setup_material, inks_print_name, inks_print_job, inks_print_name_factory, inks_print_job_name1, inks_print_job_count1,
                inks_print_job_name2, inks_print_job_count2, inks_print_job_name3, inks_print_job_count3,
                inks_print_job_name4, inks_print_job_count4, inks_print_job_name5, inks_print_job_count5,
                inks_print_job_name_lack, inks_print_job_count_lack, alco_print_count, pH_print_name, pH_print_count,
                other_materials_name, other_materials_count, pdf_content, col_file, count_label, size_label)
    
        # Вставка данных в базу данных
        self.db_handler.insert_printer_data(data)
        messagebox.showinfo("Успех", "Данные успешно добавлены в базу данных.")

    
    def fill_fields_with_order_details(self, id):
        self.current_order_id = id  # Устанавливаем текущий id заказа
        order_details = self.db_handler.fetch_order_details(id)
        
        if order_details:
            self.entry1_var.set(order_details['name'])
            self.entry_date_var.set(order_details['date'])
            self.entry2_var.set(order_details['number'])
            self.entry6_var.set(order_details['machine'])
            self.entry_name_var.set(order_details['material'])
            self.entry_size_var.set(order_details['paper_format'])
            self.entry3_var.set(order_details['count_sheets'])
            self.entry22_var.set(order_details['paper_thickness'])
            self.entry_density_var.set(order_details['paper_density'])
            self.entry_countplate_var.set(order_details['count_plates'])
            self.entry_sizeplate_var.set(order_details['plates_format'])
            self.count_color_var.set(order_details['count_colors_names'])
            self.entry_desc_var.set(order_details['description'])
            self.entry_countprint_var.set(order_details['count_material'])
            self.entry_countstock_var.set(order_details['count_stock_material'])
            self.entry_countprintend_var.set(order_details['remainder_material'])
            self.entry_countprintsetup_var.set(order_details['setup_material'])
            self.entry17_var.set(order_details['inks_print_name'])
            self.entry18_var.set(order_details['inks_print_job'])
            self.entry7_var.set(order_details['inks_print_name_factory'])
            self.entry8_1_var.set(order_details['inks_print_job_name1'])
            self.entry8_var.set(order_details['inks_print_job_count1'])
            self.entry9_1_var.set(order_details['inks_print_job_name2'])
            self.entry9_var.set(order_details['inks_print_job_count2'])
            self.entry10_1_var.set(order_details['inks_print_job_name3'])
            self.entry10_var.set(order_details['inks_print_job_count3'])
            self.entry11_1_var.set(order_details['inks_print_job_name4'])
            self.entry11_var.set(order_details['inks_print_job_count4'])
            self.entry12_1_var.set(order_details['inks_print_job_name5'])
            self.entry12_var.set(order_details['inks_print_job_count5'])
            self.entry13_1_var.set(order_details['inks_print_job_name_lack'])
            self.entry13_var.set(order_details['inks_print_job_count_lack'])
            self.entry14_var.set(order_details['alco_print_count'])
            self.entry15_var.set(order_details['pH_print_name'])
            self.entry16_var.set(order_details['pH_print_count'])
            self.entry19_var.set(order_details['other_materials_name'])
            self.entry20_var.set(order_details['other_materials_count'])
            self.entry24_var.set(order_details['pdf_content'])
            self.entry23_var.set(order_details['col_file'])
            self.entry5_var.set(order_details['count_label'])
            self.entry4_var.set(order_details['size_label'])
            # Разделяем строку с цветами на подстроки и присваиваем StringVar
            if order_details['count_colors_names']:
                colors_list = order_details['count_colors_names'].split(', ')
                self.count_color_var.set(", ".join(colors_list))
            else:
                self.count_color_var.set("")
                # Добавьте аналогичные строки для заполнения остальных полей
        else:
            # Если заказ не найден, выводим сообщение об ошибке
            messagebox.showerror("Ошибка", "Заказ с указанным идентификатором не найден.")

   
    

    def update_data(self):
        if hasattr(self, 'current_order_id'):
            id = self.current_order_id
            # Здесь выполняется обновление данных с использованием полученного id
            order_details = self.db_handler.fetch_order_details(id)
            if order_details:
                name = self.entry1_var.get()
                date = self.entry_date_var.get()
                number = self.entry2_var.get()
                machine = self.entry6_var.get()
                material = self.entry_name_var.get()
                paper_format = self.entry_size_var.get()
                count_sheets = self.entry3_var.get()
                paper_thickness = self.entry22_var.get()
                paper_density = self.entry_density_var.get()
                count_plates = self.entry_countplate_var.get()
                plates_format = self.entry_sizeplate_var.get()
                count_colors_names = self.count_color_var.get()
                description = self.entry_desc_var.get()
                count_material = self.entry_countprint_var.get()
                count_stock_material = self.entry_countstock_var.get()
                remainder_material = self.entry_countprintend_var.get()
                setup_material = self.entry_countprintsetup_var.get()
                inks_print_name = self.entry17_var.get()
                inks_print_job = self.entry18_var.get()
                inks_print_name_factory = self.entry7_var.get()
                inks_print_job_name1 = self.entry8_1_var.get()
                inks_print_job_count1 = self.entry8_var.get()
                inks_print_job_name2 = self.entry9_1_var.get()
                inks_print_job_count2 = self.entry9_var.get()
                inks_print_job_name3 = self.entry10_1_var.get()
                inks_print_job_count3 = self.entry10_var.get()
                inks_print_job_name4 = self.entry11_1_var.get()
                inks_print_job_count4 = self.entry11_var.get()
                inks_print_job_name5 = self.entry12_1_var.get()
                inks_print_job_count5 = self.entry12_var.get()
                inks_print_job_name_lack = self.entry13_1_var.get()
                inks_print_job_count_lack = self.entry13_var.get()
                alco_print_count = self.entry14_var.get()
                pH_print_name = self.entry15_var.get()
                pH_print_count = self.entry16_var.get()
                other_materials_name = self.entry19_var.get()
                other_materials_count = self.entry20_var.get()
                pdf_content = self.entry24_var.get()
                col_file = self.entry23_var.get()
                count_label = self.entry5_var.get()
                size_label = self.entry4_var.get()

                data = (id, name, date, number, machine, material, paper_format, count_sheets, paper_thickness, paper_density,
                        count_plates, plates_format, count_colors_names, description, count_material, count_stock_material,
                        remainder_material, setup_material, inks_print_name, inks_print_job, inks_print_name_factory,
                        inks_print_job_name1, inks_print_job_count1, inks_print_job_name2, inks_print_job_count2,
                        inks_print_job_name3, inks_print_job_count3, inks_print_job_name4, inks_print_job_count4,
                        inks_print_job_name5, inks_print_job_count5, inks_print_job_name_lack, inks_print_job_count_lack,
                        alco_print_count, pH_print_name, pH_print_count, other_materials_name, other_materials_count,
                        pdf_content, col_file, count_label, size_label, id)
        
                self.db_handler.update_printer_data(data)
                messagebox.showinfo("Успех", "Заказ успешно обновлен в базе данных.")
            else:
                messagebox.showerror("Ошибка", "Невозможно обновить данные: заказ не выбран.")


    def save_to_excel(self):

        # загрузка книги Excel
        workbook = openpyxl.load_workbook('./Excel_files/шаблон отчета.xlsm')
    
         # получение листа по имени
        worksheet = workbook['Лист1']
    
        # Получаем название листа
        sheet_name = self.entry1_var.get() 
       
        # Проверяем, если sheet_name пусто, присваиваем значение по умолчанию
        if not sheet_name:
            sheet_name = "default_name"
        # Создаем новый лист в книге Excel с названием, введенным пользователем
        worksheet = workbook.active
        worksheet.title = sheet_name    
    
        # Создаем объект выравнивания
        align = Alignment(horizontal='center', vertical='center')
    
            
        ## определение свойств для контура ячейки
        border_style = Side(style='medium', color='000000')
        border = Border(left=border_style, right=border_style, top=border_style, bottom=border_style)
        ## настройка контура для ячеек ## Устанавливаем выравнивание для ячеек
        for row in worksheet.iter_rows(min_row=1, max_row=20, min_col=1, max_col=10):
            for cell in row:
                cell.alignment = align
                cell.border = border
          
    
        # название заказа
        worksheet['D1'] = self.entry1_var.get()
    
        # номер заказа
        worksheet['J1'] = self.entry2_var.get()
    
        # тираж
        try:
            worksheet['B2'] = int(self.entry3_var.get())
        except ValueError:
            worksheet['B2'] = self.entry3_var.get()
    
        # размер готового изделия
        worksheet['E2'] = self.entry4_var.get()
    
        # количество на листе
        try:
            worksheet['H2'] = int(self.entry5_var.get())
        except ValueError:
            worksheet['H2'] = self.entry5_var.get()
    
        # машина на которой печатали
        worksheet['J2'] = self.entry6_var.get()
    
        # производитель краски\лака
        worksheet['C4'] = self.entry7_var.get()
    
        # название краски на 1секции
        worksheet['C6'] = self.entry8_1_var.get()
    
        # расход краски на 1секции
        try:
            worksheet['C7'] = int(self.entry8_var.get())
        except ValueError:
            worksheet['C7'] = self.entry8_var.get()

        
            
        # название краски на 2секции
        worksheet['D6'] = self.entry9_1_var.get()

        # расход краски на 2секции
        try:
            worksheet['D7'] = int(self.entry9_var.get())
        except ValueError:
            worksheet['D7'] = self.entry9_var.get()
        
    
        # название краски на 3секции
        worksheet['E6'] = self.entry10_1_var.get()
    
        # расход краски на 3секции
        try:
            worksheet['E7'] = int(self.entry10_var.get())
        except ValueError:
            worksheet['E7'] = self.entry10_var.get()
    
        # название краски на 4секции
        worksheet['F6'] = self.entry11_1_var.get()
    
        # расход краски на 4секции
        try:
            worksheet['F7'] = int(self.entry11_var.get())
        except ValueError:
            worksheet['F7'] = self.entry11_var.get()
            
    
        # название краски на 5секции
        worksheet['G6'] = self.entry12_1_var.get()
    
        # расход краски на 5секции
        try:
            worksheet['G7'] = int(self.entry12_var.get())
        except ValueError:
            worksheet['G7'] = self.entry12_var.get()    
    
        # лак название
        worksheet['H6'] = self.entry13_1_var.get()
    
        # лак расход
        worksheet['H7'] = self.entry13_var.get()
    
        # спирт расход
        worksheet['C17'] = self.entry14_var.get()
    
        # PH название
        worksheet['B16'] = self.entry15_var.get()
    
        # PH количество 
        worksheet['B17'] = self.entry16_var.get()
    
        #Очиститель название:
        worksheet['D16'] = self.entry17_var.get()
    
        #Очиститель количество
        worksheet['D17'] = self.entry18_var.get()
    
        #Прочее название
        worksheet['E16'] = self.entry19_var.get()
    
        #Прочее количество
        worksheet['E17'] = self.entry20_var.get()
            
        #Материал название
        worksheet['A20'] = self.entry_name_var.get()
            
        #Формат бумаги
        worksheet['D20'] = self.entry_size_var.get()
            
        #Плотность 
        worksheet['E20'] = self.entry_density_var.get()
            
        #Получено со склада материала
        try:
            worksheet['F20'] = int(self.entry_countstock_var.get())
        except ValueError:
            worksheet['F20'] = self.entry_countstock_var.get()
    
        #Отпечатано
        try:
            worksheet['G20'] = int(self.entry_countprint_var.get())
        except ValueError:
            worksheet['G20'] = self.entry_countprint_var.get()
    
        #Остаток
        try:
            worksheet['H20'] = int(self.entry_countprintend_var.get())
        except ValueError:
            worksheet['H20'] = self.entry_countprintend_var.get()
            
        #Приладка/запуск
        try:
            worksheet['I20'] = int(self.entry_countprintsetup_var.get())
        except ValueError:
            worksheet['I20'] = self.entry_countprintsetup_var.get()
    
        #Размер печатных форм
        worksheet['G15'] = self.entry_sizeplate_var.get()
    
        #Количество печатных форм
        try:
            worksheet['H14'] = int(self.entry_countplate_var.get())
        except ValueError:
            worksheet['H14'] = self.entry_countplate_var.get()
    
        #Размер печатных форм
        worksheet['J14'] = self.entry_rabberofset_var.get()
    
            
    
        # добавление текущей даты в ячейку B1
        worksheet['B1'] = self.entry_date_var.get()
    
        # сохранение книги Excel
        workbook.save(f'./Excel_Reports/{sheet_name}.xlsx')
        messagebox.showinfo("Успех", "Отчет,успешно сохранён")   

    def save_to_pdf(self):
        data = {
            "Sheet Name": self.entry1_var.get(),
            "Order Number": self.entry2_var.get(),
            "Print Run": self.entry3_var.get(),
            "Finished Product Size": self.entry4_var.get(),
            "Quantity per Sheet": self.entry5_var.get(),
            "Printing Machine": self.entry6_var.get(),
            "Ink Manufacturer": self.entry7_var.get(),
            "Ink Section 1": [self.entry8_1_var.get(), self.entry8_var.get()],
            "Ink Section 2": [self.entry9_1_var.get(), self.entry9_var.get()],
            "Ink Section 3": [self.entry10_1_var.get(), self.entry10_var.get()],
            "Ink Section 4": [self.entry11_1_var.get(), self.entry11_var.get()],
            "Ink Section 5": [self.entry12_1_var.get(), self.entry12_var.get()],
            "Varnish": [self.entry13_1_var.get(), self.entry13_var.get()],
            "Alcohol": self.entry14_var.get(),
            "PH": [self.entry15_var.get(), self.entry16_var.get()],
            "Cleaner": [self.entry17_var.get(), self.entry18_var.get()],
            "Other": [self.entry19_var.get(), self.entry20_var.get()],
            "Material": self.entry_name_var.get(),
            "Paper Size": self.entry_size_var.get(),
            "Density": self.entry_density_var.get(),
            "Stock Received": self.entry_countstock_var.get(),
            "Printed": self.entry_countprint_var.get(),
            "Remaining": self.entry_countprintend_var.get(),
            "Setup Waste": self.entry_countprintsetup_var.get(),
            "Plate Size": self.entry_sizeplate_var.get(),
            "Plate Count": self.entry_countplate_var.get(),
            "Offset Blanket": self.entry_rabberofset_var.get(),
            "Date": self.entry_date_var.get()
        }
         # Указываем конкретную папку для сохранения PDF-файлов
        save_directory = './PDF_Reports'
        save_directory_a5 = './pdf_A5'
         # Определяем имена файлов с суффиксами для разных форматов
        pdf_filename_a4 = os.path.join(save_directory, f"{data['Sheet Name']}.pdf")
        pdf_filename_a5 = os.path.join(save_directory_a5, f"{data['Sheet Name']}_A5.pdf")
         # Создаём PDF в формате A4 (альбомная ориентация)
        self.create_pdf(pdf_filename_a4, data, landscape(A4))

        # Создаём PDF в формате A5 (портретная ориентация)
        self.create_pdf(pdf_filename_a5, data, A5)

        messagebox.showinfo("Успех", f"Отчёты успешно сохранены:\n{pdf_filename_a4}\n{pdf_filename_a5}")

    def create_pdf(self, filename, data, page_size):
        # Настройка полей в зависимости от размера страницы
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

        # Регистрируем шрифты (убедитесь, что файлы шрифтов доступны)
        pdfmetrics.registerFont(TTFont('DejaVuSans', 'DejaVuSans.ttf'))
        pdfmetrics.registerFont(TTFont('DejaVuSans-Bold', 'DejaVuSans-Bold.ttf'))

        # Получаем стили
        styles = getSampleStyleSheet()
        normal_style = styles['Normal']
        normal_style.fontName = 'DejaVuSans'

        # Добавляем заголовок
        title_style = styles['Title']
        title_style.fontName = 'DejaVuSans-Bold'
        title = Paragraph(f"Отчёт: {data['Sheet Name']}", title_style)
        elements.append(title)

        # Добавляем дату
        date_paragraph = Paragraph(f"Дата: {data['Date']}" + "<br/><br/>", normal_style)  # Увеличиваем межстрочный интервал
        elements.append(date_paragraph)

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
            ('FONTSIZE', (0, 0), (-1, -1), font_size),  # Устанавливаем размер шрифта
            # Объединение ячеек для более крупных колонок
            ('SPAN', (1, 0), (3, 0)),  # Span first two columns in the first row
            ('SPAN', (2, 0), (3, 0)),  # Span last two columns in the first row
            ('SPAN', (1, 1), (3, 1)),  # Span first two columns in the second row
            ('SPAN', (2, 1), (3, 1)),  # Span last two columns in the second row
            
            # Добавьте дополнительные настройки, если необходимо
        ]))

        elements.append(table)

        # Сборка документа
        doc.build(elements)   

   
    def on_close(self):
        self.f_ofset_job.destroy()
        # Разблокировать кнопку в ArcoladApp
        self.arcolad_app.offset_button.config(state=tk.NORMAL)
        self.arcolad_app.menu_archive_button.config(state=tk.NORMAL)
        self.arcolad_app.add_job_button.config(state=tk.NORMAL)
        # Сбросить флаг в False
        self.arcolad_app.offset_process_created = False  