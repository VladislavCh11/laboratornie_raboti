
import random

from grades_data import MIN_GRADE, MAX_GRADE, GRADE_RANGE, PROGRAM_NAME


count = 0
sum_grade = 0
min_g = MAX_GRADE
max_g = MIN_GRADE

print(PROGRAM_NAME)
print("Доступные команды: add 2, add 3, add 4, add 5")
print("Также доступны команды: avg, min, max, advice, help, exit")


while True:
    command = input("Введите команду: ")

    # Добавление оценки
    if command == "add 2":
        grade = 2
    elif command == "add 3":
        grade = 3
    elif command == "add 4":
        grade = 4
    elif command == "add 5":
        grade = 5

    if command == "add 2" or command == "add 3" or command == "add 4" or command == "add 5":
        count = count + 1
        sum_grade = sum_grade + grade

        if grade < min_g:
            min_g = grade

        if grade > max_g:
            max_g = grade

        print("Оценка добавлена:", grade)

    # Средняя оценка
    elif command == "avg":
        if count > 0:
            print("Средняя оценка:", sum_grade / count)
        else:
            print("Оценки ещё не добавлены")

    # Минимальная оценка
    elif command == "min":
        if count > 0:
            print("Минимальная оценка:", min_g)
        else:
            print("Оценки ещё не добавлены")

    # Максимальная оценка
    elif command == "max":
        if count > 0:
            print("Максимальная оценка:", max_g)
        else:
            print("Оценки ещё не добавлены")

    # Случайный совет
    elif command == "advice":
        number = random.randint(1, 4)

        if number == 1:
            print("Совет: регулярно повторяйте материал.")
        elif number == 2:
            print("Совет: уделяйте больше внимания сложным темам.")
        elif number == 3:
            print("Совет: проверяйте свои ошибки.")
        else:
            print("Совет: занимайтесь понемногу, но регулярно.")

    # Справка
    elif command == "help":
        print("Доступные команды:")
        print("add 2, add 3, add 4, add 5 - добавить оценку")
        print("avg - показать среднюю оценку")
        print("min - показать минимальную оценку")
        print("max - показать максимальную оценку")
        print("advice - получить случайный совет")
        print("help - показать список команд")
        print("exit - завершить программу")

    # Завершение программы
    elif command == "exit":
        print("Программа завершена")
        break

    # Неизвестная команда
    else:
        print("Ошибка: неправильная команда или оценка")
