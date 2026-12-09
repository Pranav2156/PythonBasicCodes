from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Student Class
class Student(BaseModel):
    roll_no: int
    name: str
    std: int
    marks: float


# List to store students
students = []


# CREATE
@app.post("/students")
def add_student(student: Student):
    for s in students:
        if s.roll_no == student.roll_no:
            return {"message": "Student already exists"}

    students.append(student)
    return {"message": "Student added successfully"}


# READ
@app.get("/students")
def get_students():
    return students


# READ - Search by roll number
@app.get("/students/{roll_no}")
def get_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            return s

    return {"message": "Student not found"}


# UPDATE
@app.put("/students/{roll_no}")
def update_student(roll_no: int, student: Student):
    for i in range(len(students)):
        if students[i].roll_no == roll_no:
            students[i] = student
            return {"message": "Student updated successfully"}

    return {"message": "Student not found"}


# DELETE
@app.delete("/students/{roll_no}")
def delete_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            students.remove(s)
            return {"message": "Student deleted successfully"}

    return {"message": "Student not found"}
