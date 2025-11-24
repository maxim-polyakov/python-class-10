def add_lines_to_file():
    """
    Программа для построчного добавления текста в файл
    """
    filename = "user_text.txt"

    print("=" * 50)
    print("ПРОГРАММА ДЛЯ ЗАПИСИ ТЕКСТА В ФАЙЛ")
    print("=" * 50)
    print("Вводите текст построчно.")
    print("Для завершения ввода введите 'exit'")
    print("-" * 50)

    # Открываем файл в режиме добавления (append)
    with open(filename, "a", encoding="utf-8") as file:
        line_count = 0

        while True:
            # Получаем ввод от пользователя
            user_input = input(f"Строка {line_count + 1}: ")

            # Проверяем команду выхода
            if user_input.lower() == 'exit':
                print("\nЗавершение ввода...")
                break

            # Записываем строку в файл
            file.write(user_input + "\n")
            line_count += 1
            print(f"✓ Строка добавлена (всего: {line_count})")

    # Читаем и выводим содержимое файла
    print("\n" + "=" * 50)
    print("СОДЕРЖИМОЕ ФАЙЛА:")
    print("=" * 50)

    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
            if content:
                print(content)
            else:
                print("Файл пуст")

        print(f"Всего строк в файле: {line_count}")

    except FileNotFoundError:
        print("Файл не найден!")


# Запуск программы
if __name__ == "__main__":
    add_lines_to_file()