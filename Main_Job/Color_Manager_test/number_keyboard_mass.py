import tkinter as tk


class NumberKeyboardPercent:
    def __init__(self, root):
        self.root = root

    def open_keyboard_number(self, entry):
        self.keyboard_number = tk.Toplevel(self.root)
        self.keyboard_number.overrideredirect(True)
        self.keyboard_number.geometry('110x120+210+280')

        self.keys_n = [
            ['1', '2', '3'],
            ['4', '5', '6'],
            ['7', '8', '9'],
            ['0', '.']
        ]

        for y, row in enumerate(self.keys_n):
            for x, key_n in enumerate(row):
                btn = tk.Button(self.keyboard_number, text=key_n, width=2, bg='gray', fg='white', command=lambda k=key_n: self.type_key_n(entry, k))
                btn.grid(row=y, column=x, padx=1, pady=1, sticky="we")
        def vertical_text(text):
            return '\n'.join(text)
        text = "ENTER"
        backspace_btn = tk.Button(self.keyboard_number, text='◄—', width=2, bg='blue', fg='white', command=lambda: self.type_key_n(entry, '◄-'))
        backspace_btn.grid(row=3, column=2, padx=1, pady=1, sticky="we")

        enter_btn = tk.Button(self.keyboard_number, text=vertical_text(text), width=2, bg='green', fg='white', command=lambda: self.type_key_n(entry, 'Enter'))
        enter_btn.grid(row=0, column=3, rowspan=3, padx=1, pady=1, sticky="ns")

        clear_btn = tk.Button(self.keyboard_number, text='CE', width=2, bg='red', fg='white', command=lambda: self.type_key_n(entry, 'CE'))
        clear_btn.grid(row=3, column=3,  padx=1, pady=1)
    def type_key_n(self, widget, key_n):
        if key_n == '◄-':
            current_text = widget.get()
            widget.delete(len(current_text) - 1, tk.END)
        elif key_n == 'Enter':
            # Действие при нажатии Enter, например, сохранение данных или закрытие клавиатуры
            self.keyboard_number.destroy()
        elif key_n == 'CE':
            current_text = widget.get()
            widget.delete(0, tk.END)
        else:
            widget.insert(tk.END, key_n)