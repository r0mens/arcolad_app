# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk, ImageDraw, ImageFont, ImageOps
import qrcode
from reportlab.lib.pagesizes import A4, A5, A6, A7
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from openpyxl import Workbook
import tempfile
import os
import json
from datetime import datetime

# ---------------- CONFIG ----------------
FONT_PATH = r"G:\Gen_Yarlick\DejaVuSans-Bold.ttf"
LOGO_PATH = r"G:\Gen_Yarlick\ampg.ico"
HISTORY_FILE = "label_history.json"

QR_PREVIEW_SIZE = 100
QR_PDF_SIZE = 120   # чуть больше — лучше читается

PAGE_SIZES = {"A4": A4, "A5": A5, "A6": A6, "A7": A7}
DEFAULT_PAGE = A5
# ----------------------------------------


LANG = {
    "RU": {
        "Палет": "Палет",
        "Заказ": "Заказ",
        "Количество": "Количество",
        "Оператор": "Оператор",
        "Дата": "Дата",
        "PDF_СОХРАНЁН": "PDF сохранён",
    },
    "EN": {
        "Палет": "Pallet",
        "Заказ": "Order",
        "Количество": "Quantity",
        "Оператор": "Operator",
        "Дата": "Date",
        "PDF_СОХРАНЁН": "PDF saved",
    }
}


class LabelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Label Generator")

        self.lang = "RU"

        self.bg = "#1e1e1e"
        self.fg = "#ffffff"
        self.box = "#2b2b2b"
        self.accent = "#3d7cff"
        self.root.configure(bg=self.bg)

        self.preview_font = self.load_preview_font(18)
        self.pdf_font_name = self.register_pdf_font()

        self.history = self.load_history()

        self.manual_date = tk.BooleanVar(value=False)

        self.create_ui()
        self.refresh_history_list()
        self.update_preview()

    # ---------- Fonts ----------
    def load_preview_font(self, size):
        if os.path.exists(FONT_PATH):
            return ImageFont.truetype(FONT_PATH, size)
        return ImageFont.load_default()

    def register_pdf_font(self):
        if os.path.exists(FONT_PATH):
            pdfmetrics.registerFont(TTFont("CustomFont", FONT_PATH))
            return "CustomFont"
        return "Helvetica"

    # ---------- History ----------
    def load_history(self):
        if not os.path.exists(HISTORY_FILE):
            return []
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except:
            return []

    def save_history(self):
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    # ---------- UI ----------
    def create_ui(self):
        left = tk.Frame(self.root, bg=self.bg)
        left.grid(row=0, column=0, padx=10, pady=10)

        right = tk.Frame(self.root, bg=self.bg)
        right.grid(row=0, column=1, padx=10, pady=10)

        def add_row(label):
            tk.Label(left, text=label, bg=self.bg, fg=self.fg).grid(sticky="w")

        def add_entry():
            e = tk.Entry(left, bg=self.box, fg=self.fg, insertbackground=self.fg, width=40)
            e.grid(pady=2)
            e.bind("<KeyRelease>", lambda e: self.update_preview())
            return e

        add_row("Палет:")
        self.entry_pallet = add_entry()

        add_row("Заказ:")
        self.entry_order = add_entry()

        add_row("Количество:")
        self.entry_quantity = add_entry()

        add_row("Оператор:")
        self.entry_printer = add_entry()

        tk.Checkbutton(
            left, text="Ввод даты вручную", variable=self.manual_date,
            bg=self.bg, fg=self.fg, selectcolor=self.box,
            command=self.update_preview
        ).grid(sticky="w", pady=5)

        add_row("Дата (YYYY-MM-DD HH:MM):")
        self.entry_date = add_entry()
        self.entry_date.insert(0, datetime.now().strftime("%Y-%m-%d %H:%M"))

        ttk.Button(left, text="Создать PDF", command=self.generate_pdf).grid(pady=5)
        ttk.Button(left, text="Очистить историю", command=self.clear_history).grid(pady=2)
        ttk.Button(left, text="Экспорт истории в Excel", command=self.export_excel).grid(pady=2)

        self.lang_btn = ttk.Button(left, text="RU / EN", command=self.toggle_lang)
        self.lang_btn.grid(pady=5)

        # History
        tk.Label(left, text="История:", bg=self.bg, fg=self.fg).grid(sticky="w", pady=(10, 0))
        self.history_box = ttk.Combobox(left, width=38, state="readonly")
        self.history_box.grid()
        self.history_box.bind("<<ComboboxSelected>>", self.apply_history)

        # Preview
        self.preview_frame = tk.Frame(right, bg=self.box, width=420, height=280)
        self.preview_frame.pack()
        self.preview_frame.pack_propagate(False)

        self.preview_label = tk.Label(self.preview_frame, bg=self.box)
        self.preview_label.place(relx=0.5, rely=0.5, anchor="center")

    # ---------- Language ----------
    def toggle_lang(self):
        self.lang = "EN" if self.lang == "RU" else "RU"
        self.update_preview()

    # ---------- Preview ----------
    def get_date(self):
        if self.manual_date.get():
            return self.entry_date.get()
        return datetime.now().strftime("%Y-%m-%d %H:%M")

    def generate_preview_image(self):
        img = Image.new("RGB", (420, 280), "black")
        draw = ImageDraw.Draw(img)

        data = {
            "Палет": self.entry_pallet.get(),
            "Заказ": self.entry_order.get(),
            "Количество": self.entry_quantity.get(),
            "Оператор": self.entry_printer.get(),
            "Дата": self.get_date(),
        }

        y = 15
        for k, v in data.items():
            draw.text((16, y), f"{LANG[self.lang][k]}: {v}", font=self.preview_font, fill="white")
            y += 24

        qr_text = "\n".join([f"{LANG[self.lang][k]}: {v}" for k, v in data.items()])
        qr = qrcode.make(qr_text).resize((QR_PREVIEW_SIZE, QR_PREVIEW_SIZE))

        img.paste(qr, (420 - QR_PREVIEW_SIZE - 12, 12))
        return img

    def update_preview(self):
        img = self.generate_preview_image()
        self.tk_img = ImageTk.PhotoImage(img)
        self.preview_label.config(image=self.tk_img)

    # ---------- PDF ----------
    def generate_pdf(self):
        record = {
            "Палет": self.entry_pallet.get(),
            "Заказ": self.entry_order.get(),
            "Количество": self.entry_quantity.get(),
            "Оператор": self.entry_printer.get(),
            "Дата": self.get_date(),
        }

        qr_text = "\n".join([f"{LANG[self.lang][k]}: {v}" for k, v in record.items()])
        qr = qrcode.make(qr_text)

        tmp = os.path.join(tempfile.gettempdir(), "qr.png")
        qr.save(tmp)

        path = filedialog.asksaveasfilename(defaultextension=".pdf")
        if not path:
            return

        c = canvas.Canvas(path, pagesize=A5)
        y = 500
        c.setFont(self.pdf_font_name, 14)

        for k, v in record.items():
            c.drawString(40, y, f"{LANG[self.lang][k]}: {v}")
            y -= 30

        c.drawImage(tmp, 300, 350, 120, 120)
        c.showPage()
        c.save()
        os.remove(tmp)

        self.history.append(record)
        self.save_history()
        self.refresh_history_list()

        messagebox.showinfo("OK", LANG[self.lang]["PDF_СОХРАНЁН"])

    # ---------- History UI ----------
    def refresh_history_list(self):
        values = [
            f'{h["Дата"]} | {h["Заказ"]}'
            for h in self.history
        ]
        self.history_box["values"] = values

    def apply_history(self, event):
        h = self.history[self.history_box.current()]
        self.entry_pallet.delete(0, tk.END)
        self.entry_order.delete(0, tk.END)
        self.entry_quantity.delete(0, tk.END)
        self.entry_printer.delete(0, tk.END)
        self.entry_date.delete(0, tk.END)

        self.entry_pallet.insert(0, h["Палет"])
        self.entry_order.insert(0, h["Заказ"])
        self.entry_quantity.insert(0, h["Количество"])
        self.entry_printer.insert(0, h["Оператор"])
        self.entry_date.insert(0, h["Дата"])

        self.manual_date.set(True)
        self.update_preview()

    # ---------- Extra ----------
    def clear_history(self):
        if messagebox.askyesno("Очистка", "Удалить всю историю?"):
            self.history = []
            self.save_history()
            self.refresh_history_list()

    def export_excel(self):
        if not self.history:
            messagebox.showwarning("Пусто", "История пуста")
            return

        wb = Workbook()
        ws = wb.active
        ws.append(list(self.history[0].keys()))

        for h in self.history:
            ws.append(list(h.values()))

        path = filedialog.asksaveasfilename(defaultextension=".xlsx")
        if path:
            wb.save(path)


if __name__ == "__main__":
    root = tk.Tk()
    LabelApp(root)
    root.mainloop()
