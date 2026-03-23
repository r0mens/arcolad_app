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
            mass.bind('<Return>', self.update_entry_values)  # Подписка на Enter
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


    