import qrcode
import cairo

def generate_qr_code(data, filename):
    # Создаем объект QR-кода
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    
    # Добавляем данные в QR-код
    qr.add_data(data)
    qr.make(fit=True)

    # Создаем изображение QR-кода
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Получаем размер QR-кода
    qr_size = img.size

    # Создаем surface для векторного изображения EPS
    surface = cairo.PSSurface(filename, qr_size[0], qr_size[1])
    context = cairo.Context(surface)

    # Рисуем QR-код на EPS поверхности
    for y in range(qr_size[1]):
        for x in range(qr_size[0]):
            # Получаем цвет пикселя (черный или белый)
            pixel = img.getpixel((x, y))
            if pixel == 0:  # Черный цвет
                context.set_source_rgb(0, 0, 0)
            else:  # Белый цвет
                context.set_source_rgb(1, 1, 1)
            # Рисуем один пиксель
            context.rectangle(x, y, 1, 1)
            context.fill()

    # Завершаем создание EPS файла
    surface.finish()

# Пример использования:
data = "Arcolad peach chocolate код: 4850003300203"
filename = "Arcolad peach chocolate.eps"
generate_qr_code(data, filename)
print("QR-код успешно создан и сохранен в файл:", filename)
