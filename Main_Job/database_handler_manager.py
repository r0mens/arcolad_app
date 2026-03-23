import sqlite3
from tkinter import messagebox

class DatabaseHandler:
    def __init__(self, db_name='pantone_data.db', win=None):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_tables()
        self.win = win  # Сохраняем окно, если оно передано

    def create_tables(self):
        # Create the table if it doesn't exist
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS anilox_flex (
                name INTEGER NOT NULL PRIMARY KEY,
                volume BLOB 
            )  
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS new_pantone_colors1 (
                name  TEXT NOT NULL PRIMARY KEY,
                hex_code  TEXT NOT NULL,
                base_color1   TEXT NOT NULL,
                percent_color1    REAL NOT NULL,
                base_color2   TEXT NOT NULL,
                percent_color2    REAL NOT NULL,
                description   TEXT
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS Castom_color_palette (
                name  TEXT NOT NULL PRIMARY KEY,
                hex_code  TEXT NOT NULL,
                base_color1   TEXT NOT NULL,
                percent_color1    REAL NOT NULL,
                base_color2   TEXT NOT NULL,
                percent_color2    REAL NOT NULL,
                base_color3   TEXT,
                percent_color3    REAL,
                base_color4   TEXT,
                percent_color4    REAL,
                base_color5   TEXT,
                percent_color5    REAL,
                base_color6   TEXT,
                percent_color6    REAL,
                base_color7   TEXT,
                percent_color7    REAL,
                base_color8   TEXT,
                percent_color8    REAL,
                base_color9   TEXT,
                percent_color9    REAL,
                base_color10   TEXT,
                percent_color10    REAL,
                description   TEXT
            )
        ''')

        # Создаем таблицу для хранения названий палитр
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS palettes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
        ''')

        self.connection.commit()

    def get_palette_data(self, palette_name):
        if palette_name == 'Pantone':
            query = '''
                SELECT * FROM new_pantone_colors1
                UNION ALL
                SELECT * FROM new_pantone_colors2
                UNION ALL
                SELECT * FROM new_pantone_colors3
            '''
            self.cursor.execute(query)
            return self.cursor.fetchall()
        elif palette_name == 'Custom':
            self.cursor.execute('SELECT * FROM Castom_color_palette')
            return self.cursor.fetchall()
        elif palette_name == 'Flexo':
            self.cursor.execute('SELECT * FROM flexo_color_palette')
            return self.cursor.fetchall()
        else:
            table_name = self.get_table_name_for_palette(palette_name)
            if table_name:
                self.cursor.execute(f'SELECT * FROM {table_name}')
                return self.cursor.fetchall()
            else:
                return []

    def get_table_name_for_palette(self, palette_name):
        palette_to_table = {
            'RAL': 'ral_colors'
        }
        return palette_to_table.get(palette_name)

    def load_colors(self):
        self.cursor.execute("SELECT name FROM new_pantone_colors1")
        colors1 = self.cursor.fetchall()

        self.cursor.execute("SELECT name FROM new_pantone_colors2")
        colors2 = self.cursor.fetchall()

        self.cursor.execute("SELECT name FROM new_pantone_colors3")
        colors3 = self.cursor.fetchall()

        color_names = [color[0] for color in colors1 + colors2 + colors3]
        return color_names

    def show_suggestions(self, query):
        query = f'%{query}%'
        self.cursor.execute(
            "SELECT name FROM new_pantone_colors1 WHERE name LIKE ? UNION "
            "SELECT name FROM new_pantone_colors2 WHERE name LIKE ? UNION "
            "SELECT name FROM new_pantone_colors3 WHERE name LIKE ?",
            (query, query, query)
        )
        suggestions = self.cursor.fetchall()
        return suggestions
    
    def show_custom_suggestions(self, query):
        query = f'%{query}%'
        self.cursor.execute("SELECT name FROM Castom_color_palette WHERE name LIKE ?", (query,))
        suggestions = self.cursor.fetchall()
        return suggestions

    def get_all_custom_colors(self):
        self.cursor.execute("SELECT name FROM Castom_color_palette")
        all_colors = self.cursor.fetchall()
        return all_colors
        
    def show_flexo_suggestions(self, query):
        query = f'%{query}%'
        self.cursor.execute("SELECT name FROM flexo_color_palette WHERE name LIKE ?", (query,))
        suggestions = self.cursor.fetchall()
        return suggestions

    def get_ink_info(self, name, palette_name):
        if palette_name == "Pantone":
            queries = [
                "SELECT * FROM new_pantone_colors1 WHERE name = ?",
                "SELECT * FROM new_pantone_colors2 WHERE name = ?",
                "SELECT * FROM new_pantone_colors3 WHERE name = ?"
            ]
        elif palette_name == "Custom":
            queries = ["SELECT * FROM Castom_color_palette WHERE name = ?"]
        elif palette_name == "Flexo":
            queries = ["SELECT * FROM flexo_color_palette WHERE name = ?"]
        else:
            queries = []

        for query in queries:
            self.cursor.execute(query, (name,))
            results = self.cursor.fetchall()
            if results:
                return results[0]
        return None
    
    def execute_query(self, query, parameters=None):
        if parameters:
            self.cursor.execute(query, parameters)
        else:
            self.cursor.execute(query)
        return self.cursor.fetchall()

    def delete_castom_color(self, name):
        self.cursor.execute('''
            DELETE FROM Castom_color_palette
            WHERE name = ?
        ''', (name,))
        self.connection.commit()

    def delete_flexo_color(self, name):
        self.cursor.execute('''
            DELETE FROM flexo_color_palette
            WHERE name = ?
        ''', (name,))
        self.connection.commit()

    def update_existing_data(self, table_name, data):
        query = f"""
        UPDATE {table_name}
        SET hex_code = ?, base_color1 = ?, percent_color1 = ?, base_color2 = ?, percent_color2 = ?, 
            base_color3 = ?, percent_color3 = ?, base_color4 = ?, percent_color4 = ?, base_color5 = ?, 
            percent_color5 = ?, base_color6 = ?, percent_color6 = ?, base_color7 = ?, percent_color7 = ?, 
            base_color8 = ?, percent_color8 = ?, base_color9 = ?, percent_color9 = ?, base_color10 = ?, 
            percent_color10 = ?, description = ?
        WHERE name = ?
        """
        values = (data['hex_code'], data['base_color1'], data['percent_color1'], data['base_color2'], data['percent_color2'], 
                  data['base_color3'], data['percent_color3'], data['base_color4'], data['percent_color4'], data['base_color5'], 
                  data['percent_color5'], data['base_color6'], data['percent_color6'], data['base_color7'], data['percent_color7'], 
                  data['base_color8'], data['percent_color8'], data['base_color9'], data['percent_color9'], data['base_color10'], 
                  data['percent_color10'], data['description'], data['name'])
        self.cursor.execute(query, values)
        self.connection.commit()
        messagebox.showinfo("Успех", "Данные успешно обновлены.", parent=self.win)

    def insert_new_data(self, table_name, data):
        columns = ', '.join(data.keys())
        placeholders = ', '.join('?' * len(data))
        query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        self.cursor.execute(query, tuple(data.values()))
        self.connection.commit()
        messagebox.showinfo("Успех", "Новый цвет успешно добавлен в базу данных.", parent=self.win)
    
    def check_unique_name(self, name):
        query = "SELECT name FROM Castom_color_palette WHERE name = ?"
        self.cursor.execute(query, (name,))
        existing_names = [row[0] for row in self.cursor.fetchall()]
        return name in existing_names

    def check_unique_name_flex(self, name):
        query = "SELECT name FROM flexo_color_palette WHERE name = ?"
        self.cursor.execute(query, (name,))
        existing_names = [row[0] for row in self.cursor.fetchall()]
        return name in existing_names

    def close_connection(self):
        self.connection.close()
