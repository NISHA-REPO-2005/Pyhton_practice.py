marks = int(input("Enter student's marks: "))
if marks >= 90:
    grade = "A"
elif 90 > marks >= 80:
    grade = "B"
elif 80 > marks >= 70:
    grade = "C"
elif 70 > marks:
    grade = "D"

print("Your grade is: ", grade)