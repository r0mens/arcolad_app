import ghostscript
import tempfile
import os
from PIL import Image

def convert_ppf_to_image(ppf_file_path, output_image_path):
    args = [
        "gs",                # имя программы
        "-dNOPAUSE",         # не останавливаться между страницами
        "-dBATCH",           # завершить процесс после выполнения
        "-sDEVICE=png16m",   # задать формат вывода PNG (цветное изображение)
        f"-sOutputFile={output_image_path}",  # выходной файл
        "-r150",             # разрешение (можно регулировать для лучшего качества)
        ppf_file_path
    ]

    # Выполняем команду Ghostscript
    ghostscript.Ghostscript(*args)

# Путь к вашему PPF файлу
ppf_file_path = "path/to/your/file.ppf"

# Временный файл для хранения изображения
with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as temp_image:
    temp_image_path = temp_image.name

try:
    # Конвертация PPF в изображение
    convert_ppf_to_image(ppf_file_path, temp_image_path)
    
    # Открытие и просмотр изображения
    image = Image.open(temp_image_path)
    image.show()
finally:
    # Удаление временного изображения
    os.remove(temp_image_path)
