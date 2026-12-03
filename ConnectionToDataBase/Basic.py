import mariadb
from mariadb import Error

connection = None
cursor = None
try:
    connection = mariadb.connect(
        host = "localhost",
        user = "",
        password = "",
        database = "EmployeeDB"
    )

    print("Connected Successfully")
    cursor = connection.cursor()
#     insert_query = """INSERT INTO Employees
# (FirstName, LastName, Email, Salary, Gender, DepartmentID)
#    value(%s,%s,%s,%s,%s,%s);"""
#     values = [
#     ('Arjun', 'Reddy', 'arjun@gmail.com', 68000, 'M', 2),
#     ('Isha', 'Malhotra', 'isha@gmail.com', 75000, 'F', 3),
#     ('Dev', 'Kapoor', 'dev@gmail.com', 52000, 'M', 1),
#     ('Meera', 'Iyer', 'meera@gmail.com', 85000, 'F', 4),
#     ('Varun', 'Das', 'varun@gmail.com', 61000, 'M', 2),
#     ('Kavya', 'Rao', 'kavya@gmail.com', 57000, 'F', 5),
#     ('Aditya', 'Mishra', 'aditya@gmail.com', 78000, 'M', 3),
#     ('Riya', 'Chopra', 'riya@gmail.com', 64000, 'F', 1),
#     ('Nikhil', 'Pillai', 'nikhil@gmail.com', 92000, 'M', 4),
#     ('Tanya', 'Bose', 'tanya@gmail.com', 59000, 'F', 2)
# ]
    # cursor.executemany(insert_query,values)
    # query = "Update Employees set EmployeeID = 10 where FirstName = 'Sahil'"
    # cursor.execute(query)
    # delete = "Delete from Employees where FirstName = 'Sahil'"
    # cursor.execute(delete)
    # order = "Select * from Employees order by DepartmentID"
    # cursor.execute("Select * from Employees where DepartmentID = 5")
    # cursor.execute("Select * from Employees")
    join = """select E.EmployeeID,E.FirstName,E.LastName,EP.ProjectID,P.ProjectName from Employees E
join Employee_Project EP 
on E.EmployeeID = EP.EmployeeID 
join Projects P
on EP.ProjectID = P.ProjectID ;"""
    cursor.execute(join)

    result = cursor.fetchall()

    for row in result:
        print(row)

    connection.commit()

except Error as e:
    print("Error Occurred:",e)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()

    print("Maria Connection is closed")

