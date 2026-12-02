import mariadb
from mariadb import Error

connection = None
cursor = None
try:
    connection = mariadb.connect(
        host = "localhost",
        user = "root",
        password = "",
        database = "EmployeeDB"
    )

    print("Connected Successfully")
    cursor = connection.cursor()
    insert_query = """INSERT INTO Employees
(FirstName, LastName, Email, Salary, Gender, DepartmentID)
VALUES('Pranav','Patil','pranav@gmail.com',700000,'M',2)"""
    cursor.execute(insert_query)
    cursor.execute("Select * from Employees")

    for row in cursor:
        print(row)

except Error as e:
    print("Error Occurred:",e)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()

    print("Maria Connection is closed")

