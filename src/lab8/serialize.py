import json
from src.lab8.models import student_from_dict,student_to_dict,make_student,format_student
from pathlib import Path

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
    student1 = make_student("Кузьмин Антон Николаевич", "2008-10-06", "БИВТ-25-6-15", 4)
    student2 = make_student("Владыкин Андрей Витальевич", "2007-03-18", "БИВТ-25-6-9", 3.5)
    students = [student1, student2]

    students_to_json(students, "data/lab8/students_output.json")
    
    
    # students = students_from_json("data/lab8/students_input.json")
    # for student in students:
    #     print(format_student(student))

    for student in students_from_json("data/lab8/students_bad.json"):
        print(format_student(student))