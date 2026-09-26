# # #1...
# # num=int(input("enter any number fo your choices !"))

# # if num >0 :
# #     print("Positive")
# # elif num<0 :
# #     print("Negative")
# # else:
# #     print("Zero")

# # #2....
# # num=int(input("enter any number fo your choices !"))

# # if num%2 ==0 and num>0:
# #     print("Positive Even")
# # elif num%2==0 and num<0:
# #     print("Negative Even")
# # elif num%2!=0 and num >0 :
# #     print("Positive Odd ")    

# # elif num%2 != 0 and num <0:
# #     print("Negative Odd")

# #3.....
# num1=int(input("enter any num1 fo your choice :"))
# num2=int(input("enter any num2 fo your choice :"))
# if num1 > num2 :
#     print("num1 is greater than num 2")
# elif num1< num2 :
#     print("num 2 is greater than num 1")
# if num1 == num2 :
#     print(" both numbers are equal")

# #4...
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# num3 = int(input("Enter third number: "))

# if num1 <= num2 and num1 <= num3:
#     print("Smallest number is:", num1)
# elif num2 <= num1 and num2 <= num3:
#     print("Smallest number is:", num2)
# else:
#     print("Smallest number is:", num3)

# #5....
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# num3 = int(input("Enter third number: "))

# if num1 >= num2 and num1 >= num3:
#     print("greatest number is:", num1)
# elif num2 >= num1 and num2 >= num3:
#     print("greatest number is:", num2)
# else:
#     print("greatest number is:", num3)

# #6....
# num = int(input("Enter a number: "))

# if num % 5 == 0 and num % 11 == 0:
#     print("Divisible by both 5 and 11")

# elif num % 5 == 0:
#     print("Divisible only by 5")

# elif num % 11 == 0:
#     print("Divisible only by 11")

# else:
#     print("Divisible by neither")


# #7....    

# num = int(input("Enter a number: "))
# if num%3 and num %7 :
#     print("divisible both by 3 and 7")
# elif num%3 :
#     print("only 3 is divisible") 
# elif num%7:
#     print("only 7 is divisible")

# else:
#     print("neither dividible 3 nor 7")


# #8....    
# marks = int(input("Enter your marks: "))

# if marks < 0:
#     print("Invalid marks")

# elif marks > 100:
#     print("Invalid marks")

# elif marks >= 40:
#     print("Pass")

# else:
#     print("Fail")

# #9....
# y = int(input("Select your operation: "))

# if y == 1 or y == 2 or y == 3 or y == 4 or y == 5:

#     a = int(input("Enter your number a: "))
#     b = int(input("Enter your number b: "))

#     if y == 1:
#         print(a + b)

#     elif y == 2:
#         print(a - b)

#     elif y == 3:
#         print(a * b)

#     elif y == 4:
#         print(a / b)

#     elif y == 5:
#         print(a // b)

# else:
#     print("Please enter valid number")

# #10....
# age=int(input("enter your age :"))
# if age <0 :
#     print("Invalid age")
# elif age < 18 :
#     print("Cannot vote")

# elif age >18 :
#     print("Can Vote")

# #Level 2..
# #11...
# year =int(input("enter yor year"))

# if year % 400 == 0 or (year%4 ==0 and not year%100 ==0):
#     print("It's a leap year ")
# else:
#     print("It's not a leap year")    

#12...
# character=input("enter your character")
# if character1 >= "A" and character1 <= "Z":
#     print("upper case")
# elif character1 >= "a" and character1 <= "z":
#     print("lowecase case")
# elif int(character1) >= 0 and int(character1) <= 9:
#     print("digit")
# else:
#     print("special character")

                                               #wrong!!!!!!!!code!!!!

# 13 .....
# character = input("enter your character").lower().strip()
# if character == "a" or character=="e" or character=="i" or character== "o" or character=="u":
#     print("vovel")
# elif character != "a" or "e" or "i" or "o" or "u":
#     print("it is consoantant")
# else:
#     print("invalid creditnitals")


#14...
# cost_price=int(input("enter your cost price"))
# selling_price=int(input("enter your selling price"))

# if cost_price < selling_price :
#     print("It's a profit")
# elif cost_price > selling_price:
#     print("It's a lost ") 


# #15......
# cost_price=int(input("enter your cost price"))
# selling_price=int(input("enter your selling price"))

# if selling_price > cost_price:
#     print(selling_price / cost_price * 100)
# elif cost_price < selling_price:
#     print(selling_price / cost_price * 100)

# # #16...
# units=int(input("enter your units"))

# if units <= 100  :
#     print(f"total: {units*5}")
# elif units <= 200 :
#     first_hundered=100*5
#     remaining_units=(units-100)*7

# #17...
# print("You have following ;\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Floor division")

# y = int(input("Select your operation: "))

# if y == 1 or y == 2 or y == 3 or y == 4 or y == 5:

#     a = int(input("Enter your number a: "))
#     b = int(input("Enter your number b: "))

#     if y == 1:
#         print(a + b)

#     elif y == 2:
#         print(a - b)

#     elif y == 3:
#         print(a * b)

#     elif y == 4:
#         print(a / b)

#     elif y == 5:
#         print(a // b)

# else:
#     print("Please enter valid number")

# temp=int(input("enter your temp in celcius:"))
# if temp < 0:
#     print("freezing")
# elif temp > 0 and temp <15 :
#     print("very cold")
        
# elif temp >  16 and temp <25 :
#     print(" cold")

# elif temp > 26 and temp <35 :
#     print("normal")

# elif temp > 35 :
#     print("Hot")



# #19..
# num = int(input("Enter a number: "))

# if num < 0:
#     print("Negative")
# elif num <= 10:
#     print("0-10")
# elif num <= 50:
#     print("11-50")
# elif num <= 100:
#     print("51-100")
# else:
#     print("Above 100")

# #20..
# a = int(input("Enter first side: "))
# b = int(input("Enter second side: "))
# c = int(input("Enter third side: "))

# if a + b > c and a + c > b and b + c > a:
#     print("Valid triangle")
# else:
#     print("Invalid triangle")

# #Level3....
# #21.....
# a=int(input("enter the a side of the triangle"))
# b=int(input("enter the a side of  the triangle"))
# c=int(input("enter the side of a the triangle"))
# if a==b==c:
#     print("It's a equilateral triangle")

# elif a==b!=c or a!=b==c or a!=c==b :
#     print("it's a Isosceles")

# else:
#     print("its a scalene")  #there is edge case that if allowed to use special character and digits 

# #22... 

# Account_balance=int(input("enter your accoount balance :"))
# Withdrawl_amount=int(input("enter your withdrawl amount"))

# if Withdrawl_amount >0 :
#     if Withdrawl_amount%100 ==0:
#         if Withdrawl_amount>Account_balance:
#             if Account_balance-Withdrawl_amount<500 :
#                 print("all are rules are followed by you ")




