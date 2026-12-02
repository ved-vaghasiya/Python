#q 1 :

# a=int(input("Enter yuor num 1 :"))
# b=int(input("Enter yuor num 2 : "))
# i=1
# while i >=1:
#     operation=int(input("Enter your Operations : \n 1.Addition \n 2.Subtration \n 3. Multiplication \n 4. Divisiion :"))

#     match operation :
#         case 1:
#             print(a+b)
#         case 2:
#             print(a-b)
#         case 3:
#             print(a*b)
#         case 4:
#             print(a/b)
#         case _:
#             print("Invalid Choice")  
#             break
#     i+=1              



#q2
# day = 6

# match day:
#     case 1 | 2 | 3 | 4 | 5:
#         print("Weekday")
#     case 6 | 7:
#         print("Weekend")
#     case _:
#         print("Invalid Day")


# #q3
# marks=int(input("Enter your marks : --"))

# match marks:
#     case y if y>=90:
#         print ("A")
#     case y if y >=75:
#         print("B")

#     case y if y >=60:
#         print("C")

#     case y if y >= 40 :
#         print("D")

#     case _:
#         print("Fail")            


#NESTED MATCH CASE ///
# account="student"
# choice=int(input("Enter your choice :"))



# match account :
#     case "student":
#         match choice:
#             case 1 :
#                 print("View Profile")
#             case 2 :
#                 print("View Attendace")
#             case 3 :
#                 print("View calender")
#             case 4 :
#                 print("View Marks")
#             case _:
#                 print("Invalid choice")
#     case "teaceher" :
#         match choice :
#             case 1 :
#                 print("View Student") 
#             case 2 :         
#                 print("Enter MArks")
#             case _:
#                 print("invalid Choice") 

#     case _:
#         print("Invalid Choices")
                                        

