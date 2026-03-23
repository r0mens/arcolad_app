def save_data(self):
        # Извлекаем данные из полей
        name = self.entry1_var.get()
        date = self.entry_date_var.get()
        number = self.entry2_var.get()
        machine = self.entry6_var.get()
        material = self.entry_name_var.get()
        paper_format = self.entry_size_var.get()
        count_sheets = self.entry3_var.get()
        paper_thickness = self.entry22_var.get()
        paper_density = self.entry_density_var.get()
        count_plates = self.entry_countplate_var.get()
        plates_format = self.entry_sizeplate_var.get()
        count_colors_names =self.count_color_var.get()
        description = self.entry_desc_var.get()
        count_material = self.entry_countprint_var.get()
        count_stock_material = self.entry_countstock_var.get()
        remainder_material = self.entry_countprintend_var.get()
        setup_material = self.entry_countprintsetup_var.get()
        inks_print_name = self.entry17_var.get()
        inks_print_job = self.entry18_var.get()
        inks_print_name_factory = self.entry7_var.get()
        inks_print_job_name1 = self.entry8_1_var.get()
        inks_print_job_count1 = self.entry8_var.get()
        inks_print_job_name2 = self.entry9_1_var.get()
        inks_print_job_count2 = self.entry9_var.get()
        inks_print_job_name3 = self.entry10_1_var.get()
        inks_print_job_count3 = self.entry10_var.get()
        inks_print_job_name4 = self.entry11_1_var.get()
        inks_print_job_count4 = self.entry11_var.get()
        inks_print_job_name5 = self.entry12_1_var.get()
        inks_print_job_count5 = self.entry12_var.get()
        inks_print_job_name_lack = self.entry13_1_var.get()
        inks_print_job_count_lack = self.entry13_var.get()
        alco_print_count = self.entry14_var.get()
        pH_print_name = self.entry15_var.get()
        pH_print_count = self.entry16_var.get()
        other_materials_name = self.entry19_var.get()
        other_materials_count = self.entry20_var.get()
        pdf_content = self.entry24_var.get()
        col_file = self.entry23_var.get()
        self.db_handler.insert_printer_data((name, date, number, machine, material, paper_format, count_sheets, paper_thickness,
                                             paper_density, count_plates, plates_format, count_colors_names, description,
                                             count_material, count_stock_material, remainder_material, setup_material, inks_print_name, 
                                             inks_print_job, inks_print_name_factory, inks_print_job_name1, inks_print_job_count1,
                                             inks_print_job_name2, inks_print_job_count2, inks_print_job_name3,
                                             inks_print_job_count3, inks_print_job_name4, inks_print_job_count4,
                                             inks_print_job_name5, inks_print_job_count5, inks_print_job_name_lack,
                                             inks_print_job_count_lack, alco_print_count, pH_print_name, pH_print_count,
                                             other_materials_name, other_materials_count, pdf_content, col_file))  # Замените многоточие на остальные данные
    
        messagebox.showinfo("Успех", "Заказ успешно сохранён в базе данных.")


def update_data(self, id):
        order_details = self.fetch_order_details(id)
        print(id)
        # Извлекаем данные из полей
        name = self.entry1_var.get()
        date = self.entry_date_var.get()
        number = self.entry2_var.get()
        machine = self.entry6_var.get()
        material = self.entry_name_var.get()
        paper_format = self.entry_size_var.get()
        count_sheets = self.entry3_var.get()
        paper_thickness = self.entry22_var.get()
        paper_density = self.entry_density_var.get()
        count_plates = self.entry_countplate_var.get()
        plates_format = self.entry_sizeplate_var.get()
        count_colors_names =self.count_color_var.get()
        description = self.entry_desc_var.get()
        count_material = self.entry_countprint_var.get()
        count_stock_material = self.entry_countstock_var.get()
        remainder_material = self.entry_countprintend_var.get()
        setup_material = self.entry_countprintsetup_var.get()
        inks_print_name = self.entry17_var.get()
        inks_print_job = self.entry18_var.get()
        inks_print_name_factory = self.entry7_var.get()
        inks_print_job_name1 = self.entry8_1_var.get()
        inks_print_job_count1 = self.entry8_var.get()
        inks_print_job_name2 = self.entry9_1_var.get()
        inks_print_job_count2 = self.entry9_var.get()
        inks_print_job_name3 = self.entry10_1_var.get()
        inks_print_job_count3 = self.entry10_var.get()
        inks_print_job_name4 = self.entry11_1_var.get()
        inks_print_job_count4 = self.entry11_var.get()
        inks_print_job_name5 = self.entry12_1_var.get()
        inks_print_job_count5 = self.entry12_var.get()
        inks_print_job_name_lack = self.entry13_1_var.get()
        inks_print_job_count_lack = self.entry13_var.get()
        alco_print_count = self.entry14_var.get()
        pH_print_name = self.entry15_var.get()
        pH_print_count = self.entry16_var.get()
        other_materials_name = self.entry19_var.get()
        other_materials_count = self.entry20_var.get()
        pdf_content = self.entry24_var.get()
        col_file = self.entry23_var.get()
        self.db_handler.update_printer_data(name, date, number, machine, material, paper_format, count_sheets, paper_thickness,
                                             paper_density, count_plates, plates_format, count_colors_names, description,
                                             count_material, count_stock_material, remainder_material, setup_material, inks_print_name, 
                                             inks_print_job, inks_print_name_factory, inks_print_job_name1, inks_print_job_count1,
                                             inks_print_job_name2, inks_print_job_count2, inks_print_job_name3,
                                             inks_print_job_count3, inks_print_job_name4, inks_print_job_count4,
                                             inks_print_job_name5, inks_print_job_count5, inks_print_job_name_lack,
                                             inks_print_job_count_lack, alco_print_count, pH_print_name, pH_print_count,
                                             other_materials_name, other_materials_count, pdf_content, col_file, id)  # Замените многоточие на остальные данные
    
        messagebox.showinfo("Успех", "Заказ успешно обновлен в базе данных.")


def update_data(self):
        if hasattr(self, 'current_order_id'):  # Проверяем, установлен ли текущий id заказа
            # Получаем данные заказа по текущему идентификатору
            order_details = self.db_handler.fetch_order_details(self.current_order_id)
            print(self.current_order_id)
            #print(order_details)
            if order_details:
                # Обновляем self.order_details
                self.order_details = order_details
                # Создаем кортеж с данными для обновления
                data = (
                    self.current_order_id,
                    order_details['name'],
                    order_details['date'],
                    order_details['number'],
                    order_details['machine'],
                    order_details['material'],
                    order_details['paper_format'],
                    order_details['count_sheets'],
                    order_details['paper_thickness'],
                    order_details['paper_density'],
                    order_details['count_plates'],
                    order_details['plates_format'],
                    order_details['count_colors_names'],
                    order_details['description'],
                    order_details['count_material'],
                    order_details['count_stock_material'],
                    order_details['remainder_material'],
                    order_details['setup_material'],
                    order_details['inks_print_name'],
                    order_details['inks_print_job'],
                    order_details['inks_print_name_factory'],
                    order_details['inks_print_job_name1'],
                    order_details['inks_print_job_count1'],
                    order_details['inks_print_job_name2'],
                    order_details['inks_print_job_count2'],
                    order_details['inks_print_job_name3'],
                    order_details['inks_print_job_count3'],
                    order_details['inks_print_job_name4'],
                    order_details['inks_print_job_count4'],
                    order_details['inks_print_job_name5'],
                    order_details['inks_print_job_count5'],
                    order_details['inks_print_job_name_lack'],
                    order_details['inks_print_job_count_lack'],
                    order_details['alco_print_count'],
                    order_details['pH_print_name'],
                    order_details['pH_print_count'],
                    order_details['other_materials_name'],
                    order_details['other_materials_count'],
                    order_details['pdf_content'],
                    order_details['col_file'],
                    ''
                )
                # Обновляем переменные вашего интерфейса
                self.current_order_id
                self.entry1_var.set(order_details['name'])
                self.entry_date_var.set(order_details['date'])
                self.entry2_var.set(order_details['number'])
                self.entry6_var.set(order_details['machine'])
                self.entry_name_var.set(order_details['material'])
                self.entry_size_var.set(order_details['paper_format'])
                self.entry3_var.set(order_details['count_sheets'])
                self.entry22_var.set(order_details['paper_thickness'])
                self.entry_density_var.set(order_details['paper_density'])
                self.entry_countplate_var.set(order_details['count_plates'])
                self.entry_sizeplate_var.set(order_details['plates_format'])
                self.count_color_var.set(order_details['count_colors_names'])
                self.entry_desc_var.set(order_details['description'])
                self.entry_countprint_var.set(order_details['count_material'])
                self.entry_countstock_var.set(order_details['count_stock_material'])
                self.entry_countprintend_var.set(order_details['remainder_material'])
                self.entry_countprintsetup_var.set(order_details['setup_material'])
                self.entry17_var.set(order_details['inks_print_name'])
                self.entry18_var.set(order_details['inks_print_job'])
                self.entry7_var.set(order_details['inks_print_name_factory'])
                self.entry8_1_var.set(order_details['inks_print_job_name1'])
                self.entry8_var.set(order_details['inks_print_job_count1'])
                self.entry9_1_var.set(order_details['inks_print_job_name2'])
                self.entry9_var.set(order_details['inks_print_job_count2'])
                self.entry10_1_var.set(order_details['inks_print_job_name3'])
                self.entry10_var.set(order_details['inks_print_job_count3'])
                self.entry11_1_var.set(order_details['inks_print_job_name4'])
                self.entry11_var.set(order_details['inks_print_job_count4'])
                self.entry12_1_var.set(order_details['inks_print_job_name5'])
                self.entry12_var.set(order_details['inks_print_job_count5'])
                self.entry13_1_var.set(order_details['inks_print_job_name_lack'])
                self.entry13_var.set(order_details['inks_print_job_count_lack'])
                self.entry14_var.set(order_details['alco_print_count'])
                self.entry15_var.set(order_details['pH_print_name'])
                self.entry16_var.set(order_details['pH_print_count'])
                self.entry19_var.set(order_details['other_materials_name'])
                self.entry20_var.set(order_details['other_materials_count'])
                self.entry24_var.set(order_details['pdf_content'])
                self.entry23_var.set(order_details['col_file'])
                ''
                # Обновляем запись в базе данных
                print("Data to update:", data)
                self.db_handler.update_printer_data(data)
                print("Data2 to update:", data)
                messagebox.showinfo("Успех", "Заказ успешно обновлен в базе данных.")
        else:
            messagebox.showerror("Ошибка", "Невозможно обновить данные: заказ не выбран.")