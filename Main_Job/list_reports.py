import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter import simpledialog
import os
import shutil
import datetime
from tooltip import Tooltip

class ListReports:
    def __init__(self, parent_frame, arcolad_app):
        self.arcolad_app = arcolad_app
        self.sort_reverse = False  # направление сортировки

        self.copy_flash = tk.PhotoImage(file='./image/usb48.png')
        self.close_im = tk.PhotoImage(file='./image/close.png')
        self.rb_im_exel = tk.PhotoImage(file='./image/excel_2.png')
        self.rb_im_pdf = tk.PhotoImage(file='./image/pdf_2.png')

        self.f_list_reports = tk.LabelFrame(
            parent_frame,
            text="Отчёты заказов",
            bd=5,
            font=("Times", 13, "bold"),
            relief=tk.FLAT,
            labelanchor='n'
        )
        self.f_list_reports.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        # === Верхняя панель ===
        self.reports_f = tk.Frame(self.f_list_reports)
        self.reports_f.grid(row=0, column=0, padx=10, pady=5, sticky="nw")

        self.dir_selection = tk.StringVar(value='pdf')

        tk.Radiobutton(
            self.reports_f,
            image=self.rb_im_pdf,
            variable=self.dir_selection,
            value='pdf',
            command=self.load_reports
        ).grid(row=0, column=0, padx=5)

        tk.Radiobutton(
            self.reports_f,
            image=self.rb_im_exel,
            variable=self.dir_selection,
            value='excel',
            command=self.load_reports
        ).grid(row=1, column=0, padx=5)

        self.close_button = tk.Button(
            self.reports_f,
            image=self.close_im,
            command=self.close_reports
        )
        self.close_button.grid(row=0, column=1, padx=5)
        Tooltip(self.close_button, "Закрыть")

        self.copy_button = tk.Button(
            self.reports_f,
            image=self.copy_flash,
            command=self.copy_to_usb
        )
        self.copy_button.grid(row=1, column=1, padx=5)
        Tooltip(self.copy_button, "Копировать")

        # === Таблица ===
        self.table_frame = tk.Frame(self.f_list_reports)
        self.table_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        columns = ("num", "name", "date")

        self.tree = ttk.Treeview(
            self.table_frame,
            columns=columns,
            show="headings",
            selectmode="extended"
        )

        self.tree.heading("num", text="№")
        self.tree.heading("name", text="Имя файла")
        self.tree.heading("date", text="Дата изменения ⬍", command=self.sort_by_date)

        self.tree.column("num", width=50, anchor="center")
        self.tree.column("name", width=500, anchor="w")
        self.tree.column("date", width=180, anchor="center")

        self.tree.grid(row=0, column=0, sticky="nsew")
        self.tree.bind("<Double-1>", self.open_report)
        # === Контекстное меню ===
        self.context_menu = tk.Menu(self.tree, tearoff=0)
        self.context_menu.add_command(label="Удалить", command=self.delete_report)
        self.context_menu.add_command(label="Переименовать", command=self.rename_report)
        
        self.tree.bind("<Button-3>", self.show_context_menu)
        

        scrollbar = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.f_list_reports.grid_rowconfigure(1, weight=1)
        self.f_list_reports.grid_columnconfigure(0, weight=1)
        self.table_frame.grid_rowconfigure(0, weight=1)
        self.table_frame.grid_columnconfigure(0, weight=1)

        self.load_reports()

    # ==================================================

    def load_reports(self):
        self.tree.delete(*self.tree.get_children())

        directory = './PDF_Reports' if self.dir_selection.get() == 'pdf' else './Excel_Reports'
        if not os.path.isdir(directory):
            return

        self.reports_data = []

        for file in os.listdir(directory):
            if file.endswith(('.pdf', '.xls', '.xlsx')):
                path = os.path.join(directory, file)
                mtime = os.path.getmtime(path)
                self.reports_data.append((file, mtime))

        self.refresh_table()

    def refresh_table(self):
        self.tree.delete(*self.tree.get_children())

        for i, (name, mtime) in enumerate(self.reports_data, start=1):
            date_str = datetime.datetime.fromtimestamp(mtime).strftime("%d.%m.%Y %H:%M")
            self.tree.insert("", "end", values=(i, name, date_str))

    # ==================================================

    def sort_by_date(self):
        self.sort_reverse = not self.sort_reverse
        self.reports_data.sort(key=lambda x: x[1], reverse=self.sort_reverse)
        self.refresh_table()

    # ==================================================

    def open_report(self, event):
        selected = self.tree.selection()
        if not selected:
            return
    
        file_name = self.tree.item(selected[0], "values")[1]
        directory = './PDF_Reports' if self.dir_selection.get() == 'pdf' else './Excel_Reports'
        path = os.path.join(directory, file_name)
    
        try:
            os.startfile(path)
    
        except OSError as e:
            # WinError 1223 — пользователь отменил действие (НЕ ошибка)
            if e.winerror == 1223:
                return
    
            messagebox.showerror(
                "Ошибка открытия файла",
                f"Не удалось открыть файл:\n{file_name}\n\n{e}"
            )
    

    # ===============Метод показа контекстного меню
    def show_context_menu(self, event):
        item = self.tree.identify_row(event.y)
        if item:
            self.tree.selection_set(item)
            self.context_menu.tk_popup(event.x_root, event.y_root)
    
    # =======================Удаление файла
    def delete_report(self):
        selected = self.tree.selection()
        if not selected:
            return
    
        file_name = self.tree.item(selected[0], "values")[1]
        directory = './PDF_Reports' if self.dir_selection.get() == 'pdf' else './Excel_Reports'
        path = os.path.join(directory, file_name)
    
        if not messagebox.askyesno(
            "Удаление",
            f"Удалить файл:\n{file_name}?"
        ):
            return
    
        try:
            os.remove(path)
            self.load_reports()
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))

    # ================Переименование файла
    def rename_report(self):
        selected = self.tree.selection()
        if not selected:
            return
    
        old_name = self.tree.item(selected[0], "values")[1]
        directory = './PDF_Reports' if self.dir_selection.get() == 'pdf' else './Excel_Reports'
    
        ext = os.path.splitext(old_name)[1]
    
        new_name = tk.simpledialog.askstring(
            "Переименование",
            "Введите новое имя файла:",
            initialvalue=os.path.splitext(old_name)[0]
        )
    
        if not new_name:
            return
    
        new_name += ext
    
        old_path = os.path.join(directory, old_name)
        new_path = os.path.join(directory, new_name)
    
        if os.path.exists(new_path):
            messagebox.showerror("Ошибка", "Файл с таким именем уже существует")
            return
    
        try:
            os.rename(old_path, new_path)
            self.load_reports()
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
    

    # ================
    def copy_to_usb(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Копирование", "Файлы не выбраны")
            return

        dest = filedialog.askdirectory()
        if not dest:
            return

        directory = './PDF_Reports' if self.dir_selection.get() == 'pdf' else './Excel_Reports'

        for item in selected:
            file_name = self.tree.item(item, "values")[1]
            shutil.copy(os.path.join(directory, file_name), dest)

        messagebox.showinfo("Готово", "Файлы скопированы")

    # ==================================================

    def close_reports(self):
        self.f_list_reports.grid_forget()
        self.arcolad_app.list_jobs_button.config(state=tk.NORMAL)
        self.arcolad_app.list_reports_created = False
