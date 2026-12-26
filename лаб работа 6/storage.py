import csv
from pathlib import Path

from models import Grade, WeightedGrade


class Storage:
    HEADER = ["student", "subject", "grade"]

    def __init__(self, path="grades.csv"):
        self._path = Path(path)

    def load(self):
        records = []
        with self._path.open(encoding="utf-8-sig", newline="") as file:
            rows = csv.reader(file, strict=True)
            try:
                header = next(rows, None)
                if header not in (self.HEADER, self.HEADER + ["weight"]):
                    raise ValueError("Неверный заголовок CSV")
                for row in rows:
                    try:
                        if len(row) != len(header):
                            raise ValueError("Неверное количество полей")
                        student, subject, mark = row[:3]
                        args = (student.strip(), subject.strip(), int(mark))
                        if len(row) == 4 and row[3].strip():
                            records.append(WeightedGrade(*args, float(row[3])))
                        else:
                            records.append(Grade(*args))
                    except ValueError as error:
                        raise ValueError(f"Строка {rows.line_num}. {error}") from error
            except csv.Error as error:
                raise ValueError("Повреждён CSV") from error
        return records

    def save(self, grades):
        grades = list(grades)
        weighted = any(isinstance(g, WeightedGrade) for g in grades)
        with self._path.open("w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(self.HEADER + (["weight"] if weighted else []))
            for g in grades:
                row = [g.student, g.subject, g.grade]
                if weighted:
                    row.append(g.weight if isinstance(g, WeightedGrade) else "")
                writer.writerow(row)
