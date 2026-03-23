import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from zone_manager import ZoneManager  # Импортируем класс ZoneManager из файла zonemanager.py

class PercentageAdjustmentApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Регулировка процентов")
        # Разворачиваем окно на полный экран
        self.master.wm_attributes('-fullscreen', 'false')
        # Обновляем геометрию окна (если нужно)
        self.master.geometry("{0}x{1}+0+0".format(self.master.winfo_screenwidth(), self.master.winfo_screenheight()))

        self.master.resizable(True, True)
        self.selected_row = 0  # Добавляем selected_row как атрибут класса и инициализируем его значением 0
        self.all_zones_img = PhotoImage(file="./image/all_zones.png")
        self.group_zones_img = PhotoImage(file="./image/group.png")
        self.one_zone_img = PhotoImage(file="./image/one_zone.png")
        self.off_on_zone_img = PhotoImage(file="./image/off_on_zone.png")
        self.big_plus_img = PhotoImage(file="./image/plus_big.png")
        self.big_plus_imgz = PhotoImage(file="./image/plus_big_22.png")
        self.big_minus_img = PhotoImage(file="./image/minus_big.png")
        self.big_minus_imgz = PhotoImage(file="./image/minus_big_22.png")
        
         # Создаем экземпляр класса ZoneManager
        self.zone_manager = ZoneManager()
        self.create_widgets()

    def create_widgets(self):
        self.text_widget = tk.Text(self.master, wrap="word", width=160, height=19, font=("Helvetica", 10))
        self.text_widget.grid(row=0, column=0, stick="ne")

        self.units_buttons_frame = tk.Frame(self.master, bg='light blue', width=6)
        self.units_buttons_frame.grid(row=0, column=0,  padx=2, pady=5, stick="nw")
        self.selected_number = tk.IntVar(value=1)
        #print(self.selected_number)
        self.spin_label = tk.Label(self.units_buttons_frame, textvariable=self.selected_number, font=("Helvetica", 45, "bold"), fg="black")
        self.spin_label.grid(row=0, column=0, padx=5, pady=5)
        
        self.spinbox = ttk.Spinbox(self.units_buttons_frame, from_=1, to=5, textvariable=self.selected_number, width=1, command=self.change)
        self.spinbox.grid(row=1, column=0, padx=5, pady=5)

        self.label_colors = tk.Label(self.units_buttons_frame, width=12, text="Color", fg="black")
        self.label_colors.grid(row=2, column=0, padx=3, pady=5)
        self.edit_buttons_frame = tk.Frame(self.master, bg='#9CD2B1')
        self.edit_buttons_frame.grid(row=1, column=0, padx=5, pady=2, stick="w")
        
        self.big_button_f = tk.Frame(self.master, bg='orange')
        self.big_button_f.grid(row=1, column=1, padx=5, pady=3, stick="sw")

        self.plus_button_big = tk.Button(self.big_button_f, image=self.big_plus_img)
        self.plus_button_big.grid(row=0, column=0, padx=5, pady=3, stick=tk.S)

        self.minus_button_big = tk.Button(self.big_button_f, image=self.big_minus_img)
        self.minus_button_big.grid(row=1, column=0, padx=5, pady=3, stick=tk.N)

        self.selected_zones = StringVar(value="Краска")  # по умолчанию будет выбран элемент с value="Краска"
        self.button_group_f = tk.Frame(self.master, bg='light green')#text="Управление красочными зонами", font=("Helvetica", 10, "bold"), fg='red', relief="solid", labelanchor='nw'
        self.button_group_f.grid(row=2, column=0, padx=5, pady=5, stick="nw")

        self.header = ttk.Label(self.button_group_f, width=15, textvariable=self.selected_zones)
        self.header.grid(row=0, column=0, padx=25, pady=2)

        self.all_buttons = ttk.Radiobutton(self.button_group_f, value="Все зоны", variable=self.selected_zones, image=self.all_zones_img)
        self.all_buttons.grid(row=0, column=1, padx=15, pady=2)

        self.group_buttons = ttk.Radiobutton(self.button_group_f, value="Группа зон", variable=self.selected_zones, image=self.group_zones_img)
        self.group_buttons.grid(row=0, column=2, padx=15, pady=2)

        self.one_button = ttk.Radiobutton(self.button_group_f, value="Одна зона", variable=self.selected_zones, image=self.one_zone_img)
        self.one_button.grid(row=0, column=3, padx=15, pady=2)
        
        self.close_button = ttk.Radiobutton(self.button_group_f, value="Вкл/Выкл зон", variable=self.selected_zones, image=self.off_on_zone_img, command=self.toggle_zones_lock)
        self.close_button.grid(row=0, column=4, padx=15, pady=2)

        

        self.labels = []
        self.labels_percents = []
        self.progress_bars = []
        self.plus_buttons = []
        self.minus_buttons = []

        for i in range(34):
            label = tk.Label(self.edit_buttons_frame, text=f"{i+1}", font=("Times", 12, "bold"))
            label.grid(row=0, column=i, padx=5, pady=5)
            self.labels.append(label)
            #print(f"Количество зон ({self.labels.append(label)} .шт)")

            label_percent = tk.Label(self.edit_buttons_frame, text="", width=3, fg="red")
            label_percent.grid(row=1, column=i, padx=5, pady=5)
            self.labels_percents.append(label_percent)

            progress_bar = ttk.Progressbar(self.edit_buttons_frame, orient="vertical", length=100, mode="determinate", style="Red.Vertical.TProgressbar")
            progress_bar.grid(row=2, column=i, padx=5, pady=5)
            self.progress_bars.append(progress_bar)

            plus_button = tk.Button(self.edit_buttons_frame, image=self.big_plus_imgz)
            plus_button.grid(row=3, column=i, padx=5, pady=5)
            self.plus_buttons.append(plus_button)
            plus_button.bind("<ButtonPress>", lambda event, index=i, direction=1: self.on_button_press(event, index, direction))
            plus_button.bind("<ButtonRelease>", self.on_button_release)

            minus_button = tk.Button(self.edit_buttons_frame, image=self.big_minus_imgz)
            minus_button.grid(row=4, column=i, padx=5, pady=5)
            self.minus_buttons.append(minus_button)
            minus_button.bind("<ButtonPress>", lambda event, index=i, direction=-1: self.on_button_press(event, index, direction))
            minus_button.bind("<ButtonRelease>", self.on_button_release)
        
        menu_bar = tk.Menu(self.master)
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Открыть", command=self.open_file)
        file_menu.add_command(label="Сохранить", command=self.save_changes)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.master.quit)
        menu_bar.add_cascade(label="Файл", menu=file_menu)

        self.master.config(menu=menu_bar)
        
        self.delay = 80  # Задержка перед повторным изменением значения (в миллисекундах)
        self.repeat_interval = 100  # Интервал между повторными изменениями (в миллисекундах)
        self.timer_id = None

    
    def open_file(self):
        selected_file = filedialog.askopenfilename(filetypes=[("COL files", "*.COL")])
        # Проверяем, был ли выбран файл
        if selected_file:
            with open(selected_file, "r") as file:
                content = [line.strip() for line in file.readlines()]  # Удаляем символы новой строки
                self.text_widget.delete("1.0", "end")
                self.text_widget.insert("1.0", '\n'.join(content))  # Объединяем строки снова в одну с помощью '\n'
                self.file_content = content  # Сохраняем содержимое файла в атрибуте self.file_content
                self.change()
    def save_changes(self):
            selected_file = filedialog.asksaveasfilename(defaultextension=".COL", filetypes=[("COL files", "*.COL")])
            if selected_file:
                new_content = self.text_widget.get("1.0", "end")
                with open(selected_file, "w") as file:
                    file.write(new_content)

    def change(self):
        selected_row = self.selected_number.get()  # Получаем номер выбранной строки
        print(f"selected_row: {selected_row}")
        
        # Определяем начальный и конечный индексы для чтения строк из self.file_content
        start_index_content = 14
        end_index_content = 19
        
        start_index = (selected_row - 1) * 5  # Начальный индекс для lines_to_process
        end_index = start_index + 5            # Конечный индекс для lines_to_process
        
        # Получаем нужные строки из self.file_content
        lines_to_process = self.file_content[start_index_content:end_index_content]
        #print(f"lines_to_process: {lines_to_process}")
        
        # Выбираем соответствующее подмножество строк из lines_to_process
        selected_lines = lines_to_process[selected_row - 1::5]
        #print(f"selected_lines: {selected_lines}")
        
        # Вызываем функцию обновления полос прогресса и меток
        for line in selected_lines:
            self.update_progress_bars(line)
            self.update_text(line)
    
    
    def update_progress_bars(self, line):
        line = line.strip()
        #print(f"line:{line}")
        if line.startswith("FW"):
            parts = line.split()
            zone_index = int(parts[0][2:])  # Извлекаем индекс зоны из FWX
            #print(f"zone_index:{zone_index}")
            
            # Пропускаем первые 2 числа и начинаем обработку данных
            data = parts[3:][:34]
            # Обновляем метки и полосы прогресса на основе данных
            if 0 <= zone_index < len(self.labels_percents):
                if len(data) == 34:
                    for j, value in enumerate(data):
                        value = int(value)
                        label_index = j  # Индекс метки начинается с 0
                        label = self.labels_percents[label_index]
                        progress_bar = self.progress_bars[label_index]
                        label.configure(text=f"{value}")
                        progress_bar.configure(value=value)
    
    
    
    
    def update_text(self, line):
        line_update = line.strip()
        print(f"line_update: {line_update}")
        if line.startswith("FW"):
            parts_update = line.split()
            print(f"parts_update: {parts_update}")
            # Пропускаем первые 2 числа и начинаем обработку данных
            data_update = parts_update[3:][:34]
            print(f"data_update: {data_update}")
            # Вызываем метод update_text_widget для обновления текстового виджета
            #self.update_text_widget(data_update)
         
               
    
    
    
    def on_button_press(self, event, index, direction):
        self.timer_id = self.master.after(self.delay, self.timer_tick, index, direction)

    def on_button_release(self, event):
        if self.timer_id:
            self.master.after_cancel(self.timer_id)
            self.timer_id = None

    def timer_tick(self, index, direction):
        current_value = int(self.progress_bars[index]['value'])
        new_value = max(-1, min(100, current_value + direction))  # Ограничиваем значение в диапазоне [0, 100]
        self.progress_bars[index].configure(value=new_value)
        self.labels_percents[index].configure(text=f"{new_value}")  # Обновляем текст метки с процентами
        #self.update_text_widget(new_value)  # Обновляем текст в виджете Text
        self.timer_id = self.master.after(self.repeat_interval, self.timer_tick, index, direction)



#    def timer_tick(self, index, direction, data_update):
#        current_value = int(data_update[index])  # Получаем текущее значение из data_update
#        new_value = max(-1, min(100, current_value + direction))  # Вычисляем новое значение
#        data_update[index] = str(new_value)  # Обновляем значение в data_update
#        self.progress_bars[index].configure(value=new_value)  # Обновляем полосу прогресса
#        self.labels_percents[index].configure(text=f"{new_value}")  # Обновляем текст метки
#        self.update_text_widget(data_update, index)  # Обновляем текст в виджете Text

    def update_text_widget(self, data_update, index):
#        
        pass
#


    # Добавляем обработчики событий для кнопок блокировки/разблокировки каждой зоны
        for i in range(34):
            self.plus_buttons[i].configure(command=lambda idx=i: self.toggle_zone_lock(idx))
            self.minus_buttons[i].configure(command=lambda idx=i: self.toggle_zone_lock(idx))

        # Вызываем метод toggle_zones_lock для начальной настройки состояния зон
        self.toggle_zones_lock()

    def toggle_zones_lock(self):

        selected_zone = self.selected_zones.get()
        if selected_zone == "Вкл/Выкл зон":
            # Если выбрано "Вкл/Выкл зон", блокируем или разблокируем каждую зону в зависимости от состояния
            for i in range(len(self.zone_manager.zone_lock_status)):
                if self.zone_manager.zone_lock_status[i]:
                    self.zone_manager.toggle_zone_lock(i)  # Заблокировать зону
        else:
            # Если выбрано другое значение, разблокируем все зоны
            for i, data in enumerate(self.file_content):
                self.update_progress_bars(data)
       

def main():
    root = tk.Tk()
    style = ttk.Style()
    style.theme_use('default')
    style.configure("Red.Vertical.TProgressbar", foreground='red', background='red')
      # Make the window initially fullscreen
    root.state('zoomed')
    root.attributes('-fullscreen', False)
    root.attributes('-toolwindow', False)
    app = PercentageAdjustmentApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
