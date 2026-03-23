import tkinter as tk
#from PIL import Image, ImageTk, ImageDraw
from tkinter import PhotoImage
from .window_manager import add_window, close_all_windows_except




class KeyboardText:
    def __init__(self, root):
        self.root = root
        self.current_language = 'ru'  # Начальная раскладка - русская
        self.text_keyboard = None
        self.x = 0
        self.y = 0
        
        

    def keyboard_text_open(self, entry, event=None):
         # Закрываем все другие окна, оставляя только это
        close_all_windows_except(self.text_keyboard)
        
        # Получаем координаты поля ввода (entry) на экране
        self.x = entry.winfo_rootx() - 50
        self.y = entry.winfo_rooty() + entry.winfo_height() + 2


        # Закрываем предыдущее окно клавиатуры, если оно существует
        if self.text_keyboard is not None:
            self.text_keyboard.destroy()

        # Создание окна клавиатуры
        self.text_keyboard = tk.Toplevel(self.root)
        self.text_keyboard.overrideredirect(True)  # Убираем стандартные заголовки окна
        self.text_keyboard.geometry(f'313x140+{self.x}+{self.y}')  # Позиционируем клавиатуру
        # Добавляем клавиатуру в список открытых окон
        add_window(self.text_keyboard)
        #self.lang_ico = tk.PhotoImage(file='./image/lang_im.png')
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

        
        # Передаём координаты в функцию draw_keys
        self.draw_keys()

    def draw_keys(self):
        keys = self.keys_ru if self.current_language == 'ru' else self.keys_en
        for widget in self.text_keyboard.winfo_children():
            widget.grid_forget()

        for y, row in enumerate(keys):
            for x, key in enumerate(row):
                btn = tk.Button(self.text_keyboard, text=key, width=2, bg='gray', fg='white', command=lambda k=key: self.type_key(self.selected_entry, k))
                btn.grid(row=y, column=x, padx=1, pady=1, sticky="we")
        
        if self.current_language == 'ru':
        # Перерисовка специальных кнопок
            space_btn = tk.Button(self.text_keyboard, text='Пробел', width=12, bg='orange', fg='black', command=lambda: self.type_key(self.selected_entry, 'Space'))
            space_btn.grid(row=4, column=2, columnspan=7, padx=1, pady=1, sticky="we")
    
            backspace_btn = tk.Button(self.text_keyboard, text='◄—', width=3, bg='blue', fg='white', command=lambda: self.type_key(self.selected_entry, '◄-'))
            backspace_btn.grid(row=4, column=11, padx=1, pady=1, sticky="we")
    
            enter_btn = tk.Button(self.text_keyboard, text='Ввод', width=9, bg='green', fg='white', command=lambda: self.type_key(self.selected_entry, 'Enter'))
            enter_btn.grid(row=3, column=9, columnspan=3, padx=1, pady=1, sticky="we")

            clear_btn = tk.Button(self.text_keyboard, text='CE', width=2, bg='red', fg='white', command=lambda: self.type_key(self.selected_entry, 'CE'))
            clear_btn.grid(row=2, column=11, padx=1, pady=1, sticky="we")

            tab_btn = tk.Button(self.text_keyboard, text='Таб', width=4, bg='pink', fg='black', command= lambda: self.type_key(self.selected_entry, 'Tab'))
            tab_btn.grid(row=4, column=9, columnspan=2, padx=1, pady=1, sticky="we")
     
                # Перерисовка кнопки переключения языка,
            self.lang_bt = tk.Button(self.text_keyboard, text='РУС', width=4, takefocus=True, command=self.switch_language)
            self.lang_bt.grid(row=4, column=0, columnspan=2, padx=1, pady=1, sticky="we")
            self.text_keyboard.geometry(f'313x140+{self.x}+{self.y}')  # Позиционируем клавиатуру
            # Изменение размера окна для русской клавиатуры
            
        else:
             # Перерисовка специальных кнопок
            space_btn = tk.Button(self.text_keyboard, text='Space', width=12, bg='orange', fg='black', command=lambda: self.type_key(self.selected_entry, 'Space'))
            space_btn.grid(row=4, column=2, columnspan=4, padx=1, pady=1, sticky="we")
    
            backspace_btn = tk.Button(self.text_keyboard, text='◄—', width=3, bg='blue', fg='white', command=lambda: self.type_key(self.selected_entry, '◄-'))
            backspace_btn.grid(row=4, column=9, padx=1, pady=1, sticky="e")
    
            enter_btn = tk.Button(self.text_keyboard, text='Enter', width=8, bg='green', fg='white', command=lambda: self.type_key(self.selected_entry, 'Enter'))
            enter_btn.grid(row=3, column=7, columnspan=3, padx=1, pady=1, sticky="we")

            clear_btn = tk.Button(self.text_keyboard, text='CE', width=2, bg='red', fg='white', command=lambda: self.type_key(self.selected_entry, 'CE'))
            clear_btn.grid(row=4, column=6, padx=1, pady=1, sticky="we")

            tab_btn = tk.Button(self.text_keyboard, text='Tab', width=4, bg='pink', fg='black', command= lambda: self.type_key(self.selected_entry, 'Tab'))
            tab_btn.grid(row=4, column=7, columnspan=2, padx=1, pady=1, sticky="we")
    
                # Перерисовка кнопки переключения языка
            self.lang_bt = tk.Button(self.text_keyboard, text='ENG', width=4, takefocus=True, command=self.switch_language)
            self.lang_bt.grid(row=4, column=0, columnspan=2, padx=1, pady=1, sticky="we")
            self.text_keyboard.geometry(f'260x140+{self.x}+{self.y}')  # Позиционируем клавиатуру


    def switch_language(self):
        self.current_language = 'en' if self.current_language == 'ru' else 'ru'
        self.draw_keys()

    def type_key(self, widget, key):
        if key == 'Space':
            widget.insert(tk.INSERT, ' ')  # Вставляем пробел в текущую позицию курсора
        elif key == '◄-':
            current_text = widget.get("1.0", tk.END)  # Получаем весь текст из Text
            if current_text.strip():  # Если текст не пустой
                widget.delete(f"end-2c")  # Удаляем последний символ
        elif key == 'CE':
            widget.delete("1.0", tk.END)  # Очищаем все содержимое Text
        elif key == 'Enter':
            self.text_keyboard.destroy()  # Закрываем клавиатуру
        elif key == 'Tab':
            widget.insert(tk.INSERT, '\n')  # Вставляем символ табуляции (таб)
        else:
            widget.insert(tk.INSERT, key)  # Вставляем на позицию курсора
    
    

