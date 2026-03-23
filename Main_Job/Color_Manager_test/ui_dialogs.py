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

def ask_ok_cancel(parent, title, text):
    if not parent or not parent.winfo_exists():
        return False

    parent.attributes('-topmost', True)

    result = messagebox.askokcancel(
        title,
        text,
        parent=parent
    )

    parent.attributes('-topmost', False)
    return result
    #show_warning(self.win, "Выбор поля", "Сначала выберите поле базовой краски")