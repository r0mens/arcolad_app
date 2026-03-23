import tkinter as tk

class TextKeyboard:
    def __init__(self, root):
        self.root = root

    def open_keyboard_text(self, entry, event=None):
        self.entry = entry
        self.keyboard = tk.Toplevel(self.root)
        self.keyboard.overrideredirect(True)
        self.keyboard.geometry('370x155+210+280')

        self.keys = [
            ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'],
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', '.'],
            ['Z', 'X', 'C', 'V', 'B', 'N', 'M']
        ]

        for y, row in enumerate(self.keys):
            for x, key in enumerate(row):
                btn = tk.Button(self.keyboard, text=key, width=2, bg='#ABCDEF', command=lambda k=key: self.type_key(k))
                btn.grid(row=y, column=x, padx=2, pady=2, sticky="we")

        space_btn = tk.Button(self.keyboard, text='Space', width=36, bg='#ABCDEF', command=lambda: self.type_key('Space'))
        space_btn.grid(row=len(self.keys), column=0, columnspan=7, padx=2, pady=2, sticky="we")

        backspace_btn = tk.Button(self.keyboard, text='◄—', width=12, bg='#ABCDEF', command=lambda: self.type_key('◄-'))
        backspace_btn.grid(row=len(self.keys), column=7, columnspan=3, padx=2, pady=2, sticky="we")

        enter_btn = tk.Button(self.keyboard, text='Enter', width=12, bg='#ABCDEF', command=lambda: self.type_key('Enter'))
        enter_btn.grid(row=3, column=7, columnspan=3, padx=2, pady=2, sticky="we")

    def type_key(self, key):
        if key == 'Space':
            self.entry.insert(tk.END, ' ')
        elif key == '◄-':
            current_text = self.entry.get()
            self.entry.delete(len(current_text) - 1, tk.END)
        elif key == 'Enter':
            self.keyboard.destroy()
        else:
            self.entry.insert(tk.END, key)
