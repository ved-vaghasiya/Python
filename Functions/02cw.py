# def print_line():
#     print("--------------------")

# print("Student Report")
# print_line()
# print("Name: Asha")
# print_line()
# print("Marks: 85")
# print_line()

# #EX -2

# a=int(input("Enter your number1 :"))
# b=int(input("Enter your number2 :"))

# def addition():
#     print("Addition of a and b is ",a+b)
# def subtraction():
#     print("Subtraction of a and b is: ",a-b) 
# def multiplication():
#     print("multiplication off a and b is ",a*b)       
# def Divison():
#     print("Division off a and b is ",a/b)
# def Floor_Divison():
#     print("Floor_Division off a and b is ",a//b)       
# def modulus():
#     print("modulus off a and b is ",a%b)   


# addition()
# subtraction()
# multiplication()
# Divison()
# Floor_Divison()
# modulus()

# def addition(a,b,d,e,f,g,h,):
#     c=a+b+d+e+f+g+h
#     print(c)
# addition(3,4,5,9,3,8,96)        

#Example

# def addition(a,b):
#     c=a+b
#     print(c)
# a=int(input("enter your number a  : "))    
# b=int(input("enter your number b  : "))    

# addition(a,b)

# a=10
# b=20
# c=40
# def add(a,b):
#     c=a+b
#     return c 
# def sub(a , b):
#     return  a-b

# result=sub(add(a,b),c)
# print(result)


# def add(a,b):
#     c=a+b
#     return c 
# print(print(add(10,20)))


# #Example ..
# def double(number):
#     return number * 2
# def add_five(number):
#     return number+5

# result=add_five(double(10))
# print(result)

# def calculate(a,b):
#     total=a+b
#     difference=a-b
#     print(total,difference)

# calculate(10,4)


##HW  

# # Task 1: Welcome
# def welcome():
#     print("Welcome to Python")

# welcome()
# welcome()
# welcome()


# # Task 2: Greet
# def greet(name):
#     print("Hello", name)

# greet("Ved")


# # Task 3: Show Number
# def show_number(number):
#     print(number)

# show_number(10)


# # Task 4: Add
# def add(a, b):
#     return a + b

# print(add(5, 3))


# # Task 5: Square
# def square(number):
#     return number * number

# print(square(4))


# # Task 6: Is Even
# def is_even(number):
#     if number % 2 == 0:
#         return True
#     else:
#         return False

# print(is_even(8))
# print(is_even(7))


# # Task 7: Get Full Name
# def get_full_name(first_name, last_name):
#     return first_name + " " + last_name

# print(get_full_name("Ved", "Vaghasiya"))


# # Task 8: Introduce with Default Argument
# def introduce(name, city="Pune"):
#     print(name, "is from", city)

# introduce("Ved")
# introduce("Ved", "Ahmedabad")


# # Task 9: Subtract and Positional Arguments
# def subtract(a, b):
#     return a - b

# print(subtract(10, 5))
# print(subtract(5, 10))


# # Task 10: Get Minimum and Maximum
# def get_min_max(a, b):
#     if a < b:
#         return a, b
#     else:
#         return b, a

# print(get_min_max(10, 20))
# print(get_min_max(30, 15))



##Intermediate ..
#11..
# def caluclate(a, b):
#     def add(a, b):
#         return a + b

#     def sub(a, b):
#         return a - b

#     def mult(a, b):
#         return a * b

#     def quotient(a, b):
#         return a / b

#     print("Addition:", add(a, b))
#     print("Subtraction:", sub(a, b))
#     print("Multiplication:", mult(a, b))
#     print("Division:", quotient(a, b))


# caluclate(10, 20)


# #12..

# def count_digits(number):
#     count=0

#     if count ==0 :
#         return 1
#     while number >0:
#         number=number//10
#         count+=1
#     return count
# print(count_digits(12345))
# print(count_digits(0))
# print(count_digits(789))


#13..

# def classify_number(number):

#     if number>0 :
#         return "Positive"
#     elif number < 0:
#         return "negative"
#     else:
#         return "Zero"

# print(classify_number(5)) 

#14..

# def total(price,qunatity=1):
#     return price*qunatity
# print(total(1500))
# print(total(1500,8))


# #15..........
# def create_email(username,domain="@gmail.com"):
#     return username + domain
# print(create_email("ved.vaghsiya.cg"))


# #16..
# def formate_name(first,last,uppercase=False):
#     full_name=first+""+ last

#     if uppercase:
#         return full_name.upper()
#     return full_name
# print(formate_name("Ved", "Vaghasiya"))
# print(formate_name("Ved", "Vaghasiya", True))


    
# #17..
# def percentage(marks,total=100):
#     return (marks/total)*100
# print(percentage(465,500))

# #18..
# def convert_minutes(minutes,seconds_per_minute=60):
#     return minutes*seconds_per_minute
# print(convert_minutes(800))

#19..
# def student_details(name,age,city):
#    return(name,age,city)

# print(student_details(name="Ved",age=18,city="Surat"))    

# #20..
# def bill(item,quantity=1,price=100):
#     return f"{item},{quantity*price}"
# print(bill(item="Toys",quantity=3,price=100))


#21...
# def analyze_number(number):
#     if number < 0:
#         absolute = -number
#     else:
#         absolute = number

#     if number % 2 == 0:
#         even = True
#     else:
#         even = False

#     digits = 0
#     temp = absolute

#     if temp == 0:
#         digits = 1
#     else:
#         while temp > 0:
#             digits += 1
#             temp //= 10

#     return absolute, even, digits

# print(analyze_number(-87532))