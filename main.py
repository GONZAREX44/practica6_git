

"""Практическая работа №4. Вариант 3.

Программа для работы с двумерными массивами.
"""

import random

def main():
    """Показать главное меню программы."""
    rows = 0
    cols = 0
    array = None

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
            
            if rows == 0 or cols == 0:
                print("Ошибка: сначала введите размер массива.")
                continue

            while True:
                print("\n===== СОЗДАНИЕ МАССИВА =====")
                print("1. Вручную")
                print("2. Автоматически")
                print("3. Назад")

                method = input("Выберите способ: ")

                if method == "1":
                    new_array = []

                    for i in range(rows):
                        row = []

                        for j in range(cols):
                            while True:
                                try:
                                    value = int(
                                        input(f"Введите элемент [{i}][{j}]: ")
                                    )
                                    row.append(value)
                                    break
                                except ValueError:
                                    print("Ошибка: введите целое число.")

                        new_array.append(row)

                    array = new_array
                    print("Массив успешно создан!")
                    break

                elif method == "2":
                    array = [
                        [random.randint(0, 100) for _ in range(cols)]
                        for _ in range(rows)
                    ]
                    print("Массив успешно создан!")
                    break

                elif method == "3":
                    break

                else:
                    print("Ошибка: выберите число от 1 до 3.")


        
        elif choice == "3":
            if array is None:
                print("Ошибка: массив не создан.")
            else:
                print("\n===== ПРОСМОТР МАССИВА =====")

                for row in array:
                    print(" ".join(f"{num:4}" for num in row))


        elif choice == "4":
            print("Выполнение функций")

        elif choice == "5":
            print("Выход из программы.")
            break

        else:
            print("Ошибка: выберите число от 1 до 5.")


if __name__ == "__main__":
    main()
