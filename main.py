

"""Практическая работа №4. Вариант 3.

Программа для работы с двумерными массивами.
"""


def main():
    """Показать главное меню программы."""
    rows = 0
    cols = 0

    while True:
        print("\n===== ГЛАВНОЕ МЕНЮ =====")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            while True:
                try:
                    rows = int(input("Введите количество строк: "))
                    cols = int(input("Введите количество столбцов: "))

                    if rows > 0 and cols > 0:
                        print(f"Размер массива: {rows} x {cols}")
                        break

                    print("Ошибка: размер должен быть больше нуля.")

                except ValueError:
                    print("Ошибка: введите целое число.")

        elif choice == "2":
            print("Создание массива")

        elif choice == "3":
            print("Просмотр массива")

        elif choice == "4":
            print("Выполнение функций")

        elif choice == "5":
            print("Выход из программы.")
            break

        else:
            print("Ошибка: выберите число от 1 до 5.")


if __name__ == "__main__":
    main()
