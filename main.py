

"""Практическая работа №4. Вариант 3.

Программа для работы с двумерными массивами.
"""

import random



def find_negative_indices(array):
    """Найти индексы отрицательных элементов массива."""
    indices = []

    for i, row in enumerate(array):
        for j, value in enumerate(row):
            if value < 0:
                indices.append((i, j))

    return indices


def find_multiples_of_five(array):
    """Найти числа, кратные пяти, и их индексы."""
    result = []

    for i, row in enumerate(array):
        for j, value in enumerate(row):
            if value % 5 == 0:
                result.append((value, i, j))

    return result


def count_positive_above_diagonal(array):
    """Подсчитать положительные элементы выше главной диагонали."""
    count = 0

    for i, row in enumerate(array):
        for j, value in enumerate(row):
            if j > i and value > 0:
                count += 1

    return count


def swap_first_last_columns(array):
    """Поменять местами первый и последний столбцы."""
    result = [row.copy() for row in array]

    for row in result:
        if len(row) > 1:
            row[0], row[-1] = row[-1], row[0]

    return result


def sum_positive_rows_without_zeros(array):
    """Сумма положительных элементов строк без нулей."""
    total = 0

    for row in array:
        if 0 not in row:
            for value in row:
                if value > 0:
                    total += value

    return total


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
            if array is None:
                print("Ошибка: сначала создайте массив.")
                continue

            while True:
                print("\n===== ВЫПОЛНЕНИЕ ФУНКЦИЙ =====")
                print("1. Индексы отрицательных элементов")
                print("2. Числа, кратные пяти")
                print("3. Положительные элементы над диагональю")
                print("4. Поменять первый и последний столбцы")
                print("5. Сумма положительных элементов")
                print("6. Назад")

                function_choice = input("Выберите функцию: ")

                if function_choice == "1":
                    indices = find_negative_indices(array)

                    if indices:
                        print("Индексы отрицательных элементов:")
                        for i, j in indices:
                            print(f"[{i}][{j}]")
                    else:
                        print("Отрицательных элементов нет.")

                elif function_choice == "2":
                    multiples = find_multiples_of_five(array)

                    if multiples:
                        print("Числа, кратные пяти, и их индексы:")
                        for value, i, j in multiples:
                            print(f"Число {value}: [{i}][{j}]")
                    else:
                        print("Чисел, кратных пяти, нет.")


                elif function_choice == "3":
                    count = count_positive_above_diagonal(array)
                    print(
                        "Количество положительных элементов "
                        f"выше главной диагонали: {count}"
                    )


                elif function_choice == "4":
                    array = swap_first_last_columns(array)
                    print("Первый и последний столбцы поменяны местами.")

                    for row in array:
                        print(" ".join(f"{num:4}" for num in row))



                elif function_choice == "5":
                    total = sum_positive_rows_without_zeros(array)
                    print(
                        "Сумма положительных элементов "
                        f"строк без нулей: {total}"
                    )



                elif function_choice == "6":
                    break

                else:
                    print("Функция пока не реализована.")

                
        elif choice == "5":
            print("Выход из программы.")
            break

        else:
            print("Ошибка: выберите число от 1 до 5.")


if __name__ == "__main__":
    main()
