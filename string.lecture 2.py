# String concatenation
str1 = "hello"
str2 = "world"
join = str1 + str2
print(len(join))
print(join)

# Indexing (0 पासून सुरू होते)
print(str1[0])

# Slicing
print(str1[0:])
print(str1[:5])

# Negative slicing
print(str1[-5:])

# String methods
sentence = "i am studying python for my data science journey"
print(sentence.endswith("ney"))       # शेवट "ney" ने होतो का?
print(sentence.capitalize())          # पहिले अक्षर कॅपिटल
print(sentence.replace("python", "java"))
print(sentence.find("o"))             # पहिल्या "o" चा index
print(sentence.count("o"))            # एकूण किती "o" आहेत

# Practice questions
first_name = input("enter your name: ")
print(len(first_name))

user_sentence = input("enter your sentence: ")
print(user_sentence.count("$"))
