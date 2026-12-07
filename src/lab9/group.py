import csv
from pathlib import Path
from src.lab8.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    """Создаёт CSV-файл с заголовком STUDENT_FIELDS, если файл ещё не существует."""
    path = Path(path)
    if not path.exists():
        with path.open("w", newline = "" , encoding = "utf-8") as f:
            w = csv.DictWriter(f, fieldnames = HEADER)
            w.writeheader()


def load_students(path):
    """Читает все записи из CSV-файла, проверяет заголовок и валидирует каждую строку."""
    path = Path(path)
    ensure_storage(path)
    rows = []
    with path.open('r',newline='',encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or list(reader.fieldnames) != list(STUDENT_FIELDS):
            raise ValueError ("Неверный или отсутствующий заголовок CSV")
        for row in reader:
            if None in row:
                raise ValueError('Лишние колонки в строке CSV')
            row=student_from_dict(row)
            rows.append(row)
    return rows


def save_students(path, students):
    """Валидирует список записей и перезаписывает CSV-файл целиком."""
    path = Path(path)
    ensure_storage(path)
    for row in students:
        validate_student(row)
    with path.open('w',newline='',encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)


def list_students(path, sort_by=None):
    """Возвращает список всех студентов, при необходимости сортируя по 'fio' или 'gpa'."""
    path=Path(path)
    students=load_students(path)
    if sort_by is None:
        return students
    if sort_by == "fio":
        return sorted(students,key=lambda r: r['fio'])
    if sort_by == 'gpa':
        return sorted(students,key=lambda r: r['gpa'])
    if sort_by not in (None, 'fio', 'gpa'):
        raise ValueError("неверное значение 'sort_by'")
    

def add_student(path, student):
    """Валидирует запись студента и добавляет её в конец CSV-хранилища."""
    validate_student(student)
    path=Path(path)
    students=load_students(path)
    students.append(student)
    save_students(path,students)


def find_students(path, substr):
    """Ищет записи студентов по подстроке в ФИО без учёта регистра и буквы 'ё'."""
    rows = load_students(path)
    ans=[]
    substr=substr.casefold().replace('ё','е')
    for student in rows:
        fio_right = student['fio'].casefold().replace('ё', 'е')
        if substr in fio_right:
            ans.append(student)
    return ans


def remove_student(path, fio):
    """Удаляет все записи с указанным ФИО и возвращает количество удалённых строк."""
    rows = load_students(path)
    keep = [r for r in rows if r["fio"] != fio]
    save_students(path, keep)
    remove=len(rows)-len(keep)
    return remove


def update_student(path, fio, **fields):
    """Обновляет указанные поля первой найденной записи по ФИО и валидирует результат."""
    for k in fields.keys():
        if k not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле: {k}")
    students=load_students(path)
    for i, student in enumerate(students):
        if student["fio"] == fio:
            kopia=student.copy()
            kopia.update(fields)
            
            if 'gpa' in fields:
                if type(kopia['gpa'])!=bool and type(kopia['gpa'])==int:
                    kopia['gpa']=float(kopia['gpa'])
            validate_student(kopia)
            students[i]=kopia
            save_students(path, students)
            return True # обновляется только первая найденная запись с таким ФИО 
    return False # студента с таким ФИО в базе вообще нет
