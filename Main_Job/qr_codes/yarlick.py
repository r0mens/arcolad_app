import tkinter as tk
from tkinter import filedialog
from reportlab.lib.pagesizes import A5
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
import qrcode
import json
import os

class LabelGeneratorApp:
    HISTORY_FILE = "label_history.json"

    def __init__(self, root):
        self.root = root
        self.root.title("Генератор ярлыков")

        pdfmetrics.registerFont(TTFont("DejaVu", "DejaVuSans.ttf"))

        tk.Label(root, text="Название заказа:").pack()
        self.entry_order = tk.Entry(root)
        self.entry_order.pack()

        tk.Label(root, text="Номер палета:").pack()
        self.entry_pallet = tk.Entry(root)
        self.entry_pallet.pack()

        tk.Label(root, text="Количество:").pack()
        self.entry_quantity = tk.Entry(root)
        self.entry_quantity.pack()

        tk.Label(root, text="Оператор:").pack()
        self.entry_printer = tk.Entry(root)
        self.entry_printer.pack()

        tk.Button(root, text="Создать ярлык", command=self.generate_label).pack()
        tk.Button(root, text="Очистить поля", command=self.clear_fields).pack()
        tk.Button(root, text="Автозаполнить", command=self.autofill_last).pack()

        self.status_label = tk.Label(root, text="")
        self.status_label.pack()

    def generate_label(self):
        date = datetime.now().strftime("%Y-%m-%d %H:%M")
        order_name = self.entry_order.get()
        pallet_number = self.entry_pallet.get()
        quantity = self.entry_quantity.get()
        printed_by = self.entry_printer.get()

        if not (order_name and pallet_number and quantity and printed_by):
            self.status_label.config(text="Заполните все поля!", fg="red")
            return

        qr_data = (f"Дата: {date}\n"
                   f"Заказ(название): {order_name}\n"
                   f"Палет номер: {pallet_number}\n"
                   f"Кол-во: {quantity}\n"
                   f"Оператор: {printed_by}")

        qr = qrcode.make(qr_data)
        qr_path = "qr_code.png"
        qr.save(qr_path)

        file_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[["PDF Files", "*.pdf"]])
        if not file_path:
            return

        c = canvas.Canvas(file_path, pagesize=A5)
        width, height = A5
        margin_top = 300

        c.setFont("DejaVu", 16)
        c.drawString(40, height - margin_top - 50, f"Дата: {date}")
        c.drawString(40, height - margin_top - 80, f"Заказ(название): {order_name}")
        c.drawString(40, height - margin_top - 110, f"Кол-во: {quantity}")
        c.drawString(40, height - margin_top - 140, f"Оператор: {printed_by}")

        c.setFont("DejaVu", 14)
        c.drawString(40, height - margin_top - 170, f"Палет номер: {pallet_number}")

        qr_size = 100
        c.drawInlineImage(qr_path, width - qr_size - 20, height - qr_size - 20, qr_size, qr_size)

        c.showPage()
        c.save()

        self.save_last_inputs(order_name, pallet_number, quantity, printed_by)
        self.status_label.config(text=f"Ярлык сохранен: {file_path}", fg="green")

    def clear_fields(self):
        self.entry_order.delete(0, tk.END)
        self.entry_pallet.delete(0, tk.END)
        self.entry_quantity.delete(0, tk.END)
        self.entry_printer.delete(0, tk.END)
        self.status_label.config(text="")

    def save_last_inputs(self, order, pallet, quantity, printer):
        data = {
            "order": order,
            "pallet": pallet,
            "quantity": quantity,
            "printer": printer
        }
        with open(self.HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def autofill_last(self):
        if os.path.exists(self.HISTORY_FILE):
            with open(self.HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.entry_order.delete(0, tk.END)
                self.entry_order.insert(0, data.get("order", ""))
                self.entry_pallet.delete(0, tk.END)
                self.entry_pallet.insert(0, data.get("pallet", ""))
                self.entry_quantity.delete(0, tk.END)
                self.entry_quantity.insert(0, data.get("quantity", ""))
                self.entry_printer.delete(0, tk.END)
                self.entry_printer.insert(0, data.get("printer", ""))
                self.status_label.config(text="Данные автозаполнены", fg="blue")
        else:
            self.status_label.config(text="История не найдена", fg="red")

if __name__ == "__main__":
    root = tk.Tk()
    app = LabelGeneratorApp(root)
    root.mainloop()
