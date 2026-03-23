import tkinter as tk
import datetime
import openpyxl
from openpyxl.styles import Border, Side
from openpyxl.styles import Alignment
from tkinter import PhotoImage

#def resize_image(image, width, height):
    #return image.subsample(image.width() // width, image.height() // height)

class Reports(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack(expand=True, fill='both')  # Use pack to fill the available space
        self.create_widgets()



    def create_widgets(self):

        #bg_image = PhotoImage(file="sah_image.png")

        ## Create a Label widget to display the image
        #bg_label = tk.Label(self, image=bg_image)
        #bg_label.image = bg_image  # Keep a reference to the image to prevent garbage collection

        ## grid the label widget inside the frame
        #bg_label.grid(relwidth=1, relheight=1)
        # создание поля ввода с Label
        self.entry1_var = tk.StringVar()
        self.entry1_label = tk.Label(self, text='Название заказа: ')
        self.entry1 = tk.Entry(self, textvariable=self.entry1_var, width=40)
        self.entry1_label.grid(row=0, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry1.grid(row=0, column=1, padx=3, pady=3)
        self.entry1['validate'] = 'key'
        self.entry1['validatecommand'] = (self.entry1.register(self.limit_entry1), '%P')
        
        # создание поля ввода с Label
        self.entry2_var = tk.StringVar()
        self.entry2_label = tk.Label(self, text='Номер заказа №')
        self.entry2 = tk.Entry(self, textvariable=self.entry2_var, width=12)
        self.entry2_label.grid(row=0, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry2.grid(row=0, column=3, padx=3, pady=3, sticky=tk.W)
        
        
         # создание поля ввода с Label
        self.entry4_var = tk.StringVar()
        self.entry4_label = tk.Label(self, text='Размер готового изделия (мм): ')
        self.entry4 = tk.Entry(self, textvariable=self.entry4_var, width=12)
        self.entry4_label.grid(row=1, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry4.grid(row=1, column=1, padx=3, pady=3, sticky=tk.W)


         # создание поля ввода с Label
        self.entry6_var = tk.StringVar()
        self.entry6_label = tk.Label(self, text='Машина: ')
        self.entry6 = tk.Entry(self, textvariable=self.entry6_var, width=12)
        self.entry6_label.grid(row=1, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry6.grid(row=1, column=3, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry5_var = tk.StringVar()
        self.entry5_label = tk.Label(self, text='Штук на листе: ')
        self.entry5 = tk.Entry(self, textvariable=self.entry5_var, width=5)
        self.entry5_label.grid(row=2,  column=0, padx=3, pady=3, sticky=tk.E)
        self.entry5.grid(row=2, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry3_var = tk.StringVar()
        self.entry3_label = tk.Label(self, text='Тираж: ')
        self.entry3 = tk.Entry(self, textvariable=self.entry3_var, width=12)
        self.entry3_label.grid(row=2, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry3.grid(row=2, column=3, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry_name_var = tk.StringVar()
        self.entry_name_label = tk.Label(self, text='Материал (название):')
        self.entry_name = tk.Entry(self, textvariable=self.entry_name_var)
        self.entry_name_label.grid(row=3, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_name.grid(row=3, column=3, padx=3, pady=3, sticky=tk.W)
        

        # создание поля ввода с Label
        self.entry_size_var = tk.StringVar()
        self.entry_size_label = tk.Label(self, text='Формат(мм):')
        self.entry_size = tk.Entry(self, textvariable=self.entry_size_var, width=12)
        self.entry_size_label.grid(row=4, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_size.grid(row=4, column=3, padx=3, pady=3, sticky=tk.W)
        

        # создание поля ввода с Label
        self.entry_density_var = tk.StringVar()
        self.entry_density_label = tk.Label(self, text='Плотность(г/м²):')
        self.entry_density = tk.Entry(self, textvariable=self.entry_density_var, width=12)
        self.entry_density_label.grid(row=5, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_density.grid(row=5, column=3, padx=3, pady=3, sticky=tk.W)
        

        # создание поля ввода с Label
        self.entry_countstock_var = tk.StringVar()
        self.entry_countstock_label = tk.Label(self, text='Получено со склада:')
        self.entry_countstock = tk.Entry(self, textvariable=self.entry_countstock_var, width=12)
        self.entry_countstock_label.grid(row=6, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countstock.grid(row=6, column=3, padx=3, pady=3, sticky=tk.W)


        # создание поля ввода с Label
        self.entry_countprint_var = tk.StringVar()
        self.entry_countprint_label = tk.Label(self, text='Отпечатано:')
        self.entry_countprint = tk.Entry(self, textvariable=self.entry_countprint_var, width=12)
        self.entry_countprint_label.grid(row=7, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countprint.grid(row=7, column=3, padx=3, pady=3, sticky=tk.W)
        

        # создание поля ввода с Label
        self.entry_countprintend_var = tk.StringVar()
        self.entry_countprintend_label = tk.Label(self, text='Остаток:')
        self.entry_countprintend = tk.Entry(self, textvariable=self.entry_countprintend_var, width=12)
        self.entry_countprintend_label.grid(row=8, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countprintend.grid(row=8, column=3, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry_countprintsetup_var = tk.StringVar()
        self.entry_countprintsetup_label = tk.Label(self, text='Приладка/запуск:')
        self.entry_countprintsetup = tk.Entry(self, textvariable=self.entry_countprintsetup_var, width=12)
        self.entry_countprintsetup_label.grid(row=9, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countprintsetup.grid(row=9, column=3, padx=3, pady=3, sticky=tk.W)


         # создание поля ввода с Label
        self.entry_sizeplate_var = tk.StringVar()
        self.entry_sizeplate_label = tk.Label(self, text='Размер печатных форм(мм):')
        self.entry_sizeplate = tk.Entry(self, textvariable=self.entry_sizeplate_var, width=12)
        self.entry_sizeplate_label.grid(row=10, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_sizeplate.grid(row=10, column=3, padx=3, pady=3, sticky=tk.W)

          # создание поля ввода с Label
        self.entry_countplate_var = tk.StringVar()
        self.entry_countplate_label = tk.Label(self, text='Количество печатных форм:')
        self.entry_countplate = tk.Entry(self, textvariable=self.entry_countplate_var, width=5)
        self.entry_countplate_label.grid(row=11, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_countplate.grid(row=11, column=3, padx=3, pady=3, sticky=tk.W)

        
          # создание поля ввода с Label
        self.entry_rabberofset_var = tk.StringVar()
        self.entry_rabberofset_label = tk.Label(self, text='Офсетная резина(шт):')
        self.entry_rabberofset = tk.Entry(self, textvariable=self.entry_rabberofset_var, width=5)
        self.entry_rabberofset_label.grid(row=12, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry_rabberofset.grid(row=12, column=3, padx=3, pady=3, sticky=tk.W)
        
        # создание поля ввода с Label
        self.entry14_var = tk.StringVar()
        self.entry14_label = tk.Label(self, text='Расход спирта: ')
        self.entry14 = tk.Entry(self, textvariable=self.entry14_var, width=5)
        self.entry14_label.grid(row=13, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry14.grid(row=13, column=3, padx=3, pady=3, sticky=tk.W)


         # создание поля ввода с Label
        self.entry15_var = tk.StringVar()
        self.entry15_label = tk.Label(self, text='PH название:')
        self.entry15 = tk.Entry(self, textvariable=self.entry15_var, width=12)
        self.entry15_label.grid(row=14, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry15.grid(row=14, column=3, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry16_var = tk.StringVar()
        self.entry16_label = tk.Label(self, text='PH количество:')
        self.entry16 = tk.Entry(self, textvariable=self.entry16_var, width=5)
        self.entry16_label.grid(row=15, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry16.grid(row=15, column=3, padx=3, pady=3, sticky=tk.W)
        #self.f_label_ink = tk.LabelFrame(self, text='Расход краски/лака', bd=2, relief=tk.FLAT, labelanchor='nw')
        #self.f_label_ink.grid(row=3, column=0)
         # создание поля ввода с Label
        self.entry7_var = tk.StringVar()
        self.entry7_label = tk.Label(self, text='Производитель краски/лака: ')
        self.entry7 = tk.Entry(self, textvariable=self.entry7_var)
        self.entry7_label.grid(row=3, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry7.grid(row=3, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry8_1_var = tk.StringVar()
        self.entry8_1_label = tk.Label(self, text='Название краски/лака 1секция: ')
        self.entry8_1 = tk.Entry(self, textvariable=self.entry8_1_var, width=12)
        self.entry8_1_label.grid(row=4, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry8_1.grid(row=4, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry8_var = tk.StringVar()
        self.entry8_label = tk.Label(self, text='Расход краски/лака 1секция: ')
        self.entry8 = tk.Entry(self, textvariable=self.entry8_var, width=5)
        self.entry8_label.grid(row=5, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry8.grid(row=5, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry9_1_var = tk.StringVar()
        self.entry9_1_label = tk.Label(self, text='Название краски/лака 2секция: ')
        self.entry9_1 = tk.Entry(self, textvariable=self.entry9_1_var, width=12)
        self.entry9_1_label.grid(row=6, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry9_1.grid(row=6, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry9_var = tk.StringVar()
        self.entry9_label = tk.Label(self, text='Расход краски/лака 2секция: ')
        self.entry9 = tk.Entry(self, textvariable=self.entry9_var, width=5)
        self.entry9_label.grid(row=7, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry9.grid(row=7, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry10_1_var = tk.StringVar()
        self.entry10_1_label = tk.Label(self, text='Название краски/лака 3секция: ')
        self.entry10_1 = tk.Entry(self, textvariable=self.entry10_1_var, width=12)
        self.entry10_1_label.grid(row=8, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry10_1.grid(row=8, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry10_var = tk.StringVar()
        self.entry10_label = tk.Label(self, text='Расход краски/лака 3секция: ')
        self.entry10 = tk.Entry(self, textvariable=self.entry10_var, width=5)
        self.entry10_label.grid(row=9, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry10.grid(row=9, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry11_1_var = tk.StringVar()
        self.entry11_1_label = tk.Label(self, text='Название краски/лака 4секция: ')
        self.entry11_1 = tk.Entry(self, textvariable=self.entry11_1_var, width=12)
        self.entry11_1_label.grid(row=10, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry11_1.grid(row=10, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry11_var = tk.StringVar()
        self.entry11_label = tk.Label(self, text='Расход краски/лака 4секция: ')
        self.entry11 = tk.Entry(self, textvariable=self.entry11_var, width=5)
        self.entry11_label.grid(row=11, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry11.grid(row=11, column=1, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry12_1_var = tk.StringVar()
        self.entry12_1_label = tk.Label(self, text='Название краски/лака 5секция: ')
        self.entry12_1 = tk.Entry(self, textvariable=self.entry12_1_var, width=12)
        self.entry12_1_label.grid(row=12, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry12_1.grid(row=12, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry12_var = tk.StringVar()
        self.entry12_label = tk.Label(self, text='Расход краски/лака 5секция: ')
        self.entry12 = tk.Entry(self, textvariable=self.entry12_var, width=5)
        self.entry12_label.grid(row=13, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry12.grid(row=13, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry13_1_var = tk.StringVar()
        self.entry13_1_label = tk.Label(self, text='Лак название: ')
        self.entry13_1 = tk.Entry(self, textvariable=self.entry13_1_var, width=12)
        self.entry13_1_label.grid(row=14, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry13_1.grid(row=14, column=1, padx=3, pady=3, sticky=tk.W)
        
        # создание поля ввода с Label
        self.entry13_var = tk.StringVar()
        self.entry13_label = tk.Label(self, text='Лак расход: ')
        self.entry13 = tk.Entry(self, textvariable=self.entry13_var, width=5)
        self.entry13_label.grid(row=15, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry13.grid(row=15, column=1, padx=3, pady=3, sticky=tk.W)


        # создание поля ввода с Label
        self.entry17_var = tk.StringVar()
        self.entry17_label = tk.Label(self, text='Очиститель название:')
        self.entry17 = tk.Entry(self, textvariable=self.entry17_var, width=12)
        self.entry17_label.grid(row=16, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry17.grid(row=16, column=1, padx=3, pady=3, sticky=tk.W)

        # создание поля ввода с Label
        self.entry18_var = tk.StringVar()
        self.entry18_label = tk.Label(self, text='Очиститель количество:')
        self.entry18 = tk.Entry(self, textvariable=self.entry18_var, width=5)
        self.entry18_label.grid(row=17, column=0, padx=3, pady=3, sticky=tk.E)
        self.entry18.grid(row=17, column=1, padx=3, pady=3, sticky=tk.W)


        # создание поля ввода с Label
        self.entry19_var = tk.StringVar()
        self.entry19_label = tk.Label(self, text='Прочее название:')
        self.entry19 = tk.Entry(self, textvariable=self.entry19_var, width=12)
        self.entry19_label.grid(row=16, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry19.grid(row=16, column=3, padx=3, pady=3, sticky=tk.W)

         # создание поля ввода с Label
        self.entry20_var = tk.StringVar()
        self.entry20_label = tk.Label(self, text='Прочее количество:')
        self.entry20 = tk.Entry(self, textvariable=self.entry20_var, width=5)
        self.entry20_label.grid(row=17, column=2, padx=3, pady=3, sticky=tk.E)
        self.entry20.grid(row=17, column=3, padx=3, pady=3, sticky=tk.W)

        # создание кнопки сохранения
        self.button = tk.Button(self, text="Сохранить", command=self.save_to_excel)
        self.button.grid(row=26, column=0, padx=3, pady=3)

        #создание кнопки очистки всех полей

        self.button = tk.Button(self, text="Очистить", command= self.clean_to_exel)
        self.button.grid(row=26, column=1, padx=3, pady=3)

    def limit_entry1(self, text):
        if len(text) > 31:
            self.bell()
            return False
        else:
            return True

    def clean_to_exel(self):
    	 # очистка всех полей
        #self.entry1_var.set('')
        self.entry2_var.set('')
        self.entry3_var.set('')
        self.entry4_var.set('')
        self.entry5_var.set('')
        self.entry6_var.set('')
        self.entry7_var.set('')
        self.entry8_var.set('')
        self.entry9_var.set('')
        self.entry10_var.set('')
        self.entry11_var.set('')
        self.entry12_var.set('')
        self.entry13_var.set('')
        self.entry13_1_var.set('')
        self.entry14_var.set('')
        self.entry15_var.set('')
        self.entry16_var.set('')
        self.entry17_var.set('')
        self.entry18_var.set('')
        self.entry19_var.set('')
        self.entry20_var.set('')
        self.entry8_1_var.set('')
        self.entry9_1_var.set('')
        self.entry10_1_var.set('')
        self.entry11_1_var.set('')
        self.entry12_1_var.set('')
        self.entry_name_var.set('')
        self.entry_size_var.set('')
        self.entry_density_var.set('')
        self.entry_countstock_var.set('')
        self.entry_countprint_var.set('')
        self.entry_countprintend_var.set('')
        self.entry_countprintsetup_var.set('')
        self.entry_sizeplate_var.set('')
        self.entry_countplate_var.set('')
        self.entry_rabberofset_var.set('')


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
#
#        
       
#
#        ## определение свойств для контура ячейки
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
        worksheet['B2'] = self.entry3_var.get()

        # размер готового изделия
        worksheet['E2'] = self.entry4_var.get()

        # количество на листе
        worksheet['H2'] = self.entry5_var.get()

        # машина на которой печатали
        worksheet['J2'] = self.entry6_var.get()

        # производитель краски\лака
        worksheet['C4'] = self.entry7_var.get()

        # название краски на 1секции
        worksheet['C6'] = self.entry8_1_var.get()

        # расход краски на 1секции
        worksheet['C7'] = self.entry8_var.get()
        
        # название краски на 2секции
        worksheet['D6'] = self.entry9_1_var.get()

        # расход краски на 2секции
        worksheet['D7'] = self.entry9_var.get()

        # название краски на 3секции
        worksheet['E6'] = self.entry10_1_var.get()

        # расход краски на 3секции
        worksheet['E7'] = self.entry10_var.get()

        # название краски на 4секции
        worksheet['F6'] = self.entry11_1_var.get()

        # расход краски на 4секции
        worksheet['F7'] = self.entry11_var.get()

        # название краски на 5секции
        worksheet['G6'] = self.entry12_1_var.get()

        # расход краски на 5секции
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
        worksheet['F20'] = self.entry_countstock_var.get()

        #Отпечатано
        worksheet['G20'] = self.entry_countprint_var.get()

        #Остаток
        worksheet['H20'] = self.entry_countprintend_var.get()

        #Приладка/запуск
        worksheet['I20'] = self.entry_countprintsetup_var.get()

        #Размер печатных форм
        worksheet['G15'] = self.entry_sizeplate_var.get()

        #Количество печатных форм
        worksheet['H14'] = self.entry_countplate_var.get()

        #Размер печатных форм
        worksheet['J14'] = self.entry_rabberofset_var.get()

        

        # добавление текущей даты в ячейку B1
        worksheet['B1'] = datetime.date.today()

        # сохранение книги Excel
        workbook.save(f'./report_Excel/{sheet_name}.xlsx')

root = tk.Tk()
# Make the frame fill the entire screen
width = root.winfo_screenwidth()
height = root.winfo_screenheight()
root.geometry(f"{width}x{height}")




app = Reports(master=root)
app.mainloop()

