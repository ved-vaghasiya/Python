

# # * and / uses and application 
# # *:- hamesha yeh parameters k baad lagya jata hai  # 
# # /:- hamesha yeh parameters k phele laya jata hai 
# def divide(c,d,/,*,a,b):
#     return a/b,c+d
# print(divide (14,15,a=8,b=10))             


# def add (*args,a,b):
#     return(a+b)
# print(add(a=5,b=8))

# def add(*args):
#     print(args)
#     print(type(args))

# add(10, 20, 30)


# def square(number):
#     """Return the square of a number."""
#     return number * number

# print(square(5))       # 25
# print(square.__doc__)  # Return the square of a number.



##Clouser TOPIC....

# def make_counter():
#     count = 0

#     def increment():
#         nonlocal count
#         count += 1
#         return count

#     return increment

# counter = make_counter()
# print(counter())
# print(counter())
# print(counter())



#PRATICE PROBLEM ......

#Beginner Level..

# #1....

# def name():
#     city="Surat"
#     print(city)
# name()    

#2...
# school="DPS school"
# def name():
#     print(school)
#     return name
# name()

#3..
# def condition():
#     if True:
#         name = "Ved"

#     print(name)

# condition()
   
#4..
# def loop ():
#     for i in range(1,10):
#         print(i)
#     print(i)
#     return loop
# loop()

#5..
#Scope determines where a variable can be accessed in your program.
#Lifetime determines how long a variable exists during program execution.



  
####INTERMEDIATE#####
#6..
# value = 100
# def test():
#     value = 200
#     print(value)
# test()
# print(value)
# ##200 and 100

#7..

# clicks = 0
# def click():
#     global clicks
#     clicks += 1
#     return click
# print(clicks)

#8..
# because of this 
# Python sees this line inside the function:

#9..
# def outer():
#     name = "Asha"

#     def inner():
#         print(name)

#     inner()

# outer()

#10..
# def get_numbers():
#     numbers = [10, 20, 30]
#     return numbers

# result = get_numbers()

# print(result)

# result.append(40)

# print(result)