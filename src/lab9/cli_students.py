import argparse
import csv
import sys
from src.lab9.group import add_student, list_students, find_students, remove_student, update_student 
from src.lab8.models import format_student, make_student

def main():
    """Разбирает аргументы командной строки и выполняет выбранную CRUD-операцию."""
    parser = argparse.ArgumentParser(description="Управление базой студентов")
    parser.add_argument("--db", default="data/lab9/students.csv", help="Путь к CSV-файлу")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    add = subparsers.add_parser("add", help="Добавить студента")
    add.add_argument("--fio", dest="fio", required=True, help="ФИО")
    add.add_argument("--birthdate", dest="birthdate", required=True, help="День рождения")
    add.add_argument("--group", dest="group", required=True, help="Группа")
    add.add_argument("--gpa", dest="gpa", required=True, type=float, help="GPA")
    
    lst=subparsers.add_parser('list',help='Список студентов')
    lst.add_argument("--sort", choices=("fio", "gpa"), help="Сортировка по ФИО или GPA")
    
    find=subparsers.add_parser('find',help='Поиск студента')
    find.add_argument('--q',required=True,help="Подстрока ФИО, по которой ищет")
    
    remove=subparsers.add_parser('remove',help='Удаление студента по ФИО')
    remove.add_argument('--fio',dest='fio',required=True,help='fio, по которому удалять студента')
    
    update=subparsers.add_parser('update',help="Обновление данных студента")
    update.add_argument("--fio", dest="fio", required=True, help="ФИО")
    update.add_argument("--gpa", dest="gpa",type=float, help="GPA")
    update.add_argument("--group", dest="group", help="Группа")
    update.add_argument("--birthdate", dest="birthdate", help="Дата рождения")
    
    args= parser.parse_args()
    
    try:
        if args.command == "add":
            student=make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            
        elif args.command == "list":
            students=list_students(args.db, sort_by=args.sort)
            for student in students:
                print(format_student(student))
                
        elif args.command == "find":
            stu=find_students(args.db, args.q)
            for r in stu:
                print(format_student(r))
                
        elif args.command == "remove":
            removed = remove_student(args.db, args.fio)
            print(f"Удалено: {removed}")
            
        elif args.command == "update":    
            fields={}
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if args.group is not None:
                fields["group"] = args.group
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            found = update_student(args.db, args.fio, **fields)
            print('Запись обновлена' if found else 'Студент не найден')
        
        return 0
    
    except (ValueError, KeyError) as e:
        (print(f"Ошибка: {e}", file=sys.stderr))
        return 1
    
    
if __name__ == "__main__":
    sys.exit(main())