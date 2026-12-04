import random

from grades_data import MIN_GRADE, MAX_GRADE, GRADE_RANGE, PROGRAM_NAME

# Добавление оценки в список
def add_grade(grades, g):
    if MIN_GRADE <= g <= MAX_GRADE:
        grades.append(g)
    return grades

# Вычисление средней оценки
def average(grades):
    if len(grades) == 0:
        return 0
    return sum(grades) / len(grades)

# Получение хороших оценок
def good_grades(grades):
    return [g for g in grades if g >= 4]

# Подсчёт количества каждой оценки
def distribution(grades):
    dist = {2: 0, 3: 0, 4: 0, 5: 0}

    for g in grades:
        dist[g] = dist[g] + 1

    return dist

def main():
    grades = []
    grade_set = set()

    print(PROGRAM_NAME)
    print("Допустимые оценки:", GRADE_RANGE)
    print("Команды: add 2, add 3, add 4, add 5")
    print("Также: avg, dist, good, double, unique, advice, help, exit")

    while True:
        command = input("Введите команду: ")

        # Добавление оценки
        if command in ["add 2", "add 3", "add 4", "add 5"]:
            grade = int(command[-1])
            add_grade(grades, grade)
            grade_set.add(grade)
            print("Оценка добавлена:", grade)

        # Средняя оценка
        elif command == "avg":
            if len(grades) > 0:
                print("Средняя оценка:", average(grades))
            else:
                print("Оценки ещё не добавлены")

        # Распределение оценок
        elif command == "dist":
            print("Распределение оценок:", distribution(grades))

        # Оценки 4 и 5
        elif command == "good":
            good_grades = [g for g in grades if g >= 4]
            print("Оценки 4 и 5:", good_grades)

        # Удвоенные оценки
        elif command == "double":
            double_grades = [g * 2 for g in grades]
            print("Удвоенные оценки:", double_grades)

        # Уникальные оценки
        elif command == "unique":
            print("Уникальные оценки:", grade_set)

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
            print("add 2, add 3, add 4, add 5 - добавить оценку")
            print("avg - показать среднюю оценку")
            print("dist - показать распределение оценок")
            print("good - показать оценки 4 и 5")
            print("double - показать удвоенные оценки")
            print("unique - показать уникальные оценки")
            print("advice - получить случайный совет")
            print("help - показать список команд")
            print("exit - завершить программу")

        # Выход
        elif command == "exit":
            print("Программа завершена")
            break

        else:
            print("Ошибка: неправильная команда")

if __name__ == "__main__":
    main()

