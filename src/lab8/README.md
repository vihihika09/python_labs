# ЛР8 — Модель данных без классов: запись Student как словарь, валидация и сериализация

## Структура записи `Student`
Модель студента представлена в виде словаря (`dict`) с фиксированным набором ключей, заданным константой `STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")`:
* **fio** (str) — ФИО студента, непустая строка;
* **birthdate** (str) — дата рождения в формате `YYYY-MM-DD` (существующая дата, не в будущем);
* **group** (str) — учебная группа (например, `БИВТ-25-6-15`), непустая строка;
* **gpa** (float) — средний балл в диапазоне 0 <= gpa <= 5 (целые числа `int` приводятся к `float`).

---

## Задание A: Модуль `src/lab8/models.py` с моделью и валидацией

### Импорты и константа:
```python
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")
```
---

### Функция `validate_student(rec: dict) -> None`:
1. Проверяет, что переданный объект является словарём  
2. Содержит строго ключи из `STUDENT_FIELDS` (без пропусков и лишних полей)  
3. Строки fio и group не пустые после **.strip()**  
4. Дата **birthdate** корректно разбирается через `date.fromisoformat()` и не находится в будущем  
5. **gpa** — число (`int` или `float`, но не `bool`) от `0` до `5`.  
**При любом нарушении выбрасывает `ValueError`.**

```python
def validate_student(rec: dict) -> None:
    
    if not isinstance(rec,dict):
        raise ValueError ('rec is not dict')
    
    if set(rec)!=set(STUDENT_FIELDS):
        raise ValueError('не совпадение ключей словаря со множеством')
    
    if isinstance(rec['fio'], str):
        if len(rec['fio'].strip())==0:
            raise ValueError ('not fio')
    else:
        raise ValueError ('fio is not str')
    
    if isinstance(rec['group'], str):
        if len(rec['group'].strip())==0:
            raise ValueError (' not group')
    else:
        raise ValueError ('group is not str')
    
    if not isinstance(rec['birthdate'],str):
        raise ValueError('bithdate is not str')
    try:
        data=date.fromisoformat(rec["birthdate"])
    except:
        raise ValueError ('неверный формат даты (YYYY-MM-DD)')
    if data> date.today():
        raise ValueError('неверная дата')
        
    if not isinstance(rec['gpa'],bool) and isinstance(rec['gpa'],(int,float)):
        
        if not 0<=rec['gpa']<=5:
            raise ValueError ('неверное значение group')
    else:
        raise ValueError ('неверный тип gpa')
```
---

### Функция `make_student(fio, birthdate, group, gpa) -> dict`:
Функция-конструктор: проверяет тип `gpa`, приводит его к `float`, собирает словарь по ключу-значению и прогоняет его через validate_student(rec).
```python
def make_student(fio, birthdate, group, gpa):
    if isinstance(gpa,bool):
        raise ValueError ('неверный тип gpa')
    if isinstance(gpa,(int,float)):
        gpa=float(gpa)
    rec={'fio': fio,'birthdate': birthdate,'group': group,'gpa':gpa}
    validate_student(rec)
    return rec
```
---

### Функция `student_age(rec: dict, today=None) -> int`:
Вычисляет количество полных лет студента `today`, учитывая, наступил ли уже день рождения в текущем году.
```python
def student_age(rec: dict, today=None) -> int:
    validate_student(rec)
    if today==None:
        today = date.today()
    data=date.fromisoformat(rec['birthdate'])
    age=today.year-data.year
    if (today.month,today.day)<(data.month,data.day):
        return age-1
    return age
```
---

### Функция `format_student(rec: dict) -> str`:
Формирует строку красивого вывода с фамилией, инициалами, группой, возрастом и средним баллом до двух знаков после запятой. Обрабатывает ФИО как с отчеством, так и без него.
```python
def format_student(rec: dict) -> str:
    validate_student(rec)

    fio = rec["fio"].split()
    fam = fio[0][0].upper()+fio[0][1:]
    init = ""
    for i in fio[1:]:
        init += i[0].upper() + "."

    if init:
        name = f"{fam} {init}"
    else:
        name = fam

    age = student_age(rec)

    return f"{name} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"
```
---

### Функция `student_to_dict(rec: dict) -> dict` и `student_from_dict(d: dict) -> dict`:

* `student_to_dict` проверяет запись и возвращает её независимую копию, чтобы исходный словарь нельзя было случайно изменить извне.
* `student_from_dict`: забирает из входного словаря только нужные поля из `STUDENT_FIELDS` (отбрасывая лишние ключи), приводит целочисленный `gpa` к `float` и проверяет итоговую запись через `validate_student`.
```python
def student_to_dict(rec: dict) -> dict:
    validate_student(rec)
    return rec.copy()


def student_from_dict(d: dict) -> dict:
    if not isinstance(d,dict):
        raise ValueError ('D is not dict')
    
    rec = {}
    for k in STUDENT_FIELDS:
        if k not in d:
            raise ValueError(f"В словаре не хватает обязательного поля: {k}")
        rec[k] = d[k]
    
    if isinstance(rec["gpa"], str):
        try:
            rec["gpa"] = float(rec["gpa"].strip())
        except ValueError:
            raise ValueError("некорректное числовое значение gpa")
    elif isinstance(rec["gpa"], int) and not isinstance(rec["gpa"], bool):
        rec["gpa"] = float(rec["gpa"])
        
    validate_student(rec)
    return rec
```

---

## Задание B: Модуль `src/lab8/serialize.py` с сериализацией в JSON

### Обработка битых записей
В функции `students_from_json` выбрана строгая политика **`strict`**: при обнаружении первой некорректной записи программа прерывает чтение и выбрасывает `ValueError`. Это гарантирует, что в программу не попадут неполные или ошибочные данные.

### Код модуля `serialize.py` и запуск:
```python
import json
from pathlib import Path
from src.lab8.models import student_from_dict, student_to_dict, make_student, format_student


def students_to_json(students, path):
    data=[student_to_dict(di) for di in students]
        
    json_file=Path(path)
    
    with open(json_file,'w',encoding='utf-8') as f:
        json.dump(data,f,ensure_ascii=False,indent=2)


def students_from_json(path) -> list[dict]:
    with open(Path(path),'r',encoding='utf-8') as f:
        data=json.load(f)
        if not isinstance(data,list):
            raise ValueError('DATA not LIST')
        ans=[]
        for i,lin in enumerate(data,start=1):
            try:
                correct=student_from_dict(lin)
                ans.append(correct)
            except ValueError as e:
                raise ValueError(f"Запись #{i}: {e}")
                
        return ans


if __name__=='__main__':
    student1 = make_student("Кузьмин Антон Николаевич", "2008-10-06", "БИВТ-25-6-15", 4.1)
    student2 = make_student("Владыкин Андрей Витальевич", "2007-03-18", "БИВТ-25-6-9", 3.5)
    students = [student1, student2]

    students_to_json(students, "data/lab8/students_output.json")
    
    
    students = students_from_json("data/lab8/students_input.json")
    for student in students:
        print(format_student(student))

    for student in students_from_json("data/lab8/students_bad.json"):
        print(format_student(student))
```

---

## Примеры JSON до и после преобразования

### Входной файл `data/lab8/students_input.json`:
Содержит корректные записи:
```json
[
  {
    "fio": "Иванов Сергей Захарович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-6",
    "gpa": 4
  },
  {
    "fio": "Романова Анна Сергеевна",
    "birthdate": "2006-11-03",
    "group": "БИВТ-26-4-2",
    "gpa": 4.85
  },
  {
    "fio": "Акименко Максим",
    "birthdate": "2008-01-25",
    "group": "БИВТ-26-6-1",
    "gpa": 3.5
  }
]
```

### Выходной файл `data/lab8/students_output.json`:
После выполнения:
``` python
if __name__=='__main__':
    student1 = make_student("Кузьмин Антон Николаевич", "2008-10-06", "БИВТ-25-6-15", 4)
    student2 = make_student("Владыкин Андрей Витальевич", "2007-03-18", "БИВТ-25-6-9", 3.5)
    students = [student1, student2]

    students_to_json(students, "data/lab8/students_output.json")
```
В файле `data\lab8\students_output.json` целочисленный `gpa` приведён к типу `float` (`4.0`) 
```json
[
  {
    "fio": "Кузьмин Антон Николаевич",
    "birthdate": "2008-10-06",
    "group": "БИВТ-25-6-15",
    "gpa": 4.0
  },
  {
    "fio": "Владыкин Андрей Витальевич",
    "birthdate": "2007-03-18",
    "group": "БИВТ-25-6-9",
    "gpa": 3.5
  }
]
```

### Файл с битыми записями `data/lab8/students_bad.json`:
Во второй записи указана несуществующая дата `"2007-02-30"`, в третьей — средний балл `6.2` вне диапазона `0-5`. При чтении срабатывает политика `strict` и выбрасывается ошибка на записи #2:
```json
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  },
  {
    "fio": "Суриков Алексей Олегович",
    "birthdate": "2007-02-30",
    "group": "БИВТ-26-6-1",
    "gpa": 3.9
  },
  {
    "fio": "Козлова Мария Дмитриевна",
    "birthdate": "2006-08-19",
    "group": "БИВТ-26-6-2",
    "gpa": 6.2
  }
]
```
#### Результат запуска в терминале функций модуля models
![](../../images/lab08/models.png)
---  
#### Результат запуска в терминале **students_from_json**
![](../../images/lab08/students_from_json.png)
---
#### Ошибки запуска **students_from_json** с данными из битого файла **students_bad.json**
![](../../images/lab08/ошибки.png)