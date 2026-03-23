import tkinter as tk
from tkinter import messagebox
import sqlite3

# 🔹 Класс логина
class LoginDialog:
    def __init__(self, root, correct_password="1234"):
        self.success = False
        self.correct_password = correct_password

        self.win = tk.Toplevel(root)
        self.win.title("Доступ")
        self.win.geometry("300x140")
        self.win.resizable(False, False)

        # Модальное окно
        self.win.transient(root)
        self.win.grab_set()
        self.win.focus_force()

        tk.Label(self.win, text="Введите пароль:").pack(pady=10)
        self.entry = tk.Entry(self.win, show="*", width=25)
        self.entry.pack()
        self.entry.focus()

        tk.Button(self.win, text="Войти", command=self.check).pack(pady=10)
        self.entry.bind("<Return>", lambda e: self.check())

        # Ждём закрытия окна логина
        root.update_idletasks()
        root.wait_window(self.win)

    def check(self):
        if self.entry.get() == self.correct_password:
            self.success = True
            self.win.destroy()
        else:
            messagebox.showerror("Ошибка", "Неверный пароль")
            self.entry.delete(0, tk.END)