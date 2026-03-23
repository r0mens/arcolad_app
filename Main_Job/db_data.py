import sqlite3
import csv

# Подключаемся к базе данных
conn = sqlite3.connect('arcolad_database.db')
c = conn.cursor()

# Создаем таблицу "pantone_colors", если она еще не существует
c.execute('''CREATE TABLE IF NOT EXISTS new_pantone_colors3 (
                name TEXT PRIMARY KEY,
                hex_code TEXT,
                base_color1 TEXT,
                percent_color1 REAL,
                base_color2 TEXT,
                percent_color2 REAL,
                base_color3 TEXT,
                percent_color3 REAL,
                base_color4 TEXT,
                percent_color4 REAL
            )''')

# Открываем файл CSV и читаем его
with open('p3.csv', 'r', newline='', encoding='utf-8') as file:
    csv_reader = csv.reader(file)
    next(csv_reader)  # Пропускаем заголовок, если он есть
    for row in csv_reader:
        # Заменяем пустые строки в CSV на значение None
        row = [None if cell == '' else cell for cell in row]
        # Вставляем данные из файла CSV в таблицу базы данных
        c.execute("INSERT OR IGNORE INTO pantone_colors VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", row)

# Сохраняем изменения и закрываем соединение
conn.commit()
conn.close()
