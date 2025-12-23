#a program asking your name and prints a greeting
# name= input("what is your name?")
# print("hello", name)

#a program checks if a number is even or odd
# number =int(input("enter a number   "))
# if number%2==0:
#     print(number ,"is even")

# else:
#     print(number, "is odd")

#while loop
# bananas= 10
# while bananas>=5:
#     print("Have eaten 1 banana")
#     bananas-=1

# print("you have eaten 5 bananas")

# count=8
# while count>=0:
#     print("count =", count)
#     count-=1
# print("no more counts")

# #simple calcilator
# num1=float(input("enter first number: "))
# operator=(input("enter operator(+.-,*./):"))
# num2=float(input("enter second number: "))

# if operator=="+":
#     result=num1+num2
# elif operator=="-":
#     result=num1-num2

# elif operator=="*":
#     result=num1*num2

# elif operator=="/":
#     result=num1/num2

# else:
#     result=print("you have entered the wrong operator")
# print("the result is", result)
    

#check if number is odd or even 

# while True:
#     num=(int(input("enter a number")))
#     if num==0:
#         print("goodbye")
#         break
#     if num%2==0:
#         print("the number is even")
#     else:
#         print("the number is odd")

# #lists
# numbers=[1,2,3,4,5,6]
# #display
# print(numbers)
# #display specific number
# print(numbers[1])
# #add item to list
# numbers.append(7)
# print(numbers)
# #add item at a certain position
# numbers.insert(2, 20)
# print (numbers)
# #remove item
# numbers.remove(2)
# print(numbers)
# #remove at specific position
# numbers.pop(1)
# print(numbers)
    
# #dictionaries
# students={"name":"jane", "age":26, "class": 4}
# #display
# print(students)
# #print specific key
# print(students["name"])
# #add 
# students["email"]="cathy@gmail.com"
# print(students)

# #remove item
# students.pop("name")
# print(students)

# songs=["who you are", "thank you", "you are good", "hosana in the highest"]
# for song in songs:
#     print(song)

#a function to add 2 numbers
# def add(a,b):
#     sum=a+b
#     print(sum)
# add(5,6)
#a function to call another function

# def add(a,b):
#    sum= a+b
#    return sum

# def double():
#    result=add(5,6)
#    print(result*2)
# double()

# def greet():
#     name=input("enter your name")
#     return(name)

# def sayhi():
#     name=greet()
#     print("hello", name)
# sayhi()

#calculate area and perimeter
# def cal(lenght, width):
#     area= lenght*width
#     return area

# def display():
#     area=cal(12,14)
#     print(area)
#     perimeter= area *2
#     print(perimeter)
# display()

#check if number is odd or even
# def mynumber():
#     number=int(input("enter a number (1 to 9)" ))
#     return number

# def check():
#     number=mynumber()
#     if number%2==0:
#         print(number,"the number is even")
#     else:
#         print(number,"the number is odd")
# check()

#compare
# def add(a,b):
#     sum=a+b
#     return sum

# def multiply(a,b):
#     double=a*b
#     return double

# def compare():
#     sum=add(6,8)
#     double=multiply(20,10)
#     if sum>double:
#         print("the sum is greater than double")
#     else:
#         print("the sum is less than double")
# compare()

#function to display list of numbers
# numbers=[20, 10, 15, 22, 34, 44]
# def mylist():
#     for num in numbers:
#         print(num)
# mylist()

#count the number of words in a sentence
text= input("enter your sentence here ")
#split the words entered
words=text.split()
#count the words
num=len(words)
print("the number of words in the sentence are",num)

#counting number of characters in a sentence
