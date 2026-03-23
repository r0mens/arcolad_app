import tkinter as tk
from tkinter import messagebox
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

class CalcFunctionsCustom:
    def __init__(self, entry2, percent1, percent2, percent3, percent4, percent5, percent6,
                 percent7, percent8, percent9, percent10, mass1, mass2, mass3, mass4, mass5, 
                 mass6, mass7, mass8, mass9, mass10, var):
        self.Entry2 = entry2
        self.percent1 = percent1
        self.percent2 = percent2
        self.percent3 = percent3
        self.percent4 = percent4
        self.percent5 = percent5
        self.percent6 = percent6
        self.percent7 = percent7
        self.percent8 = percent8
        self.percent9 = percent9
        self.percent10 = percent10

        self.mass1 = mass1
        self.mass2 = mass2
        self.mass3 = mass3
        self.mass4 = mass4
        self.mass5 = mass5
        self.mass6 = mass6
        self.mass7 = mass7
        self.mass8 = mass8
        self.mass9 = mass9
        self.mass10 = mass10

        self.var = var

        # Подписка на изменение значений mass
        for mass in [self.mass1, self.mass2, self.mass3, self.mass4, self.mass5, 
                     self.mass6, self.mass7, self.mass8, self.mass9, self.mass10]:
            mass.bind('<Button-2>', self.update_entry_values)  # Подписка на Enter
        # Подписка на Enter в поле Entry2
        self.Entry2.bind('<Return>', self.calculate_ink_custom)

    def calculate_ink_custom(self, event=None):
        try:
            ink_mass = Decimal(self.Entry2.get())
        except InvalidOperation:
            messagebox.showerror("Ошибка", "Введите корректное значение общей массы краски.")
            return

        def get_percent_value(percent_entry):
            try:
                return Decimal(percent_entry.get()) / Decimal(100)
            except InvalidOperation:
                return Decimal(0)

        percent_values = [get_percent_value(self.percent1), get_percent_value(self.percent2), 
                          get_percent_value(self.percent3), get_percent_value(self.percent4), 
                          get_percent_value(self.percent5), get_percent_value(self.percent6), 
                          get_percent_value(self.percent7), get_percent_value(self.percent8), 
                          get_percent_value(self.percent9), get_percent_value(self.percent10)]

        ink_masses = [ink_mass * percent for percent in percent_values]

        rounding_precision = Decimal(10) ** -self.var.get()

        for i, mass in enumerate([self.mass1, self.mass2, self.mass3, self.mass4, self.mass5, 
                                  self.mass6, self.mass7, self.mass8, self.mass9, self.mass10]):
            mass.delete(0, tk.END)
            if ink_masses[i] != 0:
                rounded_mass = ink_masses[i].quantize(rounding_precision, rounding=ROUND_HALF_UP)
                mass.insert(0, str(rounded_mass))

    def update_entry_values(self, event):
        def get_decimal(entry):
            try:
                return Decimal(entry.get())
            except InvalidOperation:
                return Decimal(0)

        p_values = [get_decimal(self.percent1), get_decimal(self.percent2), get_decimal(self.percent3), 
                    get_decimal(self.percent4), get_decimal(self.percent5), get_decimal(self.percent6), 
                    get_decimal(self.percent7), get_decimal(self.percent8), get_decimal(self.percent9), 
                    get_decimal(self.percent10)]

        m_values = [self.mass1.get(), self.mass2.get(), self.mass3.get(), self.mass4.get(), 
                    self.mass5.get(), self.mass6.get(), self.mass7.get(), self.mass8.get(), 
                    self.mass9.get(), self.mass10.get()]

        total_mass = sum(Decimal(m) if m else Decimal(0) for m in m_values)
        if total_mass != 0:
            index = [self.mass1, self.mass2, self.mass3, self.mass4, self.mass5, self.mass6, 
                     self.mass7, self.mass8, self.mass9, self.mass10].index(event.widget)
            percent = p_values[index]
            new_mass = get_decimal(event.widget)
            if percent != 0:
                Entry2_value = (new_mass * Decimal(100)) / percent
                rounding_precision = Decimal(10) ** -self.var.get()
                rounded_Entry2_value = Entry2_value.quantize(rounding_precision, rounding=ROUND_HALF_UP)
                self.Entry2.delete(0, tk.END)
                self.Entry2.insert(0, str(rounded_Entry2_value))
        
        for i, mass in enumerate([self.mass1, self.mass2, self.mass3, self.mass4, self.mass5, 
                                  self.mass6, self.mass7, self.mass8, self.mass9, self.mass10]):
            mass.delete(0, tk.END)
            mass.insert(0, str(m_values[i]))
    
    

    def calculate_percent_custom(self, event=None):
        # Функция для получения значения из поля массы
        def get_mass_value(mass_entry):
            try:
                return Decimal(mass_entry.get())
            except InvalidOperation:
                return Decimal(0)
    
        # Получаем значения всех полей веса и суммируем их для общей массы
        ink_masses = [get_mass_value(self.mass1), get_mass_value(self.mass2), get_mass_value(self.mass3),
                      get_mass_value(self.mass4), get_mass_value(self.mass5), get_mass_value(self.mass6),
                      get_mass_value(self.mass7), get_mass_value(self.mass8), get_mass_value(self.mass9),
                      get_mass_value(self.mass10)]
    
        # Суммируем значения для получения общей массы
        total_mass = sum(ink_masses)
    
        # Проверяем, чтобы общая масса была больше нуля
        if total_mass == 0:
            messagebox.showerror("Ошибка", "Общая масса не может быть равна нулю. Введите хотя бы одно значение веса.")
            return
    
        # Округляем общую массу в соответствии с требуемой точностью
        rounding_precision = Decimal(10) ** -self.var.get()
        rounded_total_mass = total_mass.quantize(rounding_precision, rounding=ROUND_HALF_UP)
    
        # Обновляем поле с общей массой (Entry2)
        self.Entry2.delete(0, tk.END)
        self.Entry2.insert(0, str(rounded_total_mass))
    
        # Рассчитываем проценты на основе введённых значений масс и общей массы
        percent_values = [(mass / total_mass) * Decimal(100) if total_mass != 0 else Decimal(0) for mass in ink_masses]
    
        # Проверка, чтобы сумма процентов не превышала 100
        total_percent = sum(percent_values)
        if total_percent > 100:
            messagebox.showerror("Ошибка", "Сумма процентов не может превышать 100%. Проверьте введённые значения.")
            return
    
        # Обновляем поля с процентами
        for i, percent in enumerate([self.percent1, self.percent2, self.percent3, self.percent4, self.percent5,
                                     self.percent6, self.percent7, self.percent8, self.percent9, self.percent10]):
            percent.delete(0, tk.END)
            if ink_masses[i] != 0:
                rounded_percent = percent_values[i].quantize(rounding_precision, rounding=ROUND_HALF_UP)
                percent.insert(0, str(rounded_percent))
    
    