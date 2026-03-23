from tkinter import messagebox

def show_error(parent, title, text):
    parent.attributes('-topmost', True)
    messagebox.showerror(title, text, parent=parent)
    parent.attributes('-topmost', False)


def show_info(parent, title, text):
    parent.attributes('-topmost', True)
    messagebox.showinfo(title, text, parent=parent)
    parent.attributes('-topmost', False)


def show_warning(parent, title, text):
    parent.attributes('-topmost', True)
    messagebox.showwarning(title, text, parent=parent)
    parent.attributes('-topmost', False)

    #from .ui_dialogs import show_error, show_info, show_warning
    #show_warning(self.win, "Выбор поля", "Сначала выберите поле базовой краски")