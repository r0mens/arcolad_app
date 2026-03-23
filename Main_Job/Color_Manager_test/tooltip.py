import tkinter as tk
from .logger_config import setup_logger

logger = setup_logger()

class Tooltip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text_source = text   # строка ИЛИ функция
        self.tooltip = None

        self.widget.bind("<Enter>", self.show_tooltip)
        self.widget.bind("<Leave>", self.hide_tooltip)

    def _get_text(self):
        if callable(self.text_source):
            return self.text_source()
        return self.text_source

    def show_tooltip(self, event=None):
        text = self._get_text()
        logger.info("text: %s", text)
        if not text:
            return

        if self.tooltip:
            self.tooltip.destroy()

        x = self.widget.winfo_pointerx() + 15
        y = self.widget.winfo_pointery() + 10

        self.tooltip = tk.Toplevel(self.widget)
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.wm_geometry(f"+{x}+{y}")

        label = tk.Label(
            self.tooltip,
            text=text,
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            justify="left",
            wraplength=300,
            font=("Segoe UI", 9)
        )
        label.pack(ipadx=4, ipady=2)

    
    def hide_tooltip(self, event=None):
        if self.tooltip:
            self.tooltip.destroy()
            self.tooltip = None
