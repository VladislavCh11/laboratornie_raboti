import pytest
from storage import load_grades, save_grades

def test_save_load(tmp_path):
    path = tmp_path / "grades.csv" #добавление имений файла к пути т е создаем путь к временному цсв
    cases = [
        [], #Проверяем, умеет ли программа сохранять и загружать пустые данные.
        [("Иванов", "Математика", 5)], #Второй пример — один студент с одной оценкой.
        [("Иванов", "Математика", 5), ("Петров", "Физика", 2)], #Третий пример — два студента с разными предметами и оценками.
    ]
    for records in cases:
        save_grades(path, records)
        assert load_grades(path) == records #программа сохраняет данные, затем загружает их обратно и проверяет, совпадают ли они.


def test_bad_csv(tmp_path): #Здесь мы проверяем, умеет ли программа обнаруживать неправильные данные.
    path = tmp_path / "grades.csv"
    bad_contents = [
        "", #Первый неправильный вариант — полностью пустой файл.
        "Иванов,Математика,5\n", # данные есть, но отсутствует заголовок таблицы. \n переход на новую страницу
        "student,subject,grade\nИванов,Математика\n", # неправильная строка.
        "student,subject,grade\nИванов,Математика,пять\n", # оценка записана словом «пять», а должна быть числом.
    ]
    for content in bad_contents:
        path.write_text(content, encoding="utf-8")
        with pytest.raises(ValueError):
            load_grades(path)
