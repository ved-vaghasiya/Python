# #1..
# i=1
# while i<=5:
#     print("hello")
#     i+=1

# #2..
# i=0
# while i<= 9:
#     print(i,end=" ")
#     i+=1

#3..

# i=1
# while i <= 9:
#     print(i)
#     i+=1


#4..
# i=10
# while i >= 1:
#     print(i)
#     i-=1

#5..
# i=5
# while i<=50:
#     print(i)
#     i+=5


#b...
#6..
# i=2
# while i<=20:
#     print(i)
#     i+=1


#7...
# i=1
# while i <=19:
#     print(i)
#     i+=1

#8...
# i=3
# while i <=18 :
#     print(i,end=" ")
#     i+=3

#9..
# i=20
# while i >=2:
#     print(i,end=" ")
#     i-=2   

#10..
# num=int(input("Enter yuor number :"))
# i=1
# while i<=num:
#     print(i)
#     i+=1

#11..
# num=int(input("Enter yuor number :"))
# i=1
# while i<=num:
#     if i%2==0:
#         print(i)
#     i+=1

#12..
# num=int(input("Enter yuor number :"))
# i=1
# while i<=num:
#     if i%3==0:
#         print(i)
#     i+=1

# #13..
# num=int(input("Enter yuor number :"))
# i=1
# while i<=num:
#     if i%3==0:
#         print(i)
#     i+=1

# #14..
# num=int(input("Enter yuor number :"))
# i=1
# while i<=num:
#     if i%3==0 and i%2==0 :
#         print(i)
#     i+=1

#15..
# num=int(input("Enter yuor number :"))
# i=1
# count=0
# while i<=num:
#     if i%2==0:
#         print(i)
#         count+=1
#     i+=1
# print("chr count",count)    

#D..
# #16...
# num=int(input("Enter yuor number :"))
# i=1
# sum=0
# while i<=num:
        
#         print(i)
#         sum+=i
#         i+=1
# print( "total sum ",sum)

#17..\
# num=int(input("Enter yuor number :"))
# i=1
# sum=0
# while i<=num:
#         if i%2==0:
#                 print(i)
#                 sum+=i
#         i+=1
# print( "total sum ",sum)

#18...
# num=int(input("Enter yuor number :"))
# i=1
# sum=0
# while i<=num:
#         if i%3==0:
#                 print(i)
#                 sum+=i
#         i+=1
# print( "total sum ",sum)


#19...
# num=int(input("Enter yuor number :"))
# i=num
# while i < num+1:
#     j=1
#     while j <= 10:
#         print(f"{i}*{j}={i*j}")
#         j+=1     
#     print()  
#     i+=1      

#20..
# num=int(input("Enter yuor number :"))
# i=1
# product= 1
# while i <= num:
#     product*=i
#     i+=1
# print("product = ",product)


#E...
#21..
# string=input("Enter your string ")
# i=0
# j=len(string)

# while i<j:
#     print(string[i])
#     i+=1

# #22..
# string=input("Enter your string :")
# i=0
# j=len(string)

# while i < j :
#     print(string[i],end="")
#     i+=1


  
#23..
# string=input("Enter your string :")
# i=0
# j=len(string)
# count=0

# while i < j :
#     print(string[i],end="")
#     i+=1
#     count+=1
# print(f"count:-",count)    

#24..
# string=input("Enter your string :")
# i=0
# j=len(string)
# count=0

# while i < j :
#     if string[i]=="a":
#         i+=1
#         count+=1
# print(count)

# #F..
#26...
# i=1

# while i<=3:
#     j=1
#     while j <=3:
#         j+=1
#         print("*",end="")
#     i+=1
#     print()     

#27..
# i=1

# while i <=5 :
#     j=1
#     while j <=5:
#         print("*",end="")
#         j+=1
#     i+=1
#     print()    

#28...
# i=1

# while i <=5 :
#     j=1
#     while j <=i:
#         print("*",end="")
#         j+=1
#     i+=1
#     print()    

#29..
# i=1

# while i <=5 :
#     j=1
#     while j <=i:
#         print(j,end="")
#         j+=1
#     i+=1
#     print()    


#30..
num=int(input("Enter your number : "))

i=1
while i <= num:
    j=1
    while j <=10:
        print(f"{i}*{j}={i*j}")
        j+=1
    i+=1
    print()    

