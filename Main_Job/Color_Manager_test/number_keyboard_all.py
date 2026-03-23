import tkinter as tk
from .window_manager import add_window, close_all_windows_except
from .logger_config import setup_logger

logger = setup_logger()

class NumberKeyboardAll:
    def __init__(self, root, bind_events):
        self.root = root
        self.keyboard_number_all = None
        self.bind_events = bind_events  # Сохраняем ссылку на функцию
        
        
    def open_keyboard_number_all(self, entry):
         # Закрываем все другие окна, оставляя только это
        close_all_windows_except(self.keyboard_number_all)
        
        # Получаем координаты поля ввода (entry) на экране
        x = entry.winfo_rootx() 
        y = entry.winfo_rooty() + entry.winfo_height() + 5  # Клавиатура появляется под полем ввода

        # Закрываем предыдущее окно клавиатуры, если оно существует
        if self.keyboard_number_all is not None:
            self.keyboard_number_all.destroy()

        # Создание окна клавиатуры
        self.keyboard_number_all = tk.Toplevel(self.root)
        self.keyboard_number_all.overrideredirect(True)  # Убираем стандартные заголовки окна
        self.keyboard_number_all.geometry(f'150x160+{x}+{y}')  # Позиционируем клавиатуру ря

         # Временное поле ввода
        self.temp_entry = tk.Entry(self.keyboard_number_all, font=("Arial", 10, 'bold'), bd=4)
        self.temp_entry.grid(row=0, column=0, columnspan=4, pady=4, padx=1, sticky="we")

         # Копируем текст из текущего поля (entry) во временное поле (temp_entry)
        self.temp_entry.insert(0, entry.get())

        # 🔹 Добавляем print для отладки
        logger.info(f"[DEBUG] Открыта клавиатура для Entry: {entry}")
        logger.info(f"[DEBUG] Содержимое Entry вставлено в temp_entry: '{self.temp_entry.get()}'")
        # Добавляем клавиатуру в список открытых окон
        add_window(self.keyboard_number_all)
        self.keys_n = [
            ['1', '2', '3'],
            ['4', '5', '6'],
            ['7', '8', '9'],
            ['0', '.']
        ]

        for y, row in enumerate(self.keys_n, 1):
            for x, key_n in enumerate(row):
                btn = tk.Button(self.keyboard_number_all, text=key_n, width=2, bg='gray', fg='white', command=lambda k=key_n: self.type_key_n(self.temp_entry, k))
                btn.grid(row=y, column=x, padx=1, pady=1, sticky="wens")
        def vertical_text(text):
            return '\n'.join(text)
        text = "ENTER"
        backspace_btn = tk.Button(self.keyboard_number_all, text='◄—', width=2, bg='blue', fg='white', command=lambda: self.type_key_n(self.temp_entry, '◄-'))
        backspace_btn.grid(row=4, column=2, padx=1, pady=1, sticky="we")

        enter_btn = tk.Button(self.keyboard_number_all, text=vertical_text(text), width=2, bg='green', fg='white', command=lambda: self.confirm_input(entry))
        enter_btn.grid(row=1, column=3, rowspan=3, padx=1, pady=1, sticky="wens")

        clear_btn = tk.Button(self.keyboard_number_all, text='CE', width=2, bg='red', fg='white', command=lambda: self.type_key_n(self.temp_entry, 'CE'))
        clear_btn.grid(row=4, column=3,  padx=1, pady=1, sticky="we")

        
    def type_key_n(self, widget, key_n):
        if key_n == '◄-':
            current_text = widget.get()
            widget.delete(len(current_text) - 1, tk.END)
        elif key_n == 'Enter':
            self.close_keyboard()  # Закрыть клавиатуру при нажатии Enter            
        elif key_n == 'CE':
            current_text = widget.get()
            widget.delete(0, tk.END)
        else:
            widget.insert(tk.END, key_n)
    def confirm_input(self, entry):
        # Передача текста из временного поля в основное
        if self.temp_entry:
            entry.delete(0, tk.END)
            entry.insert(0, self.temp_entry.get())
        # Закрытие всплывающего окна
        if self.keyboard_number_all is not None:
            self.keyboard_number_all.destroy()
            self.keyboard_number_all = None

    def close_keyboard(self):
        """Функция закрытия клавиатуры."""
        if self.keyboard_number_all is not None:
            self.keyboard_number_all.destroy()  # Закрываем клавиатуру
            self.keyboard_number_all = None  # Сбрасываем ссылку на клавиатуру