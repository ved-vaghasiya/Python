#1..
# string=(input("enter your string !:"))
# Uppercase=0
# lowercase=0
# spaces=0
# digit = 0
# char = 0

# for i in string:
#     if i >="A" and i<="Z":
#         Uppercase=Uppercase+1
       


#     elif i >="a" and i<="z":
#         lowercase=lowercase+1



#     elif i==" ":
#         spaces=spaces+1

#     elif i.isdigit():
#         digit+=1
#     else:
#         char+=1

# print(Uppercase)
# print(lowercase)
# print(spaces)
# print(digit)
# print(char)    




#2...
# fail=0
# pass_count = 0 
# good=0
# excellent=0

# for i in range(10):
#     marks=int(input("Enter your marks:"))

#     if marks<35:
#         print("fail")
#         fail=fail+1

#     elif marks<50:
#         print("pass")
#         pass_count=+1


#     elif marks<75:
#         print("good")    
#         good=+1

#     else:
#         print("excellent")


#3..
# #4..
# for i in range(5):
#     password=input("enter password:")
#     score=0
#     uppercase=0
#     lowercase=0
#     digit=0
#     special=0


#     if len(password)>8:
#         scroe=score+1

#     for ch in password:
#         if ch>="A" and ch<="Z":
#            uppercase=1

#         elif ch >= "a" and ch <="z":
#             lowercase=1
#         elif ch >="0" and ch <="p":
#             digit=1
#         else:
#             special=1


#         if uppercase==1:
#             score=score+1

#         if lowercase==1:
#             score=score+1

#         if digit==1:
#             score= score+1

#         if special==1:
#             score=score+1    


# if score == 5:
#     print("Strong")
# elif score >= 3:
#     print("Medium")
# else:
#     print("Weak")


#5...
# string=input("enter your stence:")
# length=len(string)

# if length>6:
#     print("long")

# elif length >4 and length<6:
#     print("medium")

# elif length <3:
#     print("short")       

                             
#6...
# for j in range(5):
#     even = 0
#     odd = 0

#     num = str(input("enter number:"))

#     for i in num:
#         if int(i) % 2 == 0:
#             even += 1
#         else:
#             odd += 1

#     if even > odd:
#         highest = "even"
#     elif odd > even:
#         highest = "odd"
#     else:
#         highest = "Equal"

#     print("no. of even digits:", even)
#     print("no. of odd digits:", odd)
#     print("highest number:", highest)


#8..

# for i in range(8):
#     price=int(input("enterr the product price :"))
#     total=+1
#     total=0
#     Budget=0
#     Regular=0
#     premium=0
#     luxury=0
    
     

#     if price<500:
#         print("Budget")
#         Budget+=1
#     elif price>500 and price<1999:
#         print("Regular")
#         Regular+=1
#     elif price<2000 and price>4999:
#         print("premium")
#         premium+=1
#     elif price>5000:
#         print("luxury")   
#         luxury+=1
#         average=total/8


# print("Total amount:", total)
# print("Budget products:", Budget)
# print("Regular products:", Regular)
# print("Premium products:", premium)
# print("Luxury products:", luxury)
# print("Average price:", average)




#9...
# string=input("enter the string of your choices :")
# vowels=0
# consonant=0
# digit=0
# special=0

# for i in range(len(string)):
#     ch=string[i]

#     if i%2==0:
#         position_type="Even" 
#     else:
#         position_type="Odd"
# #check character type...

#     if ch.lower() in "aeiou":
#         char_type="Vowel"
#         vowels+=1

#     elif ch.isalpha():
#         char_type="consonant" 
#         consonant+=1

#     elif ch.isdigit():
#         char_type="digit"
#         digit+=1 

#     else:
#         char_type="special"
#         special+=1

    
# print("\n--- Character Category Count ---")
# print("Vowels:", vowels)
# print("Consonants:", consonant)
# print("Digits:", digit)
# print("Special Characters:", special)

#10...
# n=int(input("enter number of cyour choice :"))

# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if n%3==0 and n%5==0:
#             print("Z")
#         elif j % 3 == 0:
#             print("X" )
#         elif j % 5 == 0:
#             print("Y" )
#         else:
#             print(j )     
##wrong code......


#11...
# for i in range(5):
#     username = input("Enter username: ")

#     digits = 0
#     underscores = 0
#     invalid = 0

#     # Check length
#     if len(username) < 5:
#         length = 0
#     else:
#         length = 1

#     # Check first character
#     if username[0].isalpha():
#         first = 1
#     else:
#         first = 0

#     # Count digits and underscores
#     for ch in username:
#         if ch >= "0" and ch <= "9":
#             digits = digits + 1
#         elif ch == "_":
#             underscores = underscores + 1
#         elif ch.isalpha():
#             pass
#         else:
#             invalid = invalid + 1

#     # Classification
#     if invalid > 0:
#         print("Invalid")
#     elif length == 1 and first == 1:
#         print("Valid")
#     else:
#         print("Needs Improvement")



#12...
# string=input("enter your string :")
# sentence=string.split()

# vowels=0
# consonants=0

# for i in sentence:
#     vowels=vowels+1
#     consonants=consonants+1
#     if vowels>consonants:
#         print("vowels win")
#     elif consonants>vowels:
#         print("consonants wins")
    

#     else:
#         print("tie")    


#13..
# total=0
# for i in range(1,7):
#     amaount=int(input("enter your units : "))
#     if bill>100:
#         bil=(100*5)
#     elif bill>200:
#         bill=(100*5)+(bill-100)*7
#     elif bill>400:
#         bill=(100*5)+(bill-100)*7+(bill-200)*10

#     elif bill>1000:
#         bill=bill=(100*5)+(bill-100)*7+(bill-200)*10+ (bill-400)*15

# if bill>1000:
#     print("low") 

# elif bill>3000:
#     print("Medium") 

# else:
#     print("High")

# total=total+1
# print(total)    

# #14...
# sentence = input("Enter a sentence: ")

# words = sentence.split()

# for word in words:
#     vowels = 0
#     consonants = 0

#     for ch in word:
#         if ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u":
#             vowels = vowels + 1
#         else:
#             consonants = consonants + 1

#     if vowels > consonants:
#         result = "Vowel Heavy"
#     elif consonants > vowels:
#         result = "Consonant Heavy"
#     else:
#         result = "Balanced"

#     print(word, "→", result)

#15..
#16..
# uppercase=0
# lowercase=0
# digit=0
# special_character=0

# password=input("Enter your Password :")

# for i in password:
#    if i.isupper():
#       uppercase+=1
#    elif i.islower():
#       lowercase+=1 
#    elif i.isdigit():
#       digit+=1

#    else:
#       special_character+=1

# print("Uppercase:", uppercase)
# print("Lowercase:", lowercase)
# print("Digits:", digit)
# print("Special Characters:", special_character)

#17...
# highest_marks = 0
# highest_student = ""

# for i in range(5):
#     name = input("Enter student name : ")
#     marks = int(input("Enter marks : "))

#     # Grade
#     if marks >= 90:
#         grade = "A"
#     elif marks >= 80:
#         grade = "B"
#     elif marks >= 70:
#         grade = "C"
#     elif marks >= 60:
#         grade = "D"
#     else:
#         grade = "F"

#     vowels = 0
#     consonants = 0
#     characters = 0

#     for j in name:
#         characters += 1

#         if j == "a" or j == "e" or j == "i" or j == "o" or j == "u":
#             vowels += 1
#         elif j != " ":
#             consonants += 1

#     print("Grade :", grade)
#     print("Vowels :", vowels)
#     print("Characters :", characters)

#     if vowels > consonants:
#         print("Name has more vowels")
#     elif consonants > vowels:
#         print("Name has more consonants")
#     else:
#         print("Vowels and consonants are equal")

#     if marks > highest_marks:
#         highest_marks = marks
#         highest_student = name

# print("Student with highest marks :", highest_student)
# print("Highest marks :", highest_marks)

balance = 5000
deposit_count = 0
withdrawal_count = 0

for i in range(7):
    transaction = input("Enter transaction (Deposit/Withdrawal): ")
    amount = int(input("Enter amount: "))

    if transaction == "Deposit":
        balance = balance + amount
        deposit_count = deposit_count + 1

    elif transaction == "Withdrawal":
        if amount <= balance:
            balance = balance - amount
            withdrawal_count = withdrawal_count + 1
        else:
            print("Insufficient Balance")

    if balance < 1000:
        print("Low Balance")

print("Final Balance:", balance)
print("Deposit Transactions:", deposit_count)
print("Withdrawal Transactions:", withdrawal_count)

#18..








    


          
   
      
    

       
