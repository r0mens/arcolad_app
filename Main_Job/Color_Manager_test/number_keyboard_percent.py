import tkinter as tk
from .window_manager import add_window, close_all_windows_except

class NumberKeyboardPercent:
    def __init__(self, root):
        self.root = root
        self.keyboard_number = None
        

    def open_keyboard_number(self, entry, check_sum_callback=None):

         # Закрываем все другие окна, оставляя только это
        close_all_windows_except(self.keyboard_number)
        # Получаем координаты поля ввода (entry) на экране
        x = entry.winfo_rootx() #+ entry.winfo_rootx() + 25
        y = entry.winfo_rooty() + entry.winfo_height() + 8  # Клавиатура появляется под полем ввода

        # Закрываем предыдущее окно клавиатуры, если оно существует
        if self.keyboard_number is not None:
            self.keyboard_number.destroy()

        # Создание окна клавиатуры
        self.keyboard_number = tk.Toplevel(self.root)
        self.keyboard_number.overrideredirect(True)  # Убираем стандартные заголовки окна
        self.keyboard_number.geometry(f'110x120+{x}+{y}')  # Позиционируем клавиатуру ря
        # Добавляем клавиатуру в список открытых окон
        add_window(self.keyboard_number)
        self.keys_n = [
            ['1', '2', '3'],
            ['4', '5', '6'],
            ['7', '8', '9'],
            ['0', '.']
        ]

        for y, row in enumerate(self.keys_n):
            for x, key_n in enumerate(row):
                btn = tk.Button(self.keyboard_number, text=key_n, width=2, bg='gray', fg='white', command=lambda k=key_n: self.type_key_n(entry, k, check_sum_callback))
                btn.grid(row=y, column=x, padx=1, pady=1, sticky="we")

        def vertical_text(text):
            return '\n'.join(text)
        text = "ENTER"
        backspace_btn = tk.Button(self.keyboard_number, text='◄—', width=2, bg='blue', fg='white', command=lambda: self.type_key_n(entry, '◄-', check_sum_callback))
        backspace_btn.grid(row=3, column=2, padx=1, pady=1, sticky="we")

        enter_btn = tk.Button(self.keyboard_number, text=vertical_text(text), width=2, bg='green', fg='white', command=lambda: self.type_key_n(entry, 'Enter', check_sum_callback))
        enter_btn.grid(row=0, column=3, rowspan=3, padx=1, pady=1, sticky="ns")

        clear_btn = tk.Button(self.keyboard_number, text='CE', width=2, bg='red', fg='white', command=lambda: self.type_key_n(entry, 'CE', check_sum_callback))
        clear_btn.grid(row=3, column=3, padx=1, pady=1)

    def type_key_n(self, widget, key_n, check_sum_callback=None):
        if key_n == '◄-':
            current_text = widget.get()
            widget.delete(len(current_text) - 1, tk.END)
        elif key_n == 'Enter':
            if self.keyboard_number is not None:
                self.keyboard_number.destroy()  # Закрываем клавиатуру
                self.keyboard_number = None  # Сбрасываем ссылку на клавиатуру
            # Вызов callback для проверки процентов
            if check_sum_callback:
                check_sum_callback()
        elif key_n == 'CE':
            widget.delete(0, tk.END)
        else:
            widget.insert(tk.END, key_n)
