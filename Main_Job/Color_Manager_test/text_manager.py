# -*- coding: utf-8 -*-
import tkinter as tk

class TextManager:
    def __init__(self, text_widget):
        self.text_widget = text_widget
        self.create_widgets()

    def create_widgets(self):
        # Создаем контекстное меню
        context_menu = tk.Menu(self.text_widget, tearoff=0)
        context_menu.add_command(label="Копировать", command=self.copy_text)
        context_menu.add_command(label="Вырезать", command=self.cut_text)
        context_menu.add_command(label="Вставить", command=lambda: self.paste_text(event=None))  # Унифицированная функция
        context_menu.add_command(label="Удалить", command=self.delete_selection)
        context_menu.add_separator()
        context_menu.add_command(label="Выбрать все", command=self.select_all)

        # Привязываем контекстное меню к правой кнопке мыши
        self.text_widget.bind("<Button-3>", lambda event: context_menu.post(event.x_root, event.y_root))
        
        # Переопределяем Ctrl+V для предотвращения двойной вставки
        self.text_widget.bind("<Control-v>", self.paste_text)

        # Другие бинды для комбинаций клавиш (только для text_widget)
        self.text_widget.bind("<Control-c>", lambda event: self.copy_text())
        self.text_widget.bind("<Control-x>", lambda event: self.cut_text())
        self.text_widget.bind("<Delete>", lambda event: self.delete_selection())
        self.text_widget.bind("<Control-a>", lambda event: self.select_all())

    def copy_text(self):
        try:
            selected_text = self.text_widget.get(tk.SEL_FIRST, tk.SEL_LAST)
            if selected_text:
                self.text_widget.clipboard_clear()  # Очищаем буфер обмена
                self.text_widget.clipboard_append(selected_text)  # Добавляем выбранный текст в буфер
        except tk.TclError:
            pass  # Ничего не выделено

    def cut_text(self):
        self.copy_text()
        self.delete_selection()

    def paste_text(self, event=None):
        try:
            clipboard_text = self.text_widget.clipboard_get()  # Получаем текст из буфера обмена
            self.text_widget.insert(tk.INSERT, clipboard_text)  # Вставляем текст
            self.text_widget.see(tk.INSERT)  # Перемещаем видимую область к вставленному тексту
        except tk.TclError:
            pass  # Буфер обмена пуст или не содержит текст

        # Останавливаем стандартное событие Ctrl+V
        if event:
            return "break"

    def delete_selection(self):
        try:
            self.text_widget.delete(tk.SEL_FIRST, tk.SEL_LAST)
        except tk.TclError:
            pass  # Ничего не выделено

    def select_all(self):
        self.text_widget.tag_add(tk.SEL, "1.0", tk.END)
        self.text_widget.mark_set(tk.INSERT, "1.0")
        self.text_widget.see(tk.INSERT)
