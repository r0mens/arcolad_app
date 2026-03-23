import qrcode

def generate_qr_code(data, filename):
    # Создаем объект QR-кода
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=2,
        border=1,
    )
    
    # Добавляем данные в QR-код
    qr.add_data(data)
    qr.make(fit=True)

    # Создаем изображение QR-кода
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Сохраняем изображение QR-кода
    img.save(filename)

# Пример использования:
data = "Arcolad ARARAT peach museum код: 4850003300227"
filename = "Arcolad ARARAT peach museum_A5.png"
generate_qr_code(data, filename)
print("QR-код успешно создан и сохранен в файл:", filename)
