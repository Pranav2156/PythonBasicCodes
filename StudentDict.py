# student_dict = {"roll no ": 13, "name": "Pranav", "STD": 15, "Marks": 90,"Marks":100}
#
# print(student_dict)
#
# roll_no = student_dict["roll no "]
#
# print("Roll no is:", roll_no)
# print("Using Get function")
# roll_get = student_dict.get("roll_no")
# print("Roll no is:", roll_no)
#
# student_dict["college"] = "IIT"
# print(student_dict)
# print("Keys are:", student_dict.keys())
#
# for student_key in student_dict.keys():
#     print(student_key)
# for student_key in student_dict.values():
#     print(student_key)

Employee_dict = {
    "emp_id":1,
    "emp_name":"Jensen",
    "emp_dept":"IT",
    "emp_salary":10000,
    "emp_exp":2
}
print("Before add new key value pair")
print(Employee_dict)

Employee_dict["emp_joinDt"]=2024
print("After adding new key value pair")
print(Employee_dict)

print('\n')

print("Keys are\n")
for employee in Employee_dict.keys():
    print(employee)
print('\n')

print("Values are\n")
for employee in Employee_dict.values():
    print(employee)

print('\n')
print("Employee Department:",Employee_dict["emp_dept"])

