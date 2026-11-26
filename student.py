
# Student Performance Calculator

print("STUDENT PERFORMANCE CALCULATOR")

name = input("Enter student name: ")

mark1 = float(input("Enter subject 1 marks: "))
mark2 = float(input("Enter subject 2 marks: "))
mark3 = float(input("Enter subject 3 marks: "))

total = mark1 + mark2 + mark3
percentage = total / 3

print("\n----- RESULT -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage)

if mark1 >= 35 and mark2 >= 35 and mark3 >= 35:
    print("Result: PASS")

    if percentage >= 90:
        print("Grade: A")
    elif percentage >= 75:
        print("Grade: B")
    elif percentage >= 60:
        print("Grade: C")
    else:
        print("Grade: D")
else:
    print("Result: FAIL")
