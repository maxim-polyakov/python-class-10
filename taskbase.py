# Создание и запись в файл
def create_book_file():
    # Записываем данные о книге в файл
    with open("favorite_book.txt", "w", encoding="utf-8") as file:
        file.write("Мастер и Маргарита - Михаил Булгаков")


# Чтение из файла
def read_book_file():
    try:
        with open("favorite_book.txt", "r", encoding="utf-8") as file:
            content = file.read()
            print("Содержимое файла:")
            print(content)
    except FileNotFoundError:
        print("Файл не найден! Сначала создайте файл.")


# Основная программа
def main():
    # Создаем файл с информацией о книге
    create_book_file()
    print("Файл успешно создан!")

    # Читаем и выводим содержимое файла
    read_book_file()


# Запуск программы
if __name__ == "__main__":
    main()