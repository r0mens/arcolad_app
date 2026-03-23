import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import filedialog

class ZoneManager:
    def __init__(self):
        self.zone_lock_status = [False] * 34  # Изначально все зоны разблокированы

    def toggle_zone_lock(self, index):
        # Переключаем состояние блокировки для зоны с заданным индексом
        self.zone_lock_status[index] = not self.zone_lock_status[index]

    def lock_all_zones(self):
        # Заблокировать все зоны
        self.zone_lock_status = [True] * 34

    def unlock_all_zones(self):
        # Разблокировать все зоны
        self.zone_lock_status = [False] * 34

    def select_all_zones(self):
        # Выбрать все зоны, которые не заблокированы
        self.unlock_all_zones()

    def select_group_zones(self):
        # Выбрать группу зон (допустим, первые 10 зон)
        self.unlock_all_zones()
        for i in range(10, 34):
            self.toggle_zone_lock(i)

    def select_one_zone(self):
        # Выбрать только одну зону (например, зону 1)
        self.unlock_all_zones()
        self.lock_all_zones()

