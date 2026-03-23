import tkinter as tk
from tkinter import ttk, messagebox
import serial
import serial.tools.list_ports
from .logger_config import setup_logger
from .ui_dialogs import show_error, show_info, show_warning, ask_ok_cancel
logger = setup_logger()


class SerialConnection:
    def __init__(self):
        self.serial_conn = None

    def connect_serial(self, port, baudrate, bytesize, parity, stopbits):
        try:
            self.serial_conn = serial.Serial(port, baudrate, bytesize=bytesize, parity=parity, stopbits=stopbits, timeout=0.3)
            logger.info(f"Connected to port {port} with baudrate {baudrate}, {bytesize} data bits, {parity} parity, and {stopbits} stop bits")
            return True
        except serial.SerialException as e:
            logger.info(f"Failed to connect to port {port}: {e}")
            return False

    def disconnect_serial(self):
        if self.serial_conn is not None:
            self.serial_conn.close()
            self.serial_conn = None
            logger.info("Disconnected from serial port")

class SerialSettingsWindow:
    def __init__(self, root, serial_connection):
        self.root = root
        self.serial_connection = serial_connection
        self.settings_window = tk.Toplevel(root)
        self.settings_window.title("Настройки COM-порта")
        self.settings_window.iconbitmap('./image/Settings.ico')
        self.settings_window.transient(root)
        self.settings_window.lift()
        self.settings_window.focus_set()
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.settings_window, text="Порт").grid(row=0, column=0)
        tk.Label(self.settings_window, text="Скорость (baudrate)").grid(row=1, column=0)
        tk.Label(self.settings_window, text="Биты данных (bytesize)").grid(row=2, column=0)
        tk.Label(self.settings_window, text="Паритет (parity)").grid(row=3, column=0)
        tk.Label(self.settings_window, text="Стоп-биты (stopbits)").grid(row=4, column=0)

        self.port_var = tk.StringVar()
        self.baudrate_var = tk.IntVar(value=1200)
        self.bytesize_var = tk.IntVar(value=serial.SEVENBITS)
        self.parity_var = tk.StringVar(value=serial.PARITY_ODD)
        self.stopbits_var = tk.DoubleVar(value=serial.STOPBITS_ONE)

        self.update_ports()  # Обновляем список портов

        self.port_menu = ttk.Combobox(self.settings_window, textvariable=self.port_var, values=self.available_ports)
        self.port_menu.grid(row=0, column=1)

        baudrates = [300, 600, 1200, 2400, 4800, 9600, 14400, 19200, 38400, 57600, 115200]
        self.baudrate_menu = ttk.Combobox(self.settings_window, textvariable=self.baudrate_var, values=baudrates)
        self.baudrate_menu.grid(row=1, column=1)

        bytesizes = [serial.FIVEBITS, serial.SIXBITS, serial.SEVENBITS, serial.EIGHTBITS]
        self.bytesize_menu = ttk.Combobox(self.settings_window, textvariable=self.bytesize_var, values=bytesizes)
        self.bytesize_menu.grid(row=2, column=1)

        parities = [serial.PARITY_NONE, serial.PARITY_EVEN, serial.PARITY_ODD, serial.PARITY_MARK, serial.PARITY_SPACE]
        self.parity_menu = ttk.Combobox(self.settings_window, textvariable=self.parity_var, values=parities)
        self.parity_menu.grid(row=3, column=1)

        stopbits = [serial.STOPBITS_ONE, serial.STOPBITS_ONE_POINT_FIVE, serial.STOPBITS_TWO]
        self.stopbits_menu = ttk.Combobox(self.settings_window, textvariable=self.stopbits_var, values=stopbits)
        self.stopbits_menu.grid(row=4, column=1)

        self.connect_button = tk.Button(self.settings_window, text="Подключиться", command=self.connect)
        self.connect_button.grid(row=5, column=0, padx=5, pady=10)
        self.disconnect_button = tk.Button(self.settings_window, text="Отключиться", command=self.serial_connection.disconnect_serial)
        self.disconnect_button.grid(row=5, column=1, padx=5, pady=10)

    def update_ports(self):
        ports = serial.tools.list_ports.comports()
        self.available_ports = [port.device for port in ports]

    def connect(self):
        port = self.port_var.get()
        baudrate = self.baudrate_var.get()
        bytesize = self.bytesize_var.get()
        parity = self.parity_var.get()
        stopbits = self.stopbits_var.get()

        if self.serial_connection.connect_serial(port, baudrate, bytesize, parity, stopbits):
            show_info(self.settings_window, "Успех", f"Подключено к {port}")
        else:
            show_error(self.settings_window, "Ошибка", f"Не удалось подключиться к {port}")

class MenuBar:
    def __init__(self, root, app):
        self.root = root
        self.app = app
        self.serial_connection = SerialConnection()
        
        # Главное меню
        menubar = tk.Menu(root)
        root.config(menu=menubar)
        
         # Меню "Файл"
        file_menu = tk.Menu(menubar, tearoff=0, bg="lightgray", fg="black", activebackground="gray", activeforeground="white")
        menubar.add_cascade(label="Файл", menu=file_menu)
        
        # Меню "Цветовые палитры"
        format_menu = tk.Menu(menubar, tearoff=0, bg="lightgreen", fg="black", activebackground="green", activeforeground="white")
        menubar.add_cascade(label="Цветовые палитры", menu=format_menu)

        # Меню "Подключение весов"
        com_menu = tk.Menu(menubar, tearoff=0, bg="lightyellow", fg="black", activebackground="orange", activeforeground="white")
        menubar.add_cascade(label="Подключение весов", menu=com_menu)

        # Меню "Склад: Базовые краски"
        base_menu = tk.Menu(menubar, tearoff=0, bg="lightblue", fg="black", activebackground="lightgreen", activeforeground="white")
        menubar.add_cascade(label="Склад: Базовые краски", menu=base_menu)

        base_menu.add_command(label="Показать список", command=self.app.show_base_ink_list)



        
         # Меню "Помощь"
        help_menu = tk.Menu(menubar, tearoff=0, bg="lightpink", fg="black", activebackground="red", activeforeground="white")
        menubar.add_cascade(label="Помощь", menu=help_menu)
        
        file_menu.add_command(label="Изменить", command=self.dummy_command)
        file_menu.add_command(label="Вставить", command=self.dummy_command)
        file_menu.add_command(label="Сохранить", command=self.dummy_command)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.app.on_close)

        self.palettes = {"Pantone® библиотека": "Pantone", "Палитры RAL": "RAL", "Свои цвета: flexo": "Flexo", "Свои цвета: офсет": "Custom"}
        self.selected_palette = tk.StringVar()
        self.selected_palette.set("Pantone")

        for palette in self.palettes:
            format_menu.add_radiobutton(label=palette, variable=self.selected_palette, value=self.palettes[palette], command=self.update_palettes)

        
        com_menu.add_command(label="COM-ports", command=self.open_serial_settings)
        
        help_menu.add_command(label="Инструкция пользователя", command=self.dummy_command)
        help_menu.add_command(label="Связь с разработчиками", command=self.dummy_command)
        help_menu.add_separator()
        help_menu.add_command(label="Справка", command=self.dummy_command)


   

#    def update_palettes(self):
#        selected_palette = self.selected_palette.get()
#        print(f"Selected palette: {selected_palette}")
#        # Обновляем текст метки в основном приложении
#        if selected_palette == "Pantone":
#            self.app.update_label_text(" Pantone ® : ")
#        if selected_palette == "Custom":
#            self.app.update_label_text("Офсетные цвета:")
#            self.app.show_all_custom_colors()
#        if selected_palette == "Flexo":
#             self.app.update_label_text("Флексо цвета:")

    def update_palettes(self):
        palette = self.selected_palette.get()
    
        if palette == "Pantone":
            self.app.update_label_text(" Pantone ® : ")
        elif palette == "Custom":
            self.app.update_label_text("Офсетные цвета:")
            self.app.show_all_colors()
        elif palette == "Flexo":
            self.app.update_label_text("Флексо цвета:")
            self.app.show_all_colors()
        self.app.clear_entries()
        


    def dummy_command(self):
        logger.info("без обработки")

    
    def open_serial_settings(self):
        SerialSettingsWindow(self.root, self.serial_connection)
