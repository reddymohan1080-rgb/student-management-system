import json
from src.student import Student

class StudentManager:
    def __init__(self, data_file):
        self.data_file=data_file
        self.students={}
        self.load_students()

    def load_students(self):
        try:
            with open(self.data_file, "r") as file:
                data=json.load(file)
                for sid, details in data.items():
                    self.students[sid]=Student(
                        sid,
                        details["name"],
                        details["marks"]
                    )
        except FileNotFoundError:
            self.students={}

    def save_students(self):
        with open(self.data_file, "w") as file:
            json.dump(
                {sid: student.to_dict() for sid, student in self.students.items()},
                file,
                indent=4
            )
            
    def add_student(self, student_id, name, marks):
        if student_id in self.students:
            return False
        self.students[student_id]=Student(student_id, name, marks)
        self.save_students()
        return True

    def remove_student(self, student_id):
        if student_id not in self.students:
            return False
        del self.students[student_id]
        self.save_students()
        return True

    def get_student(self, student_id):
        return self.students.get(student_id)

    def list_students(self):
        return self.students.values()