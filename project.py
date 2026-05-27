


print("===== EXAM RESULT MAKER =====")

#Student details
name = input("Enter student name: ")
roll = input("Enter roll number: ")

#Subject marks
math = int(input("Enter math marks: "))
science = int(input("Enter science marks: "))
english = int(input("Enter english marks: "))
computer = int(input("Enter computer marks: "))
history = int(input("Enter history marks: "))

#Total and Percentage
total = math + science + english + computer + history
percentage = total / 5

# Grade Calculation
if percentage >= 90:
 grade = "A+"
elif percentage >= 75:
 grade = "A"
elif percentage >= 60:
 grade = "B"
elif percentage >= 40:
 grade = "C"
else:
  "Fail"

#Pass/Fail Status
if math < 35 or science < 35 or english < 35 or computer < 35 or history < 35:
 result = "Fail"
else:
  result = "Pass"

# Display Result
print("\n=====RESULT CARD=====")
print("Student Name:",name)
print("Roll Number:",roll)

print("\nMarks")
print("Maths :", math)
print("Science :",science)
print("English :",english)
print("Computer :", computer)
print("History :", history)

print("\nTotal Marks:",total)
print("Percentage :",round(percentage,2),"%")
print("Grade  :",grade)
print("Result  :",result)