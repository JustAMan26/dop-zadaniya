import segno
def generate_qrcode(text, output_file, scale=15, error_level='H'):

    # Создаем QR-код с высоким уровнем коррекции ошибок
    qrcode = segno.make_qr(text, error=error_level)
    
    # Сохраняем с параметрами для лучшего сканирования
    qrcode.save(
        output_file, 
        scale=scale,
        border=4,  # Белая рамка вокруг QR-кода (обязательна для сканирования)
        dark='black',  # Черные модули
        light='white'  # Белый фон
    )
    print(f"✅ QR код успешно сохранен в {output_file}")
    print(f"📱 Оптимизирован для сканирования с телефона")

if __name__ == "__main__":
    text = input("Введите текст или ссылку для генерации QR-кода: ").strip()
    
    if not text:
        print("❌ Пустой ввод! QR-код не может быть создан.")
        exit(1)
    
    print("\nВыберите размер QR-кода:")
    print("1. Средний (scale=10) - для экрана")
    print("2. Большой (scale=15) - рекомендуется для телефона ⭐")
    print("3. Огромный (scale=25) - для печати")
    choice = input("Ваш выбор (1-3): ")
    
    scale_map = {'1': 10, '2': 15, '3': 25}
    scale = scale_map.get(choice, 15)  # По умолчанию 15
    
    output_file = "qrcode.png"
    generate_qrcode(text, output_file, scale)
