import tkinter as tk
from tkinter import messagebox
from decimal import Decimal, InvalidOperation

class CalcFunctions:
    def __init__(self, entry2, percent1, percent2, percent3, percent4, mass1, mass2, mass3, mass4, var):
        self.Entry2 = entry2
        self.percent1 = percent1
        self.percent2 = percent2
        self.percent3 = percent3
        self.percent4 = percent4
        self.mass1 = mass1
        self.mass2 = mass2
        self.mass3 = mass3
        self.mass4 = mass4
        self.var = var

    def calculate_ink_pantone(self, event=None):
        try:
            ink_mass = Decimal(self.Entry2.get())
        except (ValueError, InvalidOperation):
            messagebox.showerror("Ошибка", "Введите корректное значение общей массы краски.")
            return
        
        try:
            percent1_value = Decimal(self.percent1.get()) / Decimal('100')
        except (ValueError, InvalidOperation):
            messagebox.showerror("Ошибка", "Введите корректное значение процента 1.")
            return

        try:
            percent2_value = Decimal(self.percent2.get()) / Decimal('100')
        except (ValueError, InvalidOperation):
            messagebox.showerror("Ошибка", "Введите корректное значение процента 2.")
            return

        try:
            percent3_value = Decimal(self.percent3.get()) / Decimal('100')
        except (ValueError, InvalidOperation):
            percent3_value = Decimal('0.0')

        try:
            percent4_value = Decimal(self.percent4.get()) / Decimal('100')
        except (ValueError, InvalidOperation):
            percent4_value = Decimal('0.0')

        ink1_mass = ink_mass * percent1_value
        ink2_mass = ink_mass * percent2_value
        ink3_mass = ink_mass * percent3_value
        ink4_mass = ink_mass * percent4_value

        total_ink_mass = ink1_mass + ink2_mass + ink3_mass + ink4_mass

        if self.var.get() == 1:
            rounding_precision = Decimal('0.1')
        elif self.var.get() == 2:
            rounding_precision = Decimal('0.01')
        elif self.var.get() == 3:
            rounding_precision = Decimal('0.001')

        self.mass1.delete(0, tk.END)
        if ink1_mass != Decimal('0'):
            self.mass1.insert(0, str(ink1_mass.quantize(rounding_precision)))
        self.mass2.delete(0, tk.END)
        if ink2_mass != Decimal('0'):
            self.mass2.insert(0, str(ink2_mass.quantize(rounding_precision)))
        self.mass3.delete(0, tk.END)
        if ink3_mass != Decimal('0'):
            self.mass3.insert(0, str(ink3_mass.quantize(rounding_precision)))
        self.mass4.delete(0, tk.END)
        if ink4_mass != Decimal('0'):
            self.mass4.insert(0, str(ink4_mass.quantize(rounding_precision)))

    def update_entry_values_pantone(self, event):
        try:
            self.p1 = Decimal(self.percent1.get()) if self.percent1.get() else Decimal('0')
            self.p2 = Decimal(self.percent2.get()) if self.percent2.get() else Decimal('0')
            self.p3 = Decimal(self.percent3.get()) if self.percent3.get() else Decimal('0')
            self.p4 = Decimal(self.percent4.get()) if self.percent4.get() else Decimal('0')

            self.m1 = Decimal(self.mass1.get()) if self.mass1.get() else None
            self.m2 = Decimal(self.mass2.get()) if self.mass2.get() else None
            self.m3 = Decimal(self.mass3.get()) if self.mass3.get() else None
            self.m4 = Decimal(self.mass4.get()) if self.mass4.get() else None
        except (ValueError, InvalidOperation):
            messagebox.showerror("Ошибка", "Введите корректное значение массы или процента.")
            return

        total_mass = sum([m for m in [self.m1, self.m2, self.m3, self.m4] if m is not None])
        if total_mass != Decimal('0'):
            if event.widget == self.mass1:
                percent = self.p1
            elif event.widget == self.mass2:
                percent = self.p2
            elif event.widget == self.mass3:
                percent = self.p3
            elif event.widget == self.mass4:
                percent = self.p4
            try:
                new_mass = Decimal(event.widget.get())
                entry2_value = (new_mass * Decimal('100')) / percent
                if self.var.get() == 1:
                    rounding_precision = Decimal('0.1')
                elif self.var.get() == 2:
                    rounding_precision = Decimal('0.01')
                elif self.var.get() == 3:
                    rounding_precision = Decimal('0.001')
                entry2_value = entry2_value.quantize(rounding_precision)
                self.Entry2.delete(0, tk.END)
                self.Entry2.insert(0, str(entry2_value))
            except (ValueError, InvalidOperation):
                messagebox.showerror("Ошибка", "Введите корректное значение массы.")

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
        self.mass1.bind('<Return>', self.update_entry_values_pantone)
        self.mass2.bind('<Return>', self.update_entry_values_pantone)
        self.mass3.bind('<Return>', self.update_entry_values_pantone)
        self.mass4.bind('<Return>', self.update_entry_values_pantone)
