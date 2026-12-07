# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI

## Задание A: Модуль `src/lab9/group.py` с функциями хранилища и CRUD

### Импорты и константа:
```python
import csv
from pathlib import Path
from src.lab8.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS
```
---

### Служебные функции хранилища (ensure_storage, load_students, save_students):
* **ensure_storage(path)** проверяет наличие файла и при его отсутствии создаёт его с шапкой: fio, birthdate, group, gpa.
* **load_students(path)** читает CSV через csv.DictReader, проверяет заголовок, отсутствие лишних колонок и валидирует каждую строку через _student_from_dict_.
* **save_students(path, students)** валидирует записи и перезаписывает файл целиком через csv.DictWriter.

```python
def ensure_storage(path):
    """Создаёт CSV-файл с заголовком STUDENT_FIELDS, если файл ещё не существует."""
    path = Path(path)
    if not path.exists():
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=HEADER)
            w.writeheader()


def load_students(path) -> list[dict]:
    """Читает все записи из CSV-файла, проверяет заголовок и валидирует каждую строку."""
    path = Path(path)
    ensure_storage(path)
    rows = []
    with path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or list(reader.fieldnames) != list(STUDENT_FIELDS):
            raise ValueError("Неверный или отсутствующий заголовок CSV")
        for row in reader:
            if None in row:
                raise ValueError("Лишние колонки в строке CSV")
            row = student_from_dict(row)
            rows.append(row)
    return rows


def save_students(path, students):
    """Валидирует список записей и перезаписывает CSV-файл целиком."""
    path = Path(path)
    ensure_storage(path)
    for row in students:
        validate_student(row)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)
```
---

### Функция `add_student(path, student)`:
Проверяет переданную запись через _validate_student_, загружает текущий список из CSV, добавляет студента в конец и сохраняет файл.
```python
def add_student(path, student):
    """Валидирует запись студента и добавляет её в конец CSV-хранилища."""
    validate_student(student)
    path = Path(path)
    students = load_students(path)
    students.append(student)
    save_students(path, students)
```
#### Команда запуска и результат в терминале (добавление и ошибка валидации):
```python
python -m src.lab9.cli_students add --fio "Иванов Иван Иванович" --birthdate 2007-10-10 --group БИВТ-26-6-1 --gpa 4.3
```
![](../../images/lab9/add.png)
---
```python
python -m src.lab9.cli_students add --fio "Петрова Анна Сергеевна" --birthdate 2006-05-20 --group БИВТ-26-6-2 --gpa 4.9
```
![](../../images/lab9/add2.png)
---
```python
python -m src.lab9.cli_students add --fio "Ошибочный Студент" --birthdate 2007-01-01 --group БИВТ-26-6-1 --gpa 7.5
```
![](../../images/lab9/ошибка_валидации.png)


---

### Функция `list_students(path, sort_by=None)`:
Возвращает список всех студентов из файла без сортировки (None) либо отсортированный по `fio` или числовому `gpa` через **sorted(..., key=...)**. При неизвестном sort_by выбрасывает ValueError.
```python
def list_students(path, sort_by=None) -> list[dict]:
    """Возвращает список всех студентов, при необходимости сортируя по 'fio' или 'gpa'."""
    path = Path(path)
    students = load_students(path)
    if sort_by is None:
        return students
    if sort_by == "fio":
        return sorted(students, key=lambda r: r["fio"])
    if sort_by == "gpa":
        return sorted(students, key=lambda r: r["gpa"])
    raise ValueError("неверное значение 'sort_by'")
```
#### Команды запуска и результат в терминале:
```python
python -m src.lab9.cli_students list
```
![](../../images/lab9/list.png)
---
```python
python -m src.lab9.cli_students list --sort gpa
```
![](../../images/lab9/sort_list.png)

---

### Функция `find_students(path, substr)`:
Ищет всех студентов, у которых подстрока `substr` входит в поле fio без учёта регистра и различий между буквами е и ё.
```python
def find_students(path, substr) -> list[dict]:
    """Ищет записи студентов по подстроке в ФИО без учёта регистра и буквы 'ё'."""
    rows = load_students(path)
    ans = []
    substr = substr.casefold().replace("ё", "е")
    for student in rows:
        fio_right = student["fio"].casefold().replace("ё", "е")
        if substr in fio_right:
            ans.append(student)
    return ans
```
#### Команда запуска и результат в терминале:
```bash
python -m src.lab9.cli_students find --q иван
```
![](../../images/lab9/find.png)

---

### Функция `update_student(path, fio, **fields)`:
Находит первую запись с указанным fio, проверяет корректность имён полей (**KeyError** при неизвестном ключе), обновляет копию словаря, валидирует результат и сохраняет изменения. Возвращает True, если студент найден, и False иначе.
```python
def update_student(path, fio, **fields) -> bool:
    """Обновляет указанные поля первой найденной записи по ФИО и валидирует результат."""
    for k in fields.keys():
        if k not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле: {k}")
    students = load_students(path)
    for i, student in enumerate(students):
        if student["fio"] == fio:
            kopia = student.copy()
            kopia.update(fields)

            if "gpa" in fields:
                if type(kopia["gpa"]) != bool and type(kopia["gpa"]) == int:
                    kopia["gpa"] = float(kopia["gpa"])
            validate_student(kopia)
            students[i] = kopia
            save_students(path, students)
            return True
    return False
```
#### Команды запуска и результат в терминале:
```bash
python -m src.lab9.cli_students update --fio "Сидоров Максим" --gpa 4.5
```
![](../../images/lab9/not_find.png)
---

```python
python -m src.lab9.cli_students update --fio "Иванов Иван Иванович" --group БИВТ-26-6-2 --gpa 4.8
```
![](../../images/lab9/update_terminal.png)

---

### Функция `remove_student(path, fio)`:
Удаляет из базы все записи с точным совпадением `fio`, перезаписывает файл и возвращает количество удалённых строк.
```python
def remove_student(path, fio) -> int:
    """Удаляет все записи с указанным ФИО и возвращает количество удалённых строк."""
    rows = load_students(path)
    keep = [r for r in rows if r["fio"] != fio]
    save_students(path, keep)
    remove = len(rows) - len(keep)
    return remove
```
#### Команда запуска и результат в терминале:
```bash
python -m src.lab9.cli_students remove --fio "Петрова Анна Сергеевна"
```
![](../../images/lab9/remove_terminal.png)

---

## Задание B: Консольная утилита `src/lab9/cli_students.py`

### Код модуля `cli_students.py`:
Реализует CLI-интерфейс на базе `argparse` с общим параметром `--db` и подкомандами **add, list, find, remove, update**. Ошибки валидации перехватываются, выводятся в `sys.stderr` и завершают программу с кодом возврата `1`.
```python
import argparse
import sys
from src.lab9.group import add_student, list_students, find_students, remove_student, update_student
from src.lab8.models import format_student, make_student


def main() -> int:
    """Разбирает аргументы командной строки и выполняет выбранную CRUD-операцию."""
    parser = argparse.ArgumentParser(description="Управление базой студентов")
    parser.add_argument("--db", default="data/lab9/students.csv", help="Путь к CSV-файлу")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add = subparsers.add_parser("add", help="Добавить студента")
    add.add_argument("--fio", dest="fio", required=True, help="ФИО")
    add.add_argument("--birthdate", dest="birthdate", required=True, help="День рождения")
    add.add_argument("--group", dest="group", required=True, help="Группа")
    add.add_argument("--gpa", dest="gpa", required=True, type=float, help="GPA")

    lst = subparsers.add_parser("list", help="Список студентов")
    lst.add_argument("--sort", choices=("fio", "gpa"), help="Сортировка по ФИО или GPA")

    find = subparsers.add_parser("find", help="Поиск студента")
    find.add_argument("--q", required=True, help="Подстрока ФИО, по которой ищет")

    remove = subparsers.add_parser("remove", help="Удаление студента по ФИО")
    remove.add_argument("--fio", dest="fio", required=True, help="fio, по которому удалять студента")

    update = subparsers.add_parser("update", help="Обновление данных студента")
    update.add_argument("--fio", dest="fio", required=True, help="ФИО")
    update.add_argument("--gpa", dest="gpa", type=float, help="GPA")
    update.add_argument("--group", dest="group", help="Группа")
    update.add_argument("--birthdate", dest="birthdate", help="Дата рождения")

    args = parser.parse_args()

    try:
        if args.command == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            for student in students:
                print(format_student(student))

        elif args.command == "find":
            stu = find_students(args.db, args.q)
            for r in stu:
                print(format_student(r))

        elif args.command == "remove":
            removed = remove_student(args.db, args.fio)
            print(f"Удалено: {removed}")

        elif args.command == "update":
            fields = {}
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if args.group is not None:
                fields["group"] = args.group
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            found = update_student(args.db, args.fio, **fields)
            print("Запись обновлена" if found else "Студент не найден")

        return 0

    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

---

## Итоговый файл `data/lab9/students.csv`

```csv
fio,birthdate,group,gpa
Иванов Иван Иванович,2007-10-10,БИВТ-26-6-2,4.8
```

