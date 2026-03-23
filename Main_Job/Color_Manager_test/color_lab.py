import sqlite3

# Путь к вашей базе данных SQLite
db_path = 'pantone_data.db'

# Подключаемся к базе данных
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Функция для преобразования строки
def format_description(description):
    if description is None:
        return ""  # Или любое другое значение по умолчанию
    # Разделяем описание по запятой и добавляем перенос строки
    parts = description.split(',')
    formatted_description = '\n'.join(part.strip() for part in parts)
    return formatted_description

# Функция для обновления всех записей в таблице
def update_all_descriptions(table_name):
    query = f"SELECT name, description FROM {table_name}"
    cursor.execute(query)
    rows = cursor.fetchall()
#!/usr/bin/env python
    for name, description in rows:
        formatted_description = format_description(description)
        update_query = f"""
        UPDATE {table_name}
        SET description = ?
        WHERE name = ?
        """
        cursor.execute(update_query, (formatted_description, name))
        conn.commit()

# Обновить данные в каждой таблице
for table in ['new_pantone_colors1', 'new_pantone_colors2', 'new_pantone_colors3']:
    update_all_descriptions(table)

# Закрываем соединение с базой данных
conn.close()

print("Данные успешно обновлены.")
