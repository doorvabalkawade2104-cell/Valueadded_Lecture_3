from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="doorva2104",
        database="student"
    )


@app.get("/")
def home():
    return {"message": "Hello"}

@app.get("/health")
def health():
    return {"message": "I am fine"}

@app.post("/students")
def create_student(student: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (student.name, student.email, student.course)

    cursor.execute(query, values)
    connection.commit()

    student_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return {
        "message": "Student added successfully",
        "id": student_id
    }

@app.get("/students")
def get_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return students

@app.put("/students/{id}")
def update_student(id: int, student: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (id,)
    )

    result = cursor.fetchone()

    if result is None:
        cursor.close()
        connection.close()
        return {"error": "Student not found"}

    query = """
    UPDATE students
    SET name = %s, email = %s, course = %s
    WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.course,
        id
    )

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return {"message": "Student updated successfully"}
@app.delete("/students/{id}")

def delete_student(id: int):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (id,)
    )

    result = cursor.fetchone()

    if result is None:
        cursor.close()
        connection.close()
        return {"error": "Student not found"}

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (id,))
    connection.commit()

    cursor.close()
    connection.close()

    return {"message": "Student deleted successfully"}