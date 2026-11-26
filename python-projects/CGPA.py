def get_grade(score):
    if score >= 70:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    else:
        return "F", 0


name = input("Enter your name")
print("Hello", name)
department = input("Enter your department")
print("Your department is", department)
num_courses = int(input("How many courses are you offering"))
print("Number of courses", num_courses)
total_units = 0
total_points = 0
for i in range(num_courses):
    course_code = input("Enter course code")
    credit_unit = int(input("Enter credit unit"))
    score = int(input("Enter score (0-100):"))
    while score < 0 or score > 100:
        print("Invalid score! Enter a number from 0 to 100.")
        score = int(input("Enter score (0-100):"))

    grade, grade_point = get_grade(score)
    print("Course:", course_code)
    print("Grade:", grade)
    print("Grade point", grade_point)
    total_units = total_units + credit_unit
    total_points = total_points + (credit_unit * grade_point)
gpa = total_points / total_units
print("Total Credit Units:", total_units)
print("Total Grade Points:", total_points)
print("GPA:", gpa)
if gpa >= 4.5:
    degree_class = "First Class"
elif gpa >= 3.5:
    degree_class = "Second Class Upper"
elif gpa >= 2.4:
    degree_class = "Second Class Lower"
elif gpa >= 1.5:
    degree_class = "Third Class"
else:
    degree_class = "Pass"
print("Class of Degree:", degree_class)

with open("result.txt", "w") as file:
    file.write("Name:" + name + "\n")
    file.write("Department:" + department + "\n")
    file.write("Total Credit Unit:" + str(total_units) + "\n")
    file.write("Total Grade Points: " + str(total_points) + "\n")
    file.write("GPA:" + str(gpa) + "\n")
    file.write("Class of Degree:" + degree_class + "\n")
print("Result saved to result.txt")
