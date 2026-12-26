import random

from grades_data import PROGRAM_NAME
from models import Grade, GradeBook, WeightedGrade


class App:
    def __init__(self, storage):
        self._storage = storage
        self._book = GradeBook()

    def help(self):
        print("""list — ведомость | add — новая запись | add 5 — быстрый ввод без имени
students — средние по студентам | subjects — предметы | by_subject — средние по предметам
top — три лучших | top 2 — два лучших | excellent — отличники | debtors — должники
stats — статистика | avg — среднее | dist — распределение | good — четвёрки и пятёрки
double — удвоенные оценки | unique — разные оценки | advice — совет
save — сохранить | load — перечитать файл и сбросить изменения | help — помощь
exit — выход без автоматического сохранения""")

    def add(self):
        student = input("Студент: ").strip()
        subject = input("Предмет: ").strip()
        mark = int(input("Оценка (2–5): "))
        weight = input("Вес (Enter для обычной оценки): ").strip()
        if weight:
            record = WeightedGrade(student, subject, mark, float(weight.replace(",", ".")))
        else:
            record = Grade(student, subject, mark)
        self._book.add_grade(record)
        print("Добавлено:", record)

    def report(self, pairs):
        for name, avg in pairs:
            print(f"{name} — {avg:.2f}")

    def execute(self, command):
        book = self._book
        if command == "add":
            self.add()
        elif command.startswith("add "):
            book.add_grade(Grade("Без имени", "Без предмета", int(command[4:])))
            print("Добавлено:", book.grades[-1])
        elif command == "load":
            book.load(self._storage.load())
            print("Загружено записей:", len(book.grades))
        elif command == "save":
            self._storage.save(book.grades)
            print("Сохранено записей:", len(book.grades))
        elif command == "help":
            self.help()
        elif command == "advice":
            print(random.choice(["Повторяйте материал регулярно.", "Проверяйте свои ошибки.",
                                 "Разбирайте сложные темы.", "Занимайтесь понемногу каждый день."]))
        elif command == "list":
            print(*book.grades, sep="\n")
        elif command == "students":
            self.report(book.average_by_student().items())
        elif command == "by_subject":
            self.report(book.average_by_subject().items())
        elif command == "top" or command.startswith("top "):
            self.report(book.top_students(3 if command == "top" else int(command[4:])))
        elif command in ("avg", "stats"):
            if command == "stats":
                print("Записей:", len(book.grades))
            print(f"Средний балл: {book.average():.2f}")
        elif command == "excellent":
            print(list(book.excellent_students()))
        elif command == "debtors":
            print(list(book.losers()))
        elif command == "subjects":
            print(list(book.subjects()))
        elif command == "dist":
            print(book.distribution())
        elif command == "good":
            print(book.good_grades())
        elif command == "double":
            print(book.double())
        elif command == "unique":
            print(book.unique())
        else:
            print("Неизвестная команда. Введите help")

    def run(self):
        print(PROGRAM_NAME)
        try:
            self.execute("load")
        except FileNotFoundError:
            print("Новая ведомость. Команда save создаст файл.")
        except (ValueError, OSError) as error:
            print("Проверьте файл перед запуском.", error)
            return
        self.help()
        while True:
            try:
                command = input("Команда: ").strip().lower()
                if command == "exit":
                    break
                self.execute(command)
            except (ValueError, OSError) as error:
                print("Ошибка:", error)
            except (EOFError, KeyboardInterrupt):
                break
