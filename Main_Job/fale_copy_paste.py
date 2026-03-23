import tkinter as tk

class YourApp:
    def __init__(self, master):
        self.master = master
        self.create_widgets()

    def create_widgets(self):
        self.filepath_field = tk.Text(self.master, width=20, height=2, font=("Helvetica", 10, "normal"), wrap=tk.WORD)
        self.filepath_field.grid(row=2, column=3, columnspan=2, sticky=tk.E, padx=5, pady=5)

        # Insert some text into the Text widget
        self.filepath_field.insert(tk.END, "Your initial text here.")

        # Create a context menu
        context_menu = tk.Menu(self.filepath_field, tearoff=0)
        context_menu.add_command(label="Копировать", command=self.copy_text)
        context_menu.add_command(label="Вырезать", command=self.cut_text)
        context_menu.add_command(label="Вставить", command=self.paste_text)
        context_menu.add_command(label="Удалить", command=self.delete_selection)  # New menu item
        context_menu.add_separator()
        context_menu.add_command(label="Выбрать все", command=self.select_all)

        # Bind the context menu to the right-click event
        self.filepath_field.bind("<Button-3>", lambda event: context_menu.post(event.x_root, event.y_root))
        # Bind Ctrl+C to the copy_text function
        self.filepath_field.bind("<Control-c>", self.copy_text_wrapper)
    
        # Bind Ctrl+X to the cut_text function
        self.filepath_field.bind("<Control-x>", self.cut_text_wrapper)
    
        # Bind Ctrl+V to the paste_text function
        self.filepath_field.bind("<Control-v>", self.paste_text_wrapper)
    
        # Bind Delete key to the delete_selection function
        self.filepath_field.bind("<Delete>", self.delete_selection)
    
        # Bind Ctrl+A to the select_all function
        self.filepath_field.bind("<Control-a>", self.select_all_wrapper)

        #self.filepath_field.bind("<Button-1>", self.insert_newline)

    #def insert_newline(self, event):
        # Function to insert a newline character when clicking the left mouse button
        #self.filepath_field.insert(tk.INSERT, '\n')

    def copy_text(self):
        # Function to copy the selected text to the clipboard
        selected_text = self.filepath_field.get(tk.SEL_FIRST, tk.SEL_LAST)
        if selected_text:
            self.master.clipboard_clear()
            self.master.clipboard_append(selected_text)

    def copy_text_wrapper(self, event=None):
        self.copy_text()

    def cut_text(self, event=None):
        # Function to cut the selected text (copy and then delete) to the clipboard
        self.copy_text()
        self.filepath_field.delete(tk.SEL_FIRST, tk.SEL_LAST)

    def cut_text_wrapper(self, event=None):
        self.cut_text()

    def paste_text(self, event=None):
        # Function to paste the text from the clipboard
        clipboard_text = self.master.clipboard_get()
        self.filepath_field.insert(tk.INSERT, clipboard_text)

    def paste_text_wrapper(self, event=None):
        # Функция-посредник для передачи аргумента event функции paste_text
        self.paste_text()

    def delete_selection(self, event=None):
        # Function to delete the selected text
        self.filepath_field.delete(tk.SEL_FIRST, tk.SEL_LAST)

    def select_all(self, event=None):
        # Function to select all text in the Text widget
        self.filepath_field.tag_add(tk.SEL, "1.0", tk.END)
        self.filepath_field.mark_set(tk.SEL_FIRST, "1.0")
        self.filepath_field.mark_set(tk.SEL_LAST, tk.END)

    def select_all_wrapper(self, event=None):
        self.select_all()

if __name__ == "__main__":
    root = tk.Tk()
    app = YourApp(root)
    root.mainloop()
