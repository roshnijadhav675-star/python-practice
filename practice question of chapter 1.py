# #1)write a program to input two numbers from users and perfrom sum of both
# a=int(input("enter number 1:"))
# b=int(input("enter number 2:"))
# sum=a+b
# print("sum of two numbers is:",sum)

# #2)wap to input of a square and print its area
# side1=int(input("enter side1:"))
# side2=int(input("enter side2:"))
# area=side1*side2
# print("area od square is:",area)

# #3)wap to input 2 floating point numbers and print there average
# q=float(input("enter q:"))
# p=float(input("enter p :"))
# avg=((q+p)/2)
# print(avg)

# #4) wap to input 2 int numbers a and b print true if a is greater that or eqal to b .if not print false
# a=int(input("enter number 1:"))
# b=int(input("enter number 2:"))
# if (a>=b):
#     print("true")
# else:
#     print("false")

# #5)Take your name, age and city as input and print them.
# name=(input("enter your name:"))
# age=int(input("enter youe age:"))
# city=(input("enter your city"))
# print(name)
# print(age)
# print(city)

# #6)Take two numbers and print their sum, difference,multiplication and division.
# a=int(input("enter number 1:"))
# b=int(input("enter number 2:"))
# print("sum=",a+b)
# print("diff=",a-b)
# print("product=",a*b)
# print("division=",a/b)

# #8)Q1. Student Performance Analyzer Take five subject marks as input. Calculate total, percentage, average, pass/fail and grade. A student passes only if every subject has at least 35 marks.

# sub1 = int(input("Enter marks of subject 1: "))
# sub2 = int(input("Enter marks of subject 2: "))
# sub3 = int(input("Enter marks of subject 3: "))
# sub4 = int(input("Enter marks of subject 4: "))
# sub5 = int(input("Enter marks of subject 5: "))

# # Calculate total
# total_marks = sub1 + sub2 + sub3 + sub4 + sub5

# # Calculate percentage and average
# percentage = (total_marks / 500) * 100
# average = total_marks / 5

# print("Total Marks =", total_marks)
# print("Percentage =", percentage, "%")
# print("Average =", average)

# # Check pass or fail
# if sub1 >= 35 and sub2 >= 35 and sub3 >= 35 and sub4 >= 35 and sub5 >= 35:
#     print("Result = Pass")

#     # Calculate grade
#     if percentage >= 90:
#         print("Grade = A")
#     elif percentage >= 75:
#         print("Grade = B")
#     elif percentage >= 60:
#         print("Grade = C")
#     else:
#         print("Grade = D")
# else:
#     print("Result = Fail")
#     print("Grade = F")

# """Question: Write a Python program that takes two numbers and an operator from the user, then performs the correct operation.

# Requirements:
# 1. Take two numbers as input.
# 2. Take an operator (+, -, *, /, %, //, **).
# 3. Use if, elif, and else to perform the operation.
# 4. If the user enters an invalid operator, print "Invalid Operator".
# 5. If the user divides by zero, print "Cannot divide by zero"."""

# a=int(input("enter num1 :"))
# b=int(input("enter num2:"))

# operator=(input("enter operator : +, -, *, /, %, //, **"))

# if operator == "+":
#     print (a+b)
# elif operator =="-":
#     print(a-b)
# elif operator =="*":
#     print(a*b)
# elif operator == "/":
#     print(a/b)
# elif operator == "%":
#     print (a%b)
# elif operator == "//":
#     print(a//b)
# elif operator == "**":
#     print(a**b)
# else:
#     print("invalid operator")

"""Your task
Create a Python program that takes student information and calculates academic performance, eligibility, scholarship and fees.
Part 1: Student Information
Take the following inputs:
- Student name
- Age
- City
- Roll number
- Five subject marks (each out of 100)
- Attendance percentage
- Number of backlogs
- Annual college fees
Part 2: Basic Calculations
Calculate and display:
- Total marks
- Percentage
- Average marks
- Remaining attendance percentage
- Total fees after discount
Part 3: Result System
- If every subject has at least 35 marks → Pass.
- Otherwise → Fail.
- Grade:
  - 90–100: A
  - 75–89: B
  - 60–74: C
  - 35–59: D
  - Fail: F
Part 4: Attendance Eligibility
- 75% or above → Eligible.
- 60–74% → Warning.
- Below 60% → Not eligible.
Part 5: Scholarship System
- Percentage 90+ and no backlogs → 50% scholarship.
- Percentage 80+ and no backlogs → 25% scholarship.
- Percentage 70+ and no backlogs → 10% scholarship.
- Otherwise → No scholarship.
Part 6: Placement Eligibility
- Age 18 or above.
- CGPA equivalent (percentage / 9.5) at least 7.
- No backlogs.
- Attendance at least 75%.
Print whether the student is eligible for placement training.
Part 7: Discount Calculator
Apply the scholarship discount to annual college fees and calculate the final amount."""

print("////////////////////////student information////////////////////")
#task 1 taking input
Student_name=(input("Enter name of student:"))
Age=int(input("Enter the age:"))
City=(input("Enter the city:"))
Roll_number=int(input("Enter the roll number:"))
# Five subject marks (each out of 100)
sub1 = int(input("Enter marks of subject 1: "))
sub2 = int(input("Enter marks of subject 2: "))
sub3 = int(input("Enter marks of subject 3: "))
sub4 = int(input("Enter marks of subject 4: "))
sub5 = int(input("Enter marks of subject 5: "))
Attendance_percentage=int(input("Enter percentage of attendance:"))
Number_of_backlogs=int(input("Enter number of backlogs:"))
Annual_college_fees=int(input("Enter collage fees:"))


# #Calculate and display:
# - Total marks
# - Percentage
# - Average marks
# - Remaining attendance percentage
# - Total fees after discount



  
