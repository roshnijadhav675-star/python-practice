#string

#1)concatination-joining two words by using the operator +

str1="hello"
str2="world"
join=(str1+str2)
print(len(join))#charcter jevde tevde print hotil the length of it
print(join)

#indexing-starts from 0
print(str1[0])#only by using the indexing(the index always start from the 0)

#slicing-accessing parts of the string
print(str1[0:])# just insert 1st ade up to the word end it works
print(str1[:5])

####negative indexing==backward counting
print(str1[-5:len(str1)])# we can use negative words also

#string functions
#1)str.endswitch(" ")-this functions tells you that is this syring is ending with this parenthisis words
str="i am studing python for my data science journey"
print(str.endswith("ney"))

#2)str.capitalize()
str="i am studing python for my data science journey"
print(str.capitalize( ))# it will make the first letter of the string capatil

#3)str.replace( )-we we want to replace any word from the string so we use it
str="i am studing python for my data science journey"
print(str.replace("python","java"))

#4)str.find( )
str="i am studing python for my data science journey"
print(str.find("o"))

#5)str.count()
str="i am studing python for my data science journey"
print(str.count("o"))# it tells that ehere the first time charcter bhetla tell its index

#quesions
#1)wap to input user's first name and print its length
first_name=input("enter your name:")
print(len(first_name))

#2)wapp to find the occurrence of $ in a string
str=input("enter you sentence:")
print(str.count("$"))



