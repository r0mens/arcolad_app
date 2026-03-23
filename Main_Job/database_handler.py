# database_handler.py
import sqlite3

class DatabaseHandler:
    def __init__(self, db_name='arcolad_database.db'):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_table()
        self.upgrade_machine_table()


    def create_table(self):
        # Create the table if it doesn't exist
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS print_jobs (
                id INTEGER PRIMARY KEY,
                name TEXT,
                date TEXT,
                number TEXT,
                machine TEXT,
                material TEXT,
                paper_format TEXT,
                count_sheets TEXT,
                paper_thickness TEXT,
                paper_density TEXT,
                count_plates TEXT,
                plates_format TEXT,
                count_colors_names TEXT,
                description TEXT,
                pdf_content BLOB
            )
        ''')
       
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY,
                name TEXT,
                date TEXT,
                number TEXT,
                machine TEXT,
                material TEXT,
                paper_format TEXT,
                count_sheets TEXT,
                paper_thickness TEXT,
                paper_density TEXT,
                count_plates TEXT,
                plates_format TEXT,
                count_colors_names TEXT,
                description  TEXT,
                count_material TEXT,
                count_stock_material TEXT,
                remainder_material TEXT,
                setup_material TEXT,
                inks_print_name_factory TEXT,
                inks_print_job_name1 TEXT,
                inks_print_job_count1 TEXT,
                inks_print_job_name2 TEXT,
                inks_print_job_count2 TEXT,
                inks_print_job_name3 TEXT,
                inks_print_job_count3 TEXT,
                inks_print_job_name4 TEXT,
                inks_print_job_count4 TEXT,
                inks_print_job_name5 TEXT,
                inks_print_job_count5 TEXT,
                inks_print_job_name_lack TEXT,
                inks_print_job_count_lack TEXT,
                alco_print_count TEXT,
                pH_print_name TEXT,
                pH_print_count TEXT,
                other_materials_name TEXT,
                offset_blanket_count TEXT,
                clean_tapy_name TEXT,
                clean_tapy_count TEXT,
                report_exel TEXT
                
                
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS machines_and_formates (
                name_machine TEXT PRIMARY KEY,
                form_plates TEXT
            )
        ''')
        # 2. Создаём новую таблицу с UNIQUE для материалов
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS materials (
                id INTEGER PRIMARY KEY,
                material TEXT UNIQUE
                
            );
        """)

        
        #print("Готово! UNIQUE на materials добавлено.")
        self.connection.commit()
    
    def insert_material(self, material):
        self.cursor.execute(
            "INSERT OR IGNORE INTO materials (material) VALUES (?)",
            (material,)
        )
        self.connection.commit()
    

    def insert_print_job(self, name, date, number, machine, material, paper_format, count_sheets, paper_thickness,
                         paper_density, count_plates, plates_format, count_colors_names, description, pdf_content):
        # Вставляем новую запись о заказе в таблицы print_jobs и printer
        self.cursor.execute('''
            INSERT INTO print_jobs (name, date, number, machine, material, paper_format, count_sheets, paper_thickness, paper_density, count_plates, plates_format, count_colors_names, description, pdf_content)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (name, date, number, machine, material, paper_format, count_sheets, paper_thickness, paper_density, count_plates, plates_format, count_colors_names, description, pdf_content))
    
        self.cursor.execute('''
            INSERT INTO printer (name, date, number, machine, material, paper_format, count_sheets, paper_thickness, paper_density, count_plates, plates_format, count_colors_names, description, pdf_content)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (name, date, number, machine, material, paper_format, count_sheets, paper_thickness, paper_density, count_plates, plates_format, count_colors_names, description, pdf_content))
    
        # Вставляем информацию о машине и ее формате формы в таблицу machines_and_formates
        self.insert_machine_format(machine, plates_format)

        self.insert_material(material)
    
        # Коммитим изменения
        self.connection.commit()

    def insert_machine_format(self, machine_name, form_plates):
        try:
            # Попытка вставить новую запись
            self.cursor.execute('''
                INSERT INTO machines_and_formates (name_machine, form_plates)
                VALUES (?, ?)
            ''', (machine_name, form_plates))
        except sqlite3.IntegrityError:
            # Если запись уже существует, обновляем существующую запись
            self.cursor.execute('''
                UPDATE machines_and_formates
                SET form_plates = ?
                WHERE name_machine = ?
            ''', (form_plates, machine_name))
        
        # Коммитим изменения
        self.connection.commit()

    def insert_printer_data(self, data):
        self.cursor.execute('''
            INSERT INTO printer (name, date, number, machine, material, paper_format, count_sheets, paper_thickness,
                                 paper_density, count_plates, plates_format, count_colors_names, description,
                                 count_material, count_stock_material, remainder_material, setup_material, inks_print_name, inks_print_job,
                                 inks_print_name_factory, inks_print_job_name1, inks_print_job_count1,
                                 inks_print_job_name2, inks_print_job_count2, inks_print_job_name3,
                                 inks_print_job_count3, inks_print_job_name4, inks_print_job_count4,
                                 inks_print_job_name5, inks_print_job_count5, inks_print_job_name_lack,
                                 inks_print_job_count_lack, alco_print_count, pH_print_name, pH_print_count,
                                 other_materials_name, other_materials_count, pdf_content, col_file, count_label, size_label)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', data)
        self.connection.commit()

    # В классе DatabaseHandler измените метод fetch_order_details таким образом
    def fetch_order_details(self, id):
        # Выполняем запрос к базе данных для получения данных заказа по его идентификатору
        self.cursor.execute("SELECT * FROM printer WHERE id=?", (id,))
        # Получаем данные из запроса
        data = self.cursor.fetchone()
        # Если данные получены, формируем словарь с ключами, соответствующими названиям столбцов
        if data:
            columns = [col[0] for col in self.cursor.description]  # Получаем названия столбцов из метаданных запроса
            order_details = dict(zip(columns, data))  # Формируем словарь из названий столбцов и данных
            return order_details
        else:
            return None



    def update_printer_data(self, data):
        self.cursor.execute('''
            UPDATE printer
            SET id=?, name=?, date=?, number=?, machine=?, material=?, paper_format=?, count_sheets=?, paper_thickness=?, 
                paper_density=?, count_plates=?, plates_format=?, count_colors_names=?, description=?,
                count_material=?, count_stock_material=?, remainder_material=?, setup_material=?, inks_print_name=?, 
                inks_print_job=?, inks_print_name_factory=?, inks_print_job_name1=?, inks_print_job_count1=?,
                inks_print_job_name2=?, inks_print_job_count2=?, inks_print_job_name3=?,
                inks_print_job_count3=?, inks_print_job_name4=?, inks_print_job_count4=?,
                inks_print_job_name5=?, inks_print_job_count5=?, inks_print_job_name_lack=?,
                inks_print_job_count_lack=?, alco_print_count=?, pH_print_name=?, pH_print_count=?,
                other_materials_name=?, other_materials_count=?, pdf_content=?, col_file=?, count_label=?, size_label=?
            WHERE id=?  -- Используем ID для идентификации записи
        ''', data)
        self.connection.commit()


    def insert_report_data(self, data):
        self.cursor.execute('''
            INSERT INTO reports (name, date, number, machine, material, paper_format, count_sheets, paper_thickness,
                                 paper_density, count_plates, plates_format, count_colors_names, description,
                                 count_material, count_stock_material, remainder_material, setup_material,
                                 inks_print_name_factory, inks_print_job_name1, inks_print_job_count1,
                                 inks_print_job_name2, inks_print_job_count2, inks_print_job_name3,
                                 inks_print_job_count3, inks_print_job_name4, inks_print_job_count4,
                                 inks_print_job_name5, inks_print_job_count5, inks_print_job_name_lack,
                                 inks_print_job_count_lack, alco_print_count, pH_print_name, pH_print_count,
                                 other_materials_name, offset_blanket_count, clean_tapy_name, clean_tapy_count,
                                 report_exel)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', data)
        self.connection.commit()

    def upgrade_machine_table(self):
        """
        Добавляет UNIQUE к name_machine в таблице machines_and_formates.
        Безопасно пересоздаёт таблицу без потери данных.
        """
    
        # 1. Проверяем, есть ли уже UNIQUE
        self.cursor.execute("PRAGMA table_info(machines_and_formates);")
        cols = self.cursor.fetchall()
    
        # Если столбец уже уникальный — выходим
        for col in cols:
            if col[1] == "name_machine":
                # Проверяем наличие UNIQUE в индексах
                self.cursor.execute("PRAGMA index_list(machines_and_formates);")
                indexes = self.cursor.fetchall()
    
                for idx in indexes:
                    index_name = idx[1]
                    self.cursor.execute(f"PRAGMA index_info({index_name})")
                    index_info = self.cursor.fetchall()
                    if index_info and index_info[0][2] == "name_machine":
                        # UNIQUE уже есть
                        print("Таблица machines_and_formates уже обновлена.")
                        return
    
        print("Обновляем таблицу machines_and_formates...")
    
        # 2. Создаём новую таблицу с UNIQUE
        self.cursor.execute("""
            CREATE TABLE machines_and_formates_new (
                id INTEGER PRIMARY KEY,
                name_machine TEXT UNIQUE,
                form_plates TEXT
            );
        """)
    
        # 3. Переносим данные (дубликаты будут игнорированы)
        self.cursor.execute("""
            INSERT OR IGNORE INTO machines_and_formates_new (id, name_machine, form_plates)
            SELECT id, name_machine, form_plates FROM machines_and_formates;
        """)
    
        # 4. Удаляем старую таблицу
        self.cursor.execute("DROP TABLE machines_and_formates;")
    
        # 5. Переименовываем новую в старое имя
        self.cursor.execute("""
            ALTER TABLE machines_and_formates_new RENAME TO machines_and_formates;
        """)
    
        self.connection.commit()
        #print("Готово! UNIQUE на name_machine добавлено.")

    

    def delete_print_job(self, name):
        print(f"Удаление из таблицы print_jobs заказа с именем: {name}")
        self.cursor.execute('''
            DELETE FROM print_jobs
            WHERE name = ?
        ''', (name,))
        
        print(f"Удаление из таблицы printer заказа с именем: {name}")
        self.cursor.execute('''
            DELETE FROM printer
            WHERE name = ?
        ''', (name,))
    
        self.connection.commit()
    

    def read_pdf_content(self, pdf_file_path):
        # Read the binary content of the PDF file
        with open(pdf_file_path, 'rb') as file:
            pdf_content = file.read()
        return pdf_content

    def fetch_all_print_jobs(self):
        # Get all print job records from the table
        self.cursor.execute('SELECT * FROM print_jobs')
        return self.cursor.fetchall()

  
    def fetch_all_printer_data(self):
        # Получить  записи из таблицы printer
        self.cursor.execute('SELECT id, name, date, number FROM printer')
        return self.cursor.fetchall()

    def fetch_all_machines(self):
        self.cursor.execute("SELECT name_machine FROM machines_and_formates")
        return [row[0] for row in self.cursor.fetchall()]
    
    def fetch_all_materials(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS materials (
                id INTEGER PRIMARY KEY,
                material TEXT UNIQUE
            );
        """)
        self.cursor.execute("SELECT material FROM materials")
        return [row[0] for row in self.cursor.fetchall()]
    

    def get_plates_format_for_machine(self, machine_name):
        # Извлекаем формат формы из базы данных для выбранной машины
        self.cursor.execute("SELECT form_plates FROM machines_and_formates WHERE name_machine = ?", (machine_name,))
        result = self.cursor.fetchone()
        if result:
            return result[0]  # Возвращаем формат формы
        else:
            return None  # Если формат формы для машины не найден, возвращаем None

    def get_all_inks_as_strings(self):
        self.cursor.execute("""
            SELECT manufacturer || ' ' || name || ' ' || ink_code
            FROM ink_library
            ORDER BY manufacturer, name
        """)
        return [row[0] for row in self.cursor.fetchall()]




    def close_connection(self):
        # Close the database connection
        self.connection.close()


        