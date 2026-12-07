from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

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


def make_student(fio, birthdate, group, gpa):
    if isinstance(gpa,bool):
        raise ValueError ('неверный тип gpa')
    if isinstance(gpa,(int,float)):
        gpa=float(gpa)
    rec={'fio': fio,'birthdate': birthdate,'group': group,'gpa':gpa}
    validate_student(rec)
    return rec

def student_age(rec: dict, today=None) -> int:
    validate_student(rec)
    if today==None:
        today = date.today()
    data=date.fromisoformat(rec['birthdate'])
    age=today.year-data.year
    if (today.month,today.day)<(data.month,data.day):
        return age-1
    return age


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


if __name__ == '__main__':
    student_1 = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
    student_age_now = student_age(student_1)
    student_copy = student_to_dict(student_1)
    data = {"fio": "Петров Пётр Петрович", "birthdate": "2008-03-26", "respect": "got it", "group": "БИВТ-26-6-6", "gpa": 3.5}
    student_2 = student_from_dict(data)
    
    print(f'''
    Примермы работы функций "models.py":
    
    make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3) -> {student_1}
    student_age(student_1) -> {student_age_now}
    student_to_dict(student_1) -> {student_copy}
    data = {{"fio": "Петров Пётр Петрович", "birthdate": "2008-03-26", "respect": "got it", "group": "БИВТ-26-6-6", "gpa": 3.5}}
    student_from_dict(data) -> {student_2}
    format_student(student_2) -> {format_student(student_2)}
    ''')