class Student:
    def __init__(self,name,roll_number,marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def display(self):
        print("Name:",self.name)
        print("Roll No:",self.roll_number)
        print("Marks:",self.marks)
        print()
class StudentManagementSystem:
    def __init__(self):
        self.studentList = []

    def add_student(self,name,roll_number,marks):
        student= Student(name,roll_number,marks)
        self.studentList.append(student)
        return True

    def displayStudents(self):
        for student in self.studentList:
            student.display()

    def findStudent(self,roll_no):
        for student in self.studentList:
            if student.roll_number == roll_no:
                return student


def main():
    system = StudentManagementSystem()
    system.add_student("Sahil",14,50)
    system.add_student("Pranav",13,90)
    student = system.findStudent(13)
       
    if student:
        student.display()
    else:
        print("Student not found")

main()
