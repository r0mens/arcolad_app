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
from tooltip import Tooltip
import os
from tkinter import messagebox

class PantoneCalculator:
    def __init__(self, master, kalc_button):
        self.conn = sqlite3.connect('arcolad_database.db')
        self.cursor = self.conn.cursor()
        self.rounding_precision = 1
        self.kalc_button = kalc_button
        self.win = tk.Toplevel(master)
        self.win.title("Pantone калькулятор")
        self.win.iconbitmap('./image/pantone.ico')
        #self.win.geometry("430x280+200+200")
        self.win.resizable(False, False)
        self.win.config(bg='#c8edd0')
        self.color_mapping = {
            'Yellow': '#FDE100',
            'Black': '#2F2C27',
            'Warm Red': '#DE5A4A',
            'Green': '#00A079',
            'Orange 021': '#E5801C',
            'Process Blue': '#008BCC',
            'Red 032': '#DD5354',
            'Reflex Blue': '#263F8C',
            'Rubine Red': '#D12368',
            'Rub. Red': '#D12368',
            'Bright Red': '#F93822',
            'Purple': '#A3428F',
            'Rhodamine Red': '#CB4891',
            'Violet': '#4A3687',
            'Blue 072': '#2F408E',
            'Pink': '#D74894',
            'Yellow 012': '#F7D917',
            'Trans.White': '#B3B3B0',
            'Pantone 877': '#B3B3B1'
        }
        self.listbox = None
        self.win.protocol("WM_DELETE_WINDOW", self.on_close)  # Привязываем функцию on_close к закрытию окна




        self.create_widgets()

        # Подписываемся на события изменения значений полей ввода
        self.mass1.bind('<Return>', self.update_entry_values)
        self.mass2.bind('<Return>', self.update_entry_values)
        self.mass3.bind('<Return>', self.update_entry_values)
        self.mass4.bind('<Return>', self.update_entry_values)
     # Зарегистрируем метод close_connection для вызова при завершении программы
        atexit.register(self.close_connection)
        self.win.mainloop()

    def create_widgets(self):    
        self.Entry1 = tk.Entry(self.win, width=5, relief=tk.GROOVE, justify='center', font=('Arial', 11, 'bold'))
        self.Entry1.grid(row=0, column=1, columnspan=2, stick='ns,ew')
        self.Entry2 = tk.Entry(self.win, width=12, relief=tk.GROOVE, justify='center', font=('Arial', 11, 'bold'))
        self.Entry2.grid(row=0, column=3, columnspan=2, stick='nse')

        self.var = IntVar()
        self.var.set(1)
        
        self.rb1 = tk.Radiobutton(self.win, text='0.1', bg='#c8edd0', variable=self.var, value=1, width=3)
        self.rb1.grid(row=8, column=2, stick='ns', padx=(2, 2), pady=(2, 2))
        tooltip = Tooltip(self.rb1, "Округление до десятых")
        self.rb2 = tk.Radiobutton(self.win, text='0.02', bg='#c8edd0', variable=self.var, value=2, width=3)
        self.rb2.grid(row=9, column=2, stick='ns', padx=(2, 2), pady=(2, 2))
        tooltip = Tooltip(self.rb2, "Округление до сотых")
        self.rb3 = tk.Radiobutton(self.win, text='0.003', bg='#c8edd0', variable=self.var, value=3, width=3)
        self.rb3.grid(row=10, column=2, stick='ns', padx=(2, 2), pady=(2, 2))
        tooltip = Tooltip(self.rb3, "Округление до тысячных")
        self.mass1 = tk.Entry(self.win, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center') 
        self.mass1.grid(row=2, column=3, columnspan=2, stick='ew')
        self.mass2 = tk.Entry(self.win, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center') 
        self.mass2.grid(row=3, column=3, columnspan=2, stick='ew')
        self.mass3 = tk.Entry(self.win,width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center')
        self.mass3.grid(row=4, column=3, columnspan=2, stick='ew')
        self.mass4 = tk.Entry(self.win,width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center')
        self.mass4.grid(row=5, column=3, columnspan=2, stick='ew')
        self.label_1 = tk.Label(self.win, text='Pantone:', font=('Arial', 10, 'bold'), padx=1, pady=5, bg='#B3B3B0', relief=tk.RAISED, bd=4)
        self.label_1.grid(row=0, column=0, stick='ew')
        tooltip = Tooltip(self.label_1, "Номер Pantone")
        self.label_2 = tk.Label(self.win, text='Масса краски(..)', font=('Arial', 10, 'bold'), padx=1, pady=5, bg='#B3B3B0', relief=tk.RAISED, bd=4)
        self.label_2.grid(row=0, column=3)
        tooltip = Tooltip(self.label_2, "Общая масса краски ")
        self.label_3 = tk.Label(self.win, text='Базовые цвета ', font=('Arial', 10, 'bold'), padx=5, pady=5, fg='blue', relief=tk.RAISED, bd=3)
        self.label_3.grid(row=1, column=0, columnspan=2, stick='ew')
        tooltip = Tooltip(self.label_3, "Базовые цвета Pantone")
        self.label_4 = tk.Label(self.win, text='%', font=('Arial', 10, 'bold'), padx=5, pady=5, fg='blue', relief=tk.RAISED, bd=3)
        self.label_4.grid(row=1, column=2, columnspan=1, stick='ew')
        tooltip = Tooltip(self.label_4, "Процент базового цвета")
        self.label_5 = tk.Label(self.win, text='Масса базовых цветов(..)', font=('Arial', 10, 'bold'), padx=5, pady=5, fg='blue', relief=tk.RAISED, bd=3)
        self.label_5.grid(row=1, column=3, columnspan=2, stick='ew')
        tooltip = Tooltip(self.label_5, "Масса базовых цветов Pantone")
        self.ink1 = tk.Entry(self.win, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center') 
        self.ink1.grid(row=2, column=0, columnspan=2, stick='ew')
        self.ink2 = tk.Entry(self.win, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center') 
        self.ink2.grid(row=3, column=0, columnspan=2, stick='ew')
        self.ink3 = tk.Entry(self.win, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center')
        self.ink3.grid(row=4, column=0, columnspan=2, stick='ew')
        self.ink4 = tk.Entry(self.win, width=18, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2, justify='center')
        self.ink4.grid(row=5,column=0, columnspan=2, stick='ew')
        self.percent1 = tk.Entry(self.win, width=4, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2) 
        self.percent1.grid(row=2, column=2, stick='ew')
        self.percent2 = tk.Entry(self.win, width=4, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2) 
        self.percent2.grid(row=3, column=2, stick='ew')
        self.percent3 = tk.Entry(self.win, width=4, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2) 
        self.percent3.grid(row=4, column=2, stick='ew')
        self.percent4 = tk.Entry(self.win, width=4, font=('Arial', 13, 'bold'), relief=tk.RAISED, bd=2)
        self.percent4.grid(row=5, column=2, stick='ew')
        self.f_simple = tk.Frame(self.win, width=50, bg='#c8edd0')
        self.f_simple.grid(row=9, column=0, columnspan=2, rowspan=2, stick='nswe', padx=(2, 2), pady=(2, 2))
        self.simple_color = tk.Label(self.f_simple, width=20, height=5)
        self.simple_color.pack(side="top", expand=True, fill='x')
        tooltip = Tooltip(self.simple_color, "Образец цвета")
        self.simple_color_image_p = tk.PhotoImage(file='./image/pantone2.png')
        self.simple_color_p = tk.Label(self.f_simple, image=self.simple_color_image_p)
        self.simple_color_p.pack(side="bottom", expand=True, fill='x')

        self.color = tk.Button(self.win, width=8, text='Save', font=('Arial', 10, 'bold'), relief=tk.GROOVE, bd=5)
        self.color.grid(row=8, column=0)
        self.update_color = tk.Button(self.win, width=8, text='Excel', font=('Arial', 10, 'bold'), relief=tk.GROOVE, bd=5, command=self.save_to_excel)
        self.update_color.grid(row=8, column=4, stick='wnse', padx=(5, 15), pady=(5, 5))
        tooltip = Tooltip(self.update_color, "Сохранить в файл Excel")
        self.calculate_button = tk.Button(self.win, width=8, text='Calculate', font=('Arial', 10, 'bold'), relief=tk.GROOVE, bd=5,
                                          command=self.calculate_ink)
        self.calculate_button.grid(row=8, column=3, padx=(5, 5), pady=(5, 5))
        tooltip = Tooltip(self.calculate_button, "Калькуляция")
        self.clean = tk.Button(self.win, width=8, text='Clean', font=('Arial', 10, 'bold'), relief=tk.GROOVE, bd=5, command=self.clear_all_entries)
        self.clean.grid(row=8, column=1, padx=(5, 5), pady=(5, 5))
        tooltip = Tooltip(self.clean, "Очистить все поля")
        
        

    # Привязка всплывающего меню к полю Entry1
        self.Entry1.bind('<Return>', self.handle_selection)
        self.Entry2.bind('<Return>', self.calculate_ink)



    # Очистка всех полей
    def clear_all_entries(self):
        self.percent1.delete(0, tk.END)
        self.percent2.delete(0, tk.END)
        self.percent3.delete(0, tk.END)
        self.percent4.delete(0, tk.END)
        self.Entry2.delete(0, tk.END)
        self.Entry1.delete(0, tk.END)
        self.ink1.delete(0, tk.END)
        self.ink2.delete(0, tk.END)
        self.ink3.delete(0, tk.END)
        self.ink4.delete(0, tk.END)
        self.mass1.delete(0, tk.END)
        self.mass2.delete(0, tk.END)
        self.mass3.delete(0, tk.END)
        self.mass4.delete(0, tk.END)
        self.simple_color.configure(bg='white')

        

    # функция вычисления
    def calculate_ink(self, event=None):
        ink_mass = float(self.Entry2.get())
        percent1_value = float(self.percent1.get()) / 100
        percent2_value = float(self.percent2.get()) / 100

        try:
            percent3_value = float(self.percent3.get()) / 100
        except ValueError:
            percent3_value = 0.0

        try:
            percent4_value = float(self.percent4.get()) / 100
        except ValueError:
            percent4_value = 0.0

        ink1_mass = ink_mass * percent1_value
        ink2_mass = ink_mass * percent2_value
        ink3_mass = ink_mass * percent3_value
        ink4_mass = ink_mass * percent4_value

        total_ink_mass = ink1_mass + ink2_mass + ink3_mass + ink4_mass

        if self.var.get() == 1:
            rounding_precision = 1
        elif self.var.get() == 2:
            rounding_precision = 2
        elif self.var.get() == 3:
            rounding_precision = 3

        self.mass1.delete(0, tk.END)
        if ink1_mass != 0:
            self.mass1.insert(0, round(ink1_mass, rounding_precision))
        self.mass2.delete(0, tk.END)
        if ink2_mass != 0:
            self.mass2.insert(0, round(ink2_mass, rounding_precision))
        self.mass3.delete(0, tk.END)
        if ink3_mass != 0:
            self.mass3.insert(0, round(ink3_mass, rounding_precision))
        self.mass4.delete(0, tk.END)
        if ink4_mass != 0:
            self.mass4.insert(0, round(ink4_mass, rounding_precision))

        self.Entry2.bind('<Return>', lambda event: self.calculate_ink())

        
    


    def update_entry_values(self, event):


        self.p1 = float(self.percent1.get()) if self.percent1.get() else 0
        self.p2 = float(self.percent2.get()) if self.percent2.get() else 0
        self.p3 = float(self.percent3.get()) if self.percent3.get() else 0
        self.p4 = float(self.percent4.get()) if self.percent4.get() else 0
    
        self.m1 = float(self.mass1.get()) if self.mass1.get() else None
        self.m2 = float(self.mass2.get()) if self.mass2.get() else None
        self.m3 = float(self.mass3.get()) if self.mass3.get() else None
        self.m4 = float(self.mass4.get()) if self.mass4.get() else None
    
        total_mass = sum([m for m in [self.m1, self.m2, self.m3, self.m4] if m is not None])
        if total_mass != 0:
            if event.widget == self.mass1:
                percent = self.p1
            elif event.widget == self.mass2:
                percent = self.p2
            elif event.widget == self.mass3:
                percent = self.p3
            elif event.widget == self.mass4:
                percent = self.p4
            new_mass = float(event.widget.get())
            entry2_value = (new_mass * 100) / percent
            self.Entry2.delete(0, tk.END)
            self.Entry2.insert(0, str(entry2_value))
    
        self.mass1.delete(0, tk.END)
        if self.m1 is not None:
            self.mass1.insert(0, str(self.m1))
    
        self.mass2.delete(0, tk.END)
        if self.m2 is not None:
            self.mass2.insert(0, str(self.m2))
    
        self.mass3.delete(0, tk.END)
        if self.m3 is not None:
            self.mass3.insert(0, str(self.m3))
    
        self.mass4.delete(0, tk.END)
        if self.m4 is not None:
            self.mass4.insert(0, str(self.m4))
        
        # Подписываемся на события изменения значений полей ввода

        self.mass1.bind('<Return>', self.update_entry_values)
        self.mass2.bind('<Return>', self.update_entry_values)
        self.mass3.bind('<Return>', self.update_entry_values)
        self.mass4.bind('<Return>', self.update_entry_values)

    def load_colors(self):
        self.cursor.execute("SELECT name FROM new_pantone_colors1")
        colors1 = self.cursor.fetchall()

        self.cursor.execute("SELECT name FROM new_pantone_colors2")
        colors2 = self.cursor.fetchall()

        self.cursor.execute("SELECT name FROM new_pantone_colors3")
        colors3 = self.cursor.fetchall()

        color_names = [color[0] for color in colors1 + colors2 + colors3]

        self.popup_menu.delete(0, tk.END)
        for name in color_names:
            self.popup_menu.add_command(label=name, command=lambda name=name: self.select_suggestion(name))
    

    def show_suggestions(self, event):
        query = self.Entry1.get()
        if len(query) >= 3:
            query = f'%{query}%'
            self.cursor.execute(
                "SELECT name FROM new_pantone_colors1 WHERE name LIKE ? UNION "
                "SELECT name FROM new_pantone_colors2 WHERE name LIKE ? UNION "
                "SELECT name FROM new_pantone_colors3 WHERE name LIKE ?",
                (query, query, query)
            )
            suggestions = self.cursor.fetchall()

            if suggestions:
                if not self.listbox:  # Проверяем, что listbox не создан
                    self.listbox = tk.Listbox(self.win, width=20, height=len(suggestions), relief=tk.FLAT, bg='#FCE85F')
                    self.listbox.place(x=20, y=40)
                    self.listbox.bind('<ButtonRelease-1>', self.select_suggestion)

                self.listbox.delete(0, tk.END)
                for suggestion in suggestions:
                    self.listbox.insert(tk.END, suggestion[0])
            elif self.listbox:
                self.listbox.destroy()
                self.listbox = None


    

    def select_suggestion(self, event):
        selected_index = self.listbox.curselection()

        if selected_index:
            selected_suggestion = self.listbox.get(selected_index[0])
            self.Entry1.delete(0, tk.END)
            self.Entry1.insert(tk.END, selected_suggestion)
            self.listbox.destroy()
            self.listbox = None
            self.fill_ink_info()
            self.Entry1.focus()
    
            # Вызывайте вашу функцию здесь

            self.fill_ink_info()

        # Удалите следующую строку, если не хотите, чтобы Entry автоматически устанавливал фокус после выбора значения
            self.Entry1.focus()

    # функция для заполнения информации о чернилах
    def fill_ink_info(self):
        if self.win.winfo_exists():
            # Проверка наличия виджета Entry1          
            name = self.Entry1.get()
            # очистка полей ввода и метки
            for ink_entry, percent_entry in zip([self.ink1, self.ink2, self.ink3, self.ink4],
                                                [self.percent1, self.percent2, self.percent3, self.percent4]):
                ink_entry.delete(0, tk.END)
                percent_entry.delete(0, tk.END)
                self.simple_color.configure(bg="white")

            # создание SQL-запросов для выборки данных из всех таблиц для данного имени
            queries = [
                """
                SELECT *
                FROM new_pantone_colors1
                WHERE name = ?
                """,
                """
                SELECT *
                FROM new_pantone_colors2
                WHERE name = ?
                """,
                """
                SELECT *
                FROM new_pantone_colors3
                WHERE name = ?
                """
            ]

            # выполнение запросов и вывод результатов, если найдено совпадение
            for query in queries:
                results = self.execute_query(query, (name,))
                if results:
                    row = results[0]
                    hex_code = row[1]
                    base_color1 = row[2]
                    percent_color1 = row[3]
                    base_color2 = row[4]
                    percent_color2 = row[5]
                    base_color3 = row[6] if len(row) > 6 else ""
                    percent_color3 = row[7] if len(row) > 7 else ""
                    base_color4 = row[8] if len(row) > 8 else ""
                    percent_color4 = row[9] if len(row) > 9 else ""

                    # обновление полей ввода и метки с полученными значениями
                    self.ink1.insert(tk.END, base_color1)
                    if self.ink1.get() in self.color_mapping:
                        self.ink1.config(fg=self.color_mapping[self.ink1.get()])
                    else:
                        self.ink1.config(fg="black")
                    self.percent1.insert(tk.END, percent_color1)
                    self.ink2.insert(tk.END, base_color2)
                    if self.ink2.get() in self.color_mapping:
                        self.ink2.config(fg=self.color_mapping[self.ink2.get()])
                    else:
                        self.ink2.config(fg="black")
                    self.percent2.insert(tk.END, percent_color2)
                    self.ink3.insert(tk.END, base_color3)
                    if self.ink3.get() in self.color_mapping:
                        self.ink3.config(fg=self.color_mapping[self.ink3.get()])
                    else:
                        self.ink3.config(fg="black")
                    self.percent3.insert(tk.END, percent_color3)
                    self.ink4.insert(tk.END, base_color4)
                    if self.ink4.get() in self.color_mapping:
                        self.ink4.config(fg=self.color_mapping[self.ink4.get()])
                    else:
                        self.ink4.config(fg="black")
                    self.percent4.insert(tk.END, percent_color4)
                    self.simple_color.configure(bg=hex_code)
                    break

    def execute_query(self, query, parameters=None):
        if parameters:
            self.cursor.execute(query, parameters)
        else:
            self.cursor.execute(query)
        return self.cursor.fetchall()
    def handle_selection(self, event=None):
        self.show_suggestions(event)
        self.fill_ink_info()


        #self.Entry1.bind("<KeyRelease>", self.show_suggestions)

    def save_to_excel(self):
        ink1_value = self.ink1.get()
        ink2_value = self.ink2.get()
        ink3_value = self.ink3.get()
        ink4_value = self.ink4.get()
        #entry1_value = self.Entry1.get().replace("p", "", 1)  # Удаление первой буквы "p" из значения Entry1
        #entry1_replace = self.Entry1.get().replace("p", "Pantone ", 1)
        entry1_value = self.Entry1.get()
        entry1_replace = "Pantone " + entry1_value

    
        if ink4_value and ink3_value and ink2_value and ink1_value:  # Если ink1, ink2, ink3 и ink4 не пустые
            workbook = openpyxl.load_workbook('./Excel_files/Pantone_4.xlsm')
            worksheet = workbook['Pantone 4']
              # название пантона
            worksheet['E6'] = entry1_value
            # масса
            worksheet['E8'] = self.mass1.get()
            worksheet['E9'] = self.mass2.get()
            worksheet['E10'] = self.mass3.get()
            worksheet['E11'] = self.mass4.get()

            #проценты
            worksheet['D8'] = self.percent1.get()
            worksheet['D9'] = self.percent2.get()
            worksheet['D10'] = self.percent3.get()
            worksheet['D11'] = self.percent4.get()
            # базовые цвета
            worksheet['B11'] = self.ink4.get()
            worksheet['B10'] = self.ink3.get()
            worksheet['B9'] = self.ink2.get()
            worksheet['B8'] = self.ink1.get()
            #Общая масса
            worksheet['E12'] = self.Entry2.get()

        elif ink3_value and ink2_value and ink1_value:  # Если ink1, ink2 и ink3 не пустые
            workbook = openpyxl.load_workbook('./Excel_files/Pantone_3.xlsm')
            worksheet = workbook['Pantone 3']
              # название пантона
            worksheet['E6'] = entry1_value
            # масса
            worksheet['E8'] = self.mass1.get()
            worksheet['E9'] = self.mass2.get()
            worksheet['E10'] = self.mass3.get()
 

            #проценты
            worksheet['D8'] = self.percent1.get()
            worksheet['D9'] = self.percent2.get()
            worksheet['D10'] = self.percent3.get()
       
            # базовые цвета
            worksheet['B10'] = self.ink3.get()
            worksheet['B9'] = self.ink2.get()
            worksheet['B8'] = self.ink1.get()
            #Общая масса
            worksheet['E11'] = self.Entry2.get()
        elif ink1_value and ink2_value:  # Если ink1 и ink2 не пустые
            workbook = openpyxl.load_workbook('./Excel_files/Pantone_2.xlsm')
            worksheet = workbook['Pantone 2']
              # название пантона
            worksheet['E6'] = entry1_value
            # масса
            worksheet['E8'] = self.mass1.get()
            worksheet['E9'] = self.mass2.get()
        
            #проценты
            worksheet['D8'] = self.percent1.get()
            worksheet['D9'] = self.percent2.get()
      
            # базовые цвета
            worksheet['B8'] = self.ink1.get()
            worksheet['B9'] = self.ink2.get()
       
            #Общая масса
            worksheet['E10'] = self.Entry2.get()
        else:
            print('Заполните поля')


        if workbook:
            worksheet = workbook.active

            # Получаем название листа
            sheet_name = entry1_replace 
    

            # Создаем объект выравнивания
            align = Alignment(horizontal='center', vertical='center')

       
       

            ## определение свойств для контура ячейки
            border_style = Side(style='medium', color='000000')
            border = Border(left=border_style, right=border_style, top=border_style, bottom=border_style)
         


     
            file_path = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel Files", "*.xlsx")], initialfile=f"{sheet_name}.xlsx")

            if file_path:
            # Сохранение книги Excel
                workbook.save(file_path)
                messagebox.showinfo("Сохранение", f"Файл сохранён: {sheet_name}.xlsx")
                print("Файл сохранен.")
            else:
                print("Отменено сохранение файла.")

    def close_connection(self):
        if self.conn:
            self.cursor.close()
            self.conn.close()
            print("Соединение с базой данных закрыто.")

    def on_close(self):
        self.win.destroy()
        self.kalc_button.config(state=tk.NORMAL)  # Восстанавливаем состояние кнопки

    def run(self):

        self.win.mainloop()

if __name__ == '__main__':
    calculator = PantoneCalculator()
    calculator.run()

