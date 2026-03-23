import tkinter as tk

class EntryManager:
    def __init__(self, entry_widget):
        self.entry_widget = entry_widget
        self.create_widgets()

    def create_widgets(self):
        # Создаем контекстное меню
        context_menu = tk.Menu(self.entry_widget, tearoff=0)
        context_menu.add_command(label="Копировать", command=self.copy_text)
        context_menu.add_command(label="Вырезать", command=self.cut_text)
        context_menu.add_command(label="Вставить", command=lambda: self.paste_text(event=None))  # Унифицированная функция
        context_menu.add_command(label="Удалить", command=self.delete_selection)
        context_menu.add_separator()
        context_menu.add_command(label="Выбрать все", command=self.select_all)

        # Привязываем контекстное меню к правой кнопке мыши
        self.entry_widget.bind("<Button-3>", lambda event: context_menu.post(event.x_root, event.y_root))
        
        # Переопределяем комбинации клавиш с использованием keycode
        self.entry_widget.bind("<Control-KeyPress-v>", self.paste_text)
        self.entry_widget.bind("<Control-KeyPress-c>", lambda event: self.copy_text())
        self.entry_widget.bind("<Control-KeyPress-x>", lambda event: self.cut_text())
        self.entry_widget.bind("<Delete>", lambda event: self.delete_selection())
        self.entry_widget.bind("<Control-KeyPress-a>", lambda event: self.select_all())

    def copy_text(self, event=None):
        try:
            selected_text = self.entry_widget.selection_get()
            self.entry_widget.clipboard_clear()  # Очищаем буфер обмена
            self.entry_widget.clipboard_append(selected_text)  # Добавляем выбранный текст в буфер
        except tk.TclError:
            pass  # Ничего не выделено

    def cut_text(self, event=None):
        self.copy_text()
        self.delete_selection()

    def paste_text(self, event=None):
        try:
            clipboard_text = self.entry_widget.clipboard_get()  # Получаем текст из буфера обмена
            self.entry_widget.insert(tk.INSERT, clipboard_text)  # Вставляем текст
        except tk.TclError:
            pass  # Буфер обмена пуст или не содержит текст

        return "break"  # Останавливаем стандартное событие Ctrl+V

    def delete_selection(self, event=None):
        try:
            self.entry_widget.delete(tk.SEL_FIRST, tk.SEL_LAST)
        except tk.TclError:
            pass  # Ничего не выделено

    def select_all(self, event=None):
        self.entry_widget.select_range(0, tk.END)
        self.entry_widget.icursor(tk.END)
        return "break"  # Останавливаем стандартное событие Ctrl+A


