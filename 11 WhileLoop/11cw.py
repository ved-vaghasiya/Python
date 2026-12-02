# i=1
# while i<=20:
#     if i%2==0:
#       print(i)
#     i+=1

# i=10
# while i >= 1:
#    print(i)
#    i-=1


# i=1
# while i <=3:
#     j=1
#     while j <= 3: 
#         print(j,end=" ")
#         j+=1
#     print()
#     i+=1

#TOPIC 14..
# num=int(input("Enter your number: "))

# while num !=0:
#     print("you entered",num)
#     num=int(input("Enter your number: "))
# print("Loop Ended")    


#TOPIC 16...

# number = int(input("Enter a number: "))

# total = 0

# while number != 0:
#     total = total + number
#     number = int(input("Enter a number: "))

# print("Sum:", total)

# #TOPIC NUMBER 18....
# number=int(input("Enter your numbrer :"))

# while number!=0:
#     print("invalid input")
#     number=int(input("enter a positive number "))

# print("Accepted:",number)    




# str1 =input("enter string :-")
# str2=  str1[::-1]
# if str1 == str2:
#     print("sting is pelendrom")
# else:
#     print("string is not pelendrome")


# str1=input("Enter your string :-")
# str2=""
# i=len(str1)-1
# while i >=0:
#     str2 +=str1[i]
#     i-=1
# if str1==str2:
#     print("it's a palndrome") 

# else:
#     print("It's not a palndrome")       

######
# number = int(input("Enter a number: "))

# total = 0

# while number > 0:
#     digit = number % 10
#     total = total + digit
#     number = number // 10

# print("Sum:", total)

# i=1
# while i <=5:
#     print("*")
#     i+=1

i=1
while i <=4 :
    j=1
    while j <=4 :
        print("*",end=" ")
        j+=1
    i+=1
    print()    