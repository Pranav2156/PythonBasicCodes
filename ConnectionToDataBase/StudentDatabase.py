import mariadb
from mariadb import Error

connection = None
cursor = None

try:
    connection = mariadb.connect(
        host = "localhost",
        user = "",
        password = "",
        database = "University_DB"
    )
    print("Connection Success")
    cursor = connection.cursor()
    # update = "update student set student_name = 'Sahil' where student_id = 114;"
    # update = "DELETE from student where student_id = 115;"
    # update = "DELETE from Enrollments  where student_id = 115;"
    #
#     update = """select s.student_name,c.course_name,e.marks
# from student s
# join Enrollments e 
# on s.student_id = e.student_id 
# join courses c 
# on c.course_id = e.course_id ;"""
#     update = """select dept_id,count(*) as TotalStudents
# from student 
# group by dept_id 
# """
    update = """select course_id,avg(marks) 
from Enrollments 
group by course_id 
having Avg(marks) > 80"""
    
    cursor.execute(update)

    # display = "Select * from student"
    # cursor.execute(display)
    result = cursor.fetchall()

    for row in result:
        print(row)

    connection.commit()

except Error as e:
    print("Error:",e)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()

    print("Connection Closed")
