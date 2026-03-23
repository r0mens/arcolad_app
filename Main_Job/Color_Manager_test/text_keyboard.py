import tkinter as tk
#from PIL import Image, ImageTk, ImageDraw
from tkinter import PhotoImage
from .window_manager import add_window, close_all_windows_except




class TextKeyboard:
    def __init__(self, root, handle_selection):
        self.root = root
        self.current_language = 'ru'  # Начальная раскладка - русская
        self.handle_selection = handle_selection  # Сохраняем ссылку на функцию
        self.keyboard = None
        self.x = 0
        self.y = 0
        

    def open_keyboard_text(self, entry, event=None):
        # Закрываем все другие окна, оставляя только это
        close_all_windows_except(self.keyboard)
        # Получаем координаты поля ввода (entry) на экране
        self.x = entry.winfo_rootx() #+ entry.winfo_rootx() + 5
        self.y = entry.winfo_rooty() + entry.winfo_height() + 10  # Клавиатура появляется под полем ввода

        # Закрываем предыдущее окно клавиатуры, если оно существует
        if self.keyboard is not None:
            self.keyboard.destroy()

        # Создание окна клавиатуры
        self.keyboard = tk.Toplevel(self.root)
        self.keyboard.overrideredirect(True)  # Убираем стандартные заголовки окна
        self.keyboard.geometry(f'313x140+{self.x}+{self.y}')  # Позиционируем клавиатуру

        # Добавляем клавиатуру в список открытых окон
        add_window(self.keyboard)
        self.lang_ico = tk.PhotoImage(file='./image/lang_im.png')
        self.selected_entry = entry

        self.keys_en = [
            ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'],
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', '.'],
            ['Z', 'X', 'C', 'V', 'B', 'N', 'M']
        ]
        self.keys_ru = [
            ['Ё', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '.'],
            ['Й', 'Ц', 'У', 'К', 'Е', 'Н', 'Г', 'Ш', 'Щ', 'З', 'Х', 'Ъ'],
            ['Ф', 'Ы', 'В', 'А', 'П', 'Р', 'О', 'Л', 'Д', 'Ж', 'Э'],
            ['Я', 'Ч', 'С', 'М', 'И', 'Т', 'Ь', 'Б', 'Ю']
        ]

        
        self.draw_keys()

    def draw_keys(self):
        keys = self.keys_ru if self.current_language == 'ru' else self.keys_en
        for widget in self.keyboard.winfo_children():
            widget.grid_forget()

        for y, row in enumerate(keys):
            for x, key in enumerate(row):
                btn = tk.Button(self.keyboard, text=key, width=2, bg='gray', fg='white', command=lambda k=key: self.type_key(self.selected_entry, k))
                btn.grid(row=y, column=x, padx=1, pady=1, sticky="we")
        
        if self.current_language == 'ru':
        # Перерисовка специальных кнопок
            space_btn = tk.Button(self.keyboard, text='Пробел', width=12, bg='orange', fg='black', command=lambda: self.type_key(self.selected_entry, 'Space'))
            space_btn.grid(row=4, column=2, columnspan=7, padx=1, pady=1, sticky="we")
    
            backspace_btn = tk.Button(self.keyboard, text='◄—', width=9, bg='blue', fg='white', command=lambda: self.type_key(self.selected_entry, '◄-'))
            backspace_btn.grid(row=4, column=9, columnspan=3, padx=1, pady=1, sticky="we")
    
            enter_btn = tk.Button(self.keyboard, text='Ввод', width=9, bg='green', fg='white', command=lambda: self.type_key(self.selected_entry, 'Enter'))
            enter_btn.grid(row=3, column=9, columnspan=3, padx=1, pady=1, sticky="we")

            clear_btn = tk.Button(self.keyboard, text='CE', width=2, bg='red', fg='white', command=lambda: self.type_key(self.selected_entry, 'CE'))
            clear_btn.grid(row=2, column=11, padx=1, pady=1, sticky="we")
    
                # Перерисовка кнопки переключения языка
            self.lang_bt = tk.Button(self.keyboard, text='РУС', width=4, takefocus=True, command=self.switch_language)
            self.lang_bt.grid(row=4, column=0, columnspan=2, padx=1, pady=1, sticky="we")
            self.keyboard.geometry(f'313x140+{self.x}+{self.y}')  # Позиционируем клавиатуру
        else:
             # Перерисовка специальных кнопок
            space_btn = tk.Button(self.keyboard, text='Space', width=12, bg='orange', fg='black', command=lambda: self.type_key(self.selected_entry, 'Space'))
            space_btn.grid(row=4, column=2, columnspan=4, padx=1, pady=1, sticky="we")
    
            backspace_btn = tk.Button(self.keyboard, text='◄—', width=9, bg='blue', fg='white', command=lambda: self.type_key(self.selected_entry, '◄-'))
            backspace_btn.grid(row=4, column=7, columnspan=3, padx=1, pady=1, sticky="we")
    
            enter_btn = tk.Button(self.keyboard, text='Enter', width=9, bg='green', fg='white', command=lambda: self.type_key(self.selected_entry, 'Enter'))
            enter_btn.grid(row=3, column=7, columnspan=3, padx=1, pady=1, sticky="we")

            clear_btn = tk.Button(self.keyboard, text='CE', width=2, bg='red', fg='white', command=lambda: self.type_key(self.selected_entry, 'CE'))
            clear_btn.grid(row=4, column=6, padx=1, pady=1, sticky="we")
    
                # Перерисовка кнопки переключения языка
            self.lang_bt = tk.Button(self.keyboard, text='ENG', width=4, takefocus=True, command=self.switch_language)
            self.lang_bt.grid(row=4, column=0, columnspan=2, padx=1, pady=1, sticky="we")
            self.keyboard.geometry(f'260x140+{self.x}+{self.y}')  # Позиционируем клавиатуру

            

    def switch_language(self):
        self.current_language = 'en' if self.current_language == 'ru' else 'ru'
        self.draw_keys()

    def type_key(self, widget, key):
        if key == 'Space':
            widget.insert(tk.END, ' ')
        elif key == '◄-':
            current_text = widget.get()
            widget.delete(len(current_text) - 1, tk.END)
        elif key == 'CE':
            widget.delete(0, tk.END)
        elif key == 'Enter':
            # Действие при нажатии Enter: вызываем handle_selection и закрываем клавиатуру
            self.handle_selection()  # Вызываем переданную функцию
            self.close_keyboard()
        else:
            widget.insert(tk.END, key)
    
    def close_keyboard(self):
        """Функция закрытия клавиатуры."""
        if self.keyboard is not None:
            self.keyboard.destroy()  # Закрываем клавиатуру
            self.keyboard = None  # Сбрасываем ссылку на клавиатуру

    
