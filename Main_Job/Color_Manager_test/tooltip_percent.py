import tkinter as tk

class TooltipPercent:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tooltip = None

        # Привязываем обработчики событий
        self.widget.bind("<Button-1>", self.show_tooltip)
        self.widget.bind("<FocusOut>", self.hide_tooltip)

    def show_tooltip(self, event=None):
        if self.tooltip is not None:
            self.tooltip.destroy()  # Уничтожаем предыдущее окно подсказки, если оно существует
        x, y, _, _ = self.widget.bbox("insert")
        x += self.widget.winfo_rootx() + 30
        y += self.widget.winfo_rooty() + 10

        # Создание окна подсказки
        self.tooltip = tk.Toplevel(self.widget)
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.wm_geometry(f"+{x}+{y}")

        # Текст подсказки
        label = tk.Label(self.tooltip, text=self.text, background="#ffffe0", relief="solid", borderwidth=1)
        label.pack(ipadx=1)

    def hide_tooltip(self, event=None):
        if self.tooltip:
            self.tooltip.destroy()
            self.tooltip = None
