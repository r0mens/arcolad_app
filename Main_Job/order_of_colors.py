# -*- coding: utf-8 -*-
from tkinter import Toplevel, Listbox, Frame, Label, Entry, Button, Scrollbar, EXTENDED, messagebox
from tkinter import *
import os

class OrderOfColors:
    def __init__(self, master, entry_value):
        self.master = master
        self.entry_value = entry_value
        self.order_of_colors = Toplevel(master)
        self.order_of_colors.title("Порядок цветов")
        self.order_of_colors.iconbitmap('./image/rgb.ico')
        self.order_of_colors.geometry('270x180+200+100')
        self.order_of_colors.resizable(False, False)
        # Устанавливаем путь к папке order_of_colors
        self.folder_path = "./order_of_colors"
        if not os.path.exists(self.folder_path):
            os.makedirs(self.folder_path)

        self.box = Listbox(self.order_of_colors, selectmode=EXTENDED)
        self.box.grid(row=0, column=0, sticky="nsew")
        scroll = Scrollbar(self.order_of_colors, command=self.box.yview)
        scroll.grid(row=0, column=1, sticky="ns")
        self.box.config(yscrollcommand=scroll.set)

        f = Frame(self.order_of_colors)
        f.grid(row=0, column=2, padx=10, sticky="nsew")

        self.label = Label(self.order_of_colors, text=self.entry_value)
        self.label.grid(row=1, column=0, columnspan=3, sticky="ew")  # Используйте row=6 для Label

        self.entry = Entry(f)
        self.entry.grid(row=1, column=0, pady=5, sticky="s")
        
        Button(f, text="Добавить", command=self.add_item).grid(row=2, column=0, sticky="ew")
        Button(f, text="Удалить", command=self.del_list).grid(row=3, column=0, sticky="ew")
        Button(f, text="Изменить", command=self.update_item).grid(row=4, column=0, sticky="ew")
        Button(f, text="Сохранить", command=self.save_and_close).grid(row=5, column=0, sticky="ew")

        self.updated = True
        self.load_list()

        self.order_of_colors.protocol("WM_DELETE_WINDOW", self.close_window)
    
    def set_entry_value(self, value):
        self.entry_value = value

    def add_item(self):
        if self.box.curselection():
            index = self.box.curselection()[0]
            self.box.delete(index)
            self.box.insert(index, self.entry.get())
            self.entry.delete(0, END)
        else:
            self.box.insert(END, self.entry.get())
            self.entry.delete(0, END)

        self.updated = False

    def update_item(self):
        select = self.box.curselection()
        if select:
            index = select[0]
            selected_text = self.box.get(index)
            self.entry.delete(0, END)
            self.entry.insert(0, selected_text)
            self.updated = True

    def del_list(self):
        select = list(self.box.curselection())
        select.reverse()
        for i in select:
            self.box.delete(i)
        self.updated = True

    def save_and_close(self):
        self.save_list()
        self.order_of_colors.destroy()
        self.master.update()

    def save_list(self):
        filename = os.path.join(self.folder_path, self.entry_value + ".txt")  # Создаем путь к файлу
        with open(filename, 'w') as f:
            f.writelines("\n".join(self.box.get(0, END)))
        messagebox.showinfo("Сохранение", "Список успешно сохранен.")
       

    def load_list(self):
        filename = os.path.join(self.folder_path, self.entry_value + ".txt")  # Создаем путь к файлу
        try:
            with open(filename, 'r') as f:
                lines = f.read().splitlines()
                self.box.delete(0, END)
                for line in lines:
                    self.box.insert(END, line)
        except FileNotFoundError:
            pass
    

    def set_label_text(self, text):
        self.label.config(text=text)

    def close_window(self):
        self.order_of_colors.destroy()
