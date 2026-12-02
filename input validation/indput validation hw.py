#A..
#1.

# marks = int(input("Enter marks between 0 and 100: "))

# while marks < 0 or marks > 100:
#     print("Invalid marks! Please try again.")
#     marks = int(input("Enter marks between 0 and 100: "))

# print("Accepted marks:", marks)


# #2..
# num=int(input("enter your number pls ...:"))

# while num<=0:
#     print("Invalid number ! Try again ...")
#     num=int(input("enter your number pls ...:"))

# print("Accepted numbers :",num)    

#3..
# age = int(input("enter your age : "))

# if age ==0 and age<=120 :
#     print("Valid")
# else:
#     print("throw error  ")    

#4..

# print("1. View profile")
# print("2. Edit profile")
# print("3. Settings")
# print("4. Exit")

# choice = int(input("Enter your choice: "))

# while choice < 1 or choice > 4:
#     print("Invalid choice! Try again.")
#     choice = int(input("Enter your choice: "))

# print("Selected option:", choice)



#5...
# password = input("enter your eight digit password ... ")

# while len(password) !=8:
#     print("Invalid input please enter valid input : ")
#     password = input("enter your eight digit password ... ")
# print("done ")    

# #6..
# temp=int(input("enter the temperature::"))

# while temp <=-20 or  temp>=45 :
#     print(" out of range ")
#     temp=int(input("enter the temperature::"))
# print("in range  ")    

# # #7.. 
# amount=int(input("enter your amount : "))

# for i in range(amount):
#     withdrawl=int(input("enter withdrawl amount "))
#     if amount>=0 and amount < withdrawl : 
#            print("invalid input")
        
             
#     else:
#         print("done")            
                 

# # 8..
# username=input("Enter your user name of five character : ").split()

# for i in username:
#     if len(i) != 5:
#         print("invalid  input")
#         username=input("Enter your user name of five character : ").split()
# print("done you are good to go !")
# print(username)



#10..
# secert_pin=2468

# for i in range(3):
#     pin=int(input("Enter your PIN : "))

#     if pin == secert_pin:
#         print("Acess granted ")
#         break
#     else:
#         print("Acess denied !!")

# 9..

# num=int(input("enter your number ::"))
# while num<=0 or num%3!=0 or num%5!=0:
#     print("Denied")
#     num=int(input("enter your number ::"))
# print("Accepted number :",num)    

# num=input("enter your number ::")

# for i in num:
#     if int(i)%3==0 and int(i)%5==0 :
#         print(" accept ")
#     else:
#         num=input("enter your number ::")

# # print("Accepted !! ")

# #11...

# num = int(input("Enter an integer between 10 and 50: "))

# while num < 10 or num > 50:
#     print("Invalid number! Try again.")
#     num = int(input("Enter an integer between 10 and 50: "))

# if num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

# #B
# #13..
# num = int(input("Enter an integer between 0 and 100: "))

# while num <1 or num>100 :
#     print("invalid input :: ")
#     num = int(input("Enter an integer between 10 and 50: "))

# print("done ")


# Problem 14: Marks and Result

# marks = int(input("Enter marks between 0 and 100: "))

# while marks < 0 or marks > 100:
#     print("Invalid marks! Try again.")
#     marks = int(input("Enter marks between 0 and 100: "))

# if marks >= 75:
#     print("Distinction")
# elif marks >= 60:
#     print("First Class")
# elif marks >= 35:
#     print("Pass")
# else:
#     print("Fail")


# # Problem 15: Username and Password Validation

# username = input("Enter username: ")
# password = input("Enter password: ")

# while len(username.strip()) < 5 or " " in username.strip() or len(password) < 8 or password.strip() == "":
#     print("Invalid username or password! Try again.")

#     username = input("Enter username: ")
#     password = input("Enter password: ")

# print("Username and password are valid!")
i