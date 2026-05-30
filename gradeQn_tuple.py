# Write a program to count number of students with the "A" grade in the following tuple. ["C", "D", "A", "A", "B", "B", "A"]...
# Store the above values in a list and sort them from "A" to "D".
grade = ("C", "D", "A", "A", "B", "B", "A")
print(grade.count("A"))

grade_list = list(grade)
print(grade_list)
grade_list.sort()
print(grade_list)

