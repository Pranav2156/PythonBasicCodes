# Store basic information of a student using a dictionary
student_info = {
    "Name": "Pranav",
    "Age": 20,
    "Branch": "Information Technology"
}

print("Student Details:", student_info)
print("Student's age is:", student_info["Age"])


# Created a dictionary to store product prices
products = {
    "Laptop": 50000,
    "Mouse": 1000,
    "Keyboard": 2000
}

print("Mouse costs:", products["Mouse"])

# Modify the price of the keyboard
products["Keyboard"] = 2200
print("Updated keyboard price:", products["Keyboard"])


# Function to determine the grade based on marks
def calculate_grade(marks):
    if marks >= 0 and marks <= 100:
        if marks >= 90:
            print("Grade A - Excellent performance! Marks:", marks)
        elif marks >= 75:
            print("Grade B - Good performance! Marks:", marks)
        elif marks >= 50:
            print("Grade C - Passed with marks:", marks)
        else:
            print("Failed! You need at least 50 marks to pass.")
    else:
        print("Invalid marks! Please enter a value between 0 and 100.")


score = int(input("Enter student's marks: "))
calculate_grade(score)


# Function to reverse an integer
def reverse_number(num):
    reversed_num = 0

    while num != 0:
        last_digit = num % 10
        num = num // 10
        reversed_num = reversed_num * 10 + last_digit

    return reversed_num


n = int(input("Enter an integer: "))
result = reverse_number(n)

print("Number after reversal:", result)
