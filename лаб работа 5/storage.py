import csv

def load_grades(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))

    if not rows or rows[0] != ["student", "subject", "grade"]:
        raise ValueError("Некорректный CSV: нужен заголовок student,subject,grade")

    records = []
    for row in rows[1:]:
        if len(row) != 3 or not row[2].isdigit():
            raise ValueError(f"Некорректная строка: {row}")
        records.append((row[0], row[1], int(row[2])))
    return records

def save_grades(path, records):
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f) # создаем файл для записи переменных в файл ф
        writer.writerow(["student", "subject", "grade"])  #записываем строку в цсв файл
        writer.writerows(records) #запис несколько строк в список рекордс