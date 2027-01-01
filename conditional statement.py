# #coditional statements
# light=(input("light:"))
# if (light =="red"):
#     print("stop")#the gap is called as a indentataion
# elif (light=="yellow"):
#     print("look")
# elif (light=="green"):
#     print("start")
# else:
#     print("light is broken")

# #single line if else statement
# food=input("food:")
# eat="yes" if food=="cake" else "no"
# print (eat)

# #we can use  or coditions in this statemrnts
# food=input("food:")
# eat="yes" if food=="cake" or food=="ice cream" else "no"
# print (eat)

# #clever if else stateement
# age=int(input("age:"))
# vote="yes" if age>=18 else "no"
# print(vote)

# #nesting==if ke andar if
# age =34
# if (age>=18):
#     if (age>=80):
#         print("cannot drive")
#     else:
#         print("can drive")
# else:
#     print("cannot drive")


# #1)wap to check if a number entered by the user odd or even
# num=int(input("enter the number:"))
# if num %2!=0:
#     print("num is odd")
# else:
#     print("num is even")

#2)wap to find the greatest of 3 number enttered by the user
# num1=int(input("enter the number1:"))
# num2=int(input("enter the number2:"))
# num3=int(input("enter the number3:"))

# if num1>num2 and num1>num3:
#     print(num1)
# elif num2>num1 and num2>num3:
#     print(num2)
# else:
#     print(num3)

#3)wap to check if a number is a multiple of 7 or not

x=int(input("enter the number3:"))
if (x%7==0):
    print("multiple of seven")
else:
    print("no")