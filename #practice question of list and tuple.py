# #practice question of list and tuple

# #q1-Create and Display a List
# """
# Create a list containing marks of 5 subjects.
# Your program should:
# 1. Print the complete list.
# 2. Print the length of the list.
# 3. Print the first subject's marks.
# 4. Print the last subject's marks.
# 5. Print the type of the list."""

# marks=[90,98,95,92,91]
# #1. Print the complete list.
# print(marks)
# #2. Print the length of the list.
# print(len(marks))
# #3. Print the first subject's marks.
# print(marks[0])
# #4. Print the last subject's marks.
# print(marks[-1])
# #5. Print the type of the list.
# print(type(marks))

# #q2-
# # Add 50 at the end using append()
# numbers = [10, 20, 30, 40]
# print(numbers.append(50))
# print(numbers)
# #Insert 15 at index 1 using insert().
# print(numbers.insert(1,15))
# print(numbers)
# print(len(numbers))

# #q3
# numbers = [10, 20, 30, 40, 50, 20]
# #Remove the first occurrence of 20 using remove().
# numbers.remove(20)
# print(numbers)
# #Remove the element at index 2 using pop().
# numbers.pop(2)
# print(numbers)
# print(len(numbers))

#q4
marks = [45, 90, 23, 78, 56, 99, 12]
#Sort the list in ascending order.
marks.sort()
print(marks)
#Sort the list in descending order.
marks.sort(reverse=True)
print(marks)
#Print the highest and lowest marks.
print(marks[-1])#lowlest
print(marks[0])#highest
#Reverse the original list.
marks.reverse()


