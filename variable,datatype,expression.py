#variables
name="Roshni Jadhav"#string
clas = 10 #integer
percentage=90.5 #decimal
old=False #boolean
sample=None #none

print("my class is",percentage)
print("my percentage is",clas)

#datatypes
print(type(name))#it tels the type of variable
print(type(clas))
print(type(percentage))
print(type(old))
print(type(sample))

#print sum
a=10
b=20
sum=a+b
print(sum)

#imp:python is a implicit language we dont want to declare the datatype for varables

#expressions executions
#1)we can operate strings and numeric values together using *
a="sai"
b=4
d="rutuja"
c=((a*b)+d)#agar koi bhi string agar numeric value se multiply gogi to output utn he bar repeate hoga
print(c)

#2)if we want to operate the string and string so use +
village="dornali"
city="csn"
p=3
print((village+city)*p)#concatenation of string it mean addition of two string

#3)numric values can be operated using +,-,*,/,//,%,**
q=10
r=20
s=21
n=(q*r+s)
print(n)

#4)if we operate the numeric value and float then the output will be float
mobile=100
phone=10.2
c=mobile*phone
print(c)

#5)floor gives closest integer which is lesser than or eqal to the float value
a,b=12,5
c=a//b #round off the value to the nearest integer
print(c)
#which work floor do in mathematics that like same in python integer diivision do //

#6)the output is negative if the denominator is negative
a=10
b=-22
c=a//b
print(c)

#taking input from user
#string
name=input("name=")
print(name)
#integer
age=int(input("my age is:"))
print(age)
#float
percentage=float(input("my percentage is:"))
print(percentage)

#taking input from user and performing operations
num1=int(input("enter first number:"))
print("wellcome",num1)
