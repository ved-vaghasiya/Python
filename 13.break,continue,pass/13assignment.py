# ```python
# # Q1. Stop Before Printing 5
# for i in range(1, 8):
#     if i == 5:
#         break
#     print(i)
# print("Finished")


# # Q2. Stop at the First Vowel
# word = "skyline"

# for ch in word:
#     if ch in "aeiou":
#         break
#     print(ch)


# # Q3. break in a while Loop
# n = 2

# while n <= 10:
#     print(n)
#     if n == 6:
#         break
#     n += 2


# # Q4. Stop at a Target Number
# limit = int(input("Enter limit: "))

# for i in range(1, limit + 1):
#     if i == 7:
#         break
#     print(i, end=" ")

# print()


# # Q5. Find the First Matching Character
# word = input("Enter a string: ")
# target = input("Enter target character: ")

# for ch in word:
#     print(ch, end=" ")
#     if ch == target:
#         break

# print()


# # Q6. Stop at a Negative Number
# numbers = input("Enter integers separated by spaces: ").split()

# for item in numbers:
#     num = int(item)
#     if num < 0:
#         break
#     print(num, end=" ")

# print()


# # Q7. break Only Exits the Inner Loop
# for row in range(1, 4):
#     for col in range(1, 5):
#         if col == 3:
#             break
#         print(row, col)


# # Q8. Search a Word
# sentence = input("Enter a sentence: ")
# target = input("Enter target word: ")

# found = False

# for word in sentence.split():
#     if word == target:
#         print("Found")
#         found = True
#         break

# if found == False:
#     print("Not found")

# # Section B:
#B1...
# #9..
# for i in range(1, 7):
#     if i == 4:
#         continue
#     print(i)
# #output = 1 to 6 except 4     

# #10...
# for ch in "education":
#     if ch in "aeiou":
#         continue
#     print(ch, end="")
#     output=ti would print education except the vovwels

#11..
# n = 0

# while n <5:
#     n += 1
#     if n == 3:
#         continue
#     print(n)
#     # output = "it wou;d print 1 to 4 except 3 "

# #B2..
# #Q12..
# num = int(input("enter the number of your choice :  "))
# for i in range(1,num+1):
#     if i%3==0:
#         continue
#     print(i)

#Q13..


# word = input("Enter a string: ")
# target = input("Enter character to remove: ")

# for ch in word:
#     if ch == target:
#         continue
#     print(ch, end="")

# print()

# #14..
# marks = input("enter your real !!! marks : ").split()

# for i in marks :
#     i=int(i)

#     if i < 40 :
#         continue
#     print(i)
# print()    



# Q16. Skip 3 and Print 1, 2, 4, 5

n = 0

while n < 5:
    n += 1

    if n == 3:
        continue

    print(n)


# Q17. Count Non-Vowel Characters

word = input("Enter a word: ")
count = 0

for ch in word:
    if ch in "aeiou":
        continue

    count += 1

print(count)
