def count_lines_with_word():
    """
    Программа для подсчета строк, содержащих определенное слово
    """
    print("=" * 60)
    print("ПОИСК СЛОВА В ТЕКСТОВОМ ФАЙЛЕ")
    print("=" * 60)

    # Получаем имя файла от пользователя
    filename = input("Введите имя текстового файла (например, text.txt): ").strip()

    # Проверяем существование файла
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
            if not content:
                print("Файл пуст!")
                return
    except FileNotFoundError:
        print(f"Ошибка: Файл '{filename}' не найден!")
        return
    except UnicodeDecodeError:
        print("Ошибка: Не удается прочитать файл. Проверьте кодировку.")
        return

    # Получаем слово для поиска
    search_word = input("Введите слово для поиска: ").strip()

    if not search_word:
        print("Ошибка: Не введено слово для поиска!")
        return

    # Подсчитываем строки с искомым словом
    matching_lines = []
    line_numbers = []

    with open(filename, "r", encoding="utf-8") as file:
        for line_num, line in enumerate(file, 1):
            # Ищем слово (регистронезависимый поиск)
            if search_word.lower() in line.lower():
                matching_lines.append(line.strip())
                line_numbers.append(line_num)

    # Выводим результаты
    print("\n" + "=" * 60)
    print("РЕЗУЛЬТАТЫ ПОИСКА")
    print("=" * 60)
    print(f"Слово для поиска: '{search_word}'")
    print(f"Файл: '{filename}'")
    print(f"Найдено строк: {len(matching_lines)}")

    if matching_lines:
        print("\nСтроки, содержащие слово:")
        print("-" * 40)
        for i, (line, num) in enumerate(zip(matching_lines, line_numbers), 1):
            # Подсвечиваем найденное слово в строке
            highlighted_line = line.replace(
                search_word,
                f"**{search_word}**"
            )
            print(f"{i:2d}. Строка {num}: {highlighted_line}")
    else:
        print(f"\nСлово '{search_word}' не найдено в файле.")


# Функция для создания тестового файла (для демонстрации)
def create_sample_file():
    """Создает тестовый файл для демонстрации"""
    sample_content = """Я помню чудное мгновенье:
Передо мной явилась ты,
Как мимолетное виденье,
Как гений чистой красоты.

В томленьях грусти безнадежной,
В тревогах шумной суеты,
Звучал мне долго голос нежный
И снились милые черты.

Шли годы. Бурь порыв мятежный
Рассеял прежние мечты,
И я забыл твой голос нежный,
Твои небесные черты."""

    with open("sample_poem.txt", "w", encoding="utf-8") as file:
        file.write(sample_content)
    print("Создан тестовый файл 'sample_poem.txt'")


# Усовершенствованная версия с дополнительными опциями
def advanced_word_search():
    """
    Усовершенствованная версия с дополнительными опциями поиска
    """
    print("🔍 ПРОДВИНУТЫЙ ПОИСК ПО ФАЙЛУ")
    print("=" * 50)

    filename = input("Введите имя файла: ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Файл '{filename}' не найден!")
        return
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return

    if not lines:
        print("Файл пуст!")
        return

    search_word = input("Введите слово для поиска: ").strip()
    if not search_word:
        print("Не введено слово для поиска!")
        return

    # Настройки поиска
    case_sensitive = input("Учитывать регистр? (да/нет): ").lower().startswith('д')
    whole_word = input("Искать только целые слова? (да/нет): ").lower().startswith('д')

    matching_lines = []
    line_numbers = []

    for line_num, line in enumerate(lines, 1):
        line_to_search = line if case_sensitive else line.lower()
        word_to_find = search_word if case_sensitive else search_word.lower()

        if whole_word:
            # Поиск целых слов
            words = line_to_search.split()
            if word_to_find in words:
                matching_lines.append(line.strip())
                line_numbers.append(line_num)
        else:
            # Поиск любой части строки
            if word_to_find in line_to_search:
                matching_lines.append(line.strip())
                line_numbers.append(line_num)

    # Вывод результатов
    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТЫ ПОИСКА")
    print("=" * 50)
    print(f"Слово: '{search_word}'")
    print(f"Файл: '{filename}'")
    print(f"Учитывать регистр: {'Да' if case_sensitive else 'Нет'}")
    print(f"Только целые слова: {'Да' if whole_word else 'Нет'}")
    print(f"Найдено строк: {len(matching_lines)}")
    print(f"Всего строк в файле: {len(lines)}")

    if matching_lines:
        print(f"\nСтроки с найденным словом ({len(matching_lines)}):")
        print("-" * 40)
        for i, (line, num) in enumerate(zip(matching_lines, line_numbers), 1):
            print(f"{i:2d}. Строка {num}: {line}")

        # Статистика
        percentage = (len(matching_lines) / len(lines)) * 100
        print(f"\n📊 Статистика: слово встречается в {percentage:.1f}% строк файла")
    else:
        print(f"\n❌ Слово '{search_word}' не найдено.")


# Главное меню
def main():
    """
    Главная функция с меню выбора
    """
    while True:
        print("\n" + "=" * 50)
        print("ГЛАВНОЕ МЕНЮ - ПОИСК СЛОВ В ФАЙЛАХ")
        print("=" * 50)
        print("1. Простой поиск слова")
        print("2. Продвинутый поиск с настройками")
        print("3. Создать тестовый файл")
        print("4. Выход")
        print("-" * 50)

        choice = input("Выберите опцию (1-4): ").strip()

        if choice == '1':
            count_lines_with_word()
        elif choice == '2':
            advanced_word_search()
        elif choice == '3':
            create_sample_file()
        elif choice == '4':
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


# Простая версия (минимальный код)
def simple_word_counter():
    """
    Простая версия программы
    """
    filename = input("Введите имя файла: ")
    search_word = input("Введите слово для поиска: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            count = 0
            for line in file:
                if search_word.lower() in line.lower():
                    count += 1

        print(f"Слово '{search_word}' найдено в {count} строках")

    except FileNotFoundError:
        print("Файл не найден!")


# Запуск программы
if __name__ == "__main__":
    main()