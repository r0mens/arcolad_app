import tkinter as tk
import logging


class InkDropdown:

    def __init__(self, parent, db_handler):
        self.parent = parent        # ColorManager.win
        self.db_handler = db_handler
        self.window = None
        self.listbox = None

    def show(self, entry):
        self.hide()

        inks = self.db_handler.get_all_inks_as_strings()
        if not inks:
            print(" Нет красок в БД")
            return

        # координаты entry
        entry.update_idletasks()
        x = entry.winfo_rootx()
        y = entry.winfo_rooty() + entry.winfo_height()

        self.window = tk.Toplevel(self.parent)
        self.window.overrideredirect(True)

        # 🔥 ВАЖНО
        self.window.transient(self.parent)
        self.window.attributes('-topmost', True)

        self.window.geometry(f"520x240+{x}+{y}")

        self.listbox = tk.Listbox(
            self.window,
            font=("Segoe UI", 9),
            activestyle="dotbox"
        )
        self.listbox.pack(fill="both", expand=True)

        for ink in inks:
            self.listbox.insert(tk.END, ink)

        # 🔥 ФОКУС И ПОДНЯТИЕ
        self.window.lift()
        self.window.focus_force()

        # события
        self.listbox.bind("<Double-1>", lambda e: self._select(entry))
        self.listbox.bind("<Return>", lambda e: self._select(entry))
        self.listbox.bind("<Escape>", lambda e: self.hide())

        # скрытие при клике вне списка
        self.window.bind("<FocusOut>", lambda e: self.hide())

    def hide(self):
        if self.window:
            self.window.destroy()
            self.window = None

    def _select(self, entry):
        sel = self.listbox.curselection()
        if not sel:
            return

        value = self.listbox.get(sel[0])
        entry.delete(0, tk.END)
        entry.insert(0, value)
        self.hide()