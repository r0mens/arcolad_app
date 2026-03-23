import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import re
import matplotlib.pyplot as plt
import numpy as np


class PPFParser:

    def __init__(self, filename):

        with open(filename, "rb") as f:
            self.data = f.read()

        self.text = self.data.decode(errors="ignore")

        self.width = self.get_int("/CIP3PreviewImageWidth")
        self.height = self.get_int("/CIP3PreviewImageHeight")

        self.colors = self.get_colors()

        self.previews = self.extract_previews()

        self.zones = self.extract_zones()

    def get_int(self, key):

        m = re.search(key + r"\s+(\d+)", self.text)

        if m:
            return int(m.group(1))

        return 0

    def get_colors(self):

        m = re.search(r'/CIP3AdmSeparationNames\s*\[(.*?)\]', self.text)

        if not m:
            return []

        return re.findall(r'\((.*?)\)', m.group(1))

    def extract_previews(self):

        previews = []

        pattern = re.compile(
            b'CIP3BeginSeparation.*?CIP3PreviewImage.*?\n',
            re.S
        )

        matches = list(pattern.finditer(self.data))

        size = self.width * self.height

        for m in matches:

            start = m.end()

            img_data = self.data[start:start + size]

            if len(img_data) != size:
                continue

            img = Image.frombytes("L", (self.width, self.height), img_data)

            previews.append(img)

        return previews

    # В PPFParser

    def extract_zones(self):
        """
        Возвращает список зон для каждой сепарации.
        zones_list[i] = список зон для i-й краски
        """
        zones_list = []
    
        # ищем все блоки сепараций
        sep_blocks = re.findall(b'CIP3BeginSeparation.*?CIP3EndSeparation', self.data, re.S)
    
        for block in sep_blocks:
            text_block = block.decode(errors="ignore")
            zones = re.findall(r'/CIP3InkZoneData\s*\[(.*?)\]', text_block)
            if zones:
                values = [float(v) for v in zones[0].split()]
                zones_list.append(values)
            else:
                zones_list.append([])  # если зон нет
        return zones_list
    def extract_separations(self):
        """
        Возвращает список сепараций:
        separations[i] = {
            'name': имя краски,
            'preview': PIL.Image,
            'zones': [список зон]
        }
        """
        separations = []
    
        sep_blocks = re.findall(b'CIP3BeginSeparation(.*?)CIP3EndSeparation', self.data, re.S)
    
        for block in sep_blocks:
            text_block = block.decode(errors="ignore")
    
            # Имя сепарации
            m = re.search(r'/CIP3SeparationName\s*\((.*?)\)', text_block)
            name = m.group(1) if m else "Unknown"
    
            # Preview
            preview = None
            preview_match = re.search(r'CIP3BeginPreviewImage(.*?)CIP3EndPreviewImage', text_block, re.S)
            if preview_match:
                preview_data = preview_match.group(1)
                # Берем бинарные данные после первой новой строки
                binary_data = preview_data.split('\n', 1)[-1].encode('latin1')
                try:
                    preview = Image.frombytes("L", (self.width, self.height), binary_data)
                except:
                    preview = None
    
            # Зоны
            zones = []
            zone_match = re.search(r'/CIP3InkZoneData\s*\[(.*?)\]', text_block)
            if zone_match:
                zones = [float(v) for v in zone_match.group(1).split()]
    
            separations.append({'name': name, 'preview': preview, 'zones': zones})
    
        return separations

class Viewer:

    def __init__(self, root):

        self.root = root
        self.root.title("PPF InkZone Viewer")

        toolbar = tk.Frame(root)
        toolbar.pack()

        tk.Button(toolbar, text="Открыть PPF", command=self.open_file).pack(side=tk.LEFT)

        tk.Button(toolbar, text="Показать зоны", command=self.show_zones).pack(side=tk.LEFT)

        container = tk.Frame(root)
        container.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(container)

        scrollbar = tk.Scrollbar(container, orient="vertical", command=self.canvas.yview)

        self.frame = tk.Frame(self.canvas)

        self.frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.create_window((0, 0), window=self.frame, anchor="nw")

        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar.pack(side="right", fill="y")

        self.parser = None

        self.check_vars = []

    def open_file(self):

        file = filedialog.askopenfilename(filetypes=[("PPF files", "*.ppf")])

        if not file:
            return

        self.parser = PPFParser(file)

        self.show_previews()

    def show_previews(self):

        for w in self.frame.winfo_children():
            w.destroy()

        self.check_vars.clear()

        for i, img in enumerate(self.parser.previews):

            row = tk.Frame(self.frame)
            row.pack(pady=10)

            color_name = f"Color {i+1}"

            if i < len(self.parser.colors):
                color_name = self.parser.colors[i]

            var = tk.BooleanVar()

            chk = tk.Checkbutton(row, text=color_name, variable=var)

            chk.pack()

            self.check_vars.append(var)

            preview = img.resize((400, 280))

            photo = ImageTk.PhotoImage(preview)

            label = tk.Label(row, image=photo)
            label.image = photo
            label.pack()

    # В Viewer.show_zones()

    def show_zones(self):
        if not self.parser:
            return
    
        # собираем зоны только отмеченных чекбоксов
        for i, var in enumerate(self.check_vars):
            if var.get():  # если чекбокс выбран
                if i < len(self.parser.zones):
                    zones = self.parser.zones[i]
                    if zones:
                        plt.figure()
                        plt.plot(zones, marker='o')
                        plt.title(f"Ink Zones - {self.parser.colors[i] if i < len(self.parser.colors) else 'Color'}")
                        plt.xlabel("Zone")
                        plt.ylabel("Ink")
                        plt.show()


root = tk.Tk()

Viewer(root)

root.mainloop()