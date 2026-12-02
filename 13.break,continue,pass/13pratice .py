#Section A
#1..
# for i in range(1, 5):
#     if i == 1:
#         break
#     print(i)

# print("End")
# output="end"

#2.
# for i in range(1, 7):
#     print(i)
#     if i == 4:
#         break
# print("Finished")
# output="1 to 4 "

#3..
# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)
#     output=" 1 to 5 except 3 "

#4..
# for i in range(1, 5):
#     if i == 2:
#         pass
#     print(i)
#     output="1 to 4 "

#5..
# for i in range(3):
#     print("Python")
# else:
#     print("Done")

# #6..
# for i in range(1, 5):
#     print("A", i)
#     if i == 3:
#         break
#     print("B", i)

#7..
# for i in range(1, 5):
#     if i == 2:
#         continue
#     print("Value:", i)
#     print("Next line")

# #8..
# for i in range(1, 4):
#     if i == 2:
#         pass
#         print("Inside if")
#     print("Outside if", i)

# #9..
# for i in range(2, 8, 2):
#     print(i)
#     if i == 4:
#         break
#     print("Hello")

# print("After loop")

# #10..
# for i in range(1, 5):
#     print("Start", i)
#     if i == 3:
#         continue
#     print("End", i)

#Section-C:
#11
# for i in range(2, 5):
#     print(i)
# else:
#     print("Loop completed")

#12
# for i in range(1, 6):
#     if i == 4:
#         break
#     print(i)
# else:
#     print("Completed")
# print("Program end")

#13..
# for i in range(5, 5):
#     print(i)
# else:
#     print("Else executed")



# # Q14. Empty Sequence
# for i in range(5, 5):
#     print(i)
# else:
#     print("Else executed")


# # Q15. break After Some Iterations
# for letter in "CODE":
#     print(letter)
#     if letter == "D":
#         break
# else:
#     print("All letters checked")


# # Q16. pass with for-else
# for i in range(1, 4):
#     if i == 2:
#         pass
#     print(i)
# else:
#     print("Finished normally")


# # Q17. Search for a Character
# word = "banana"

# for ch in word:
#     if ch == "n":
#         print("Found")
#         break
# else:
#     print("Not found")


# # Q18. Search Fails
# word = "apple"

# for ch in word:
#     if ch == "z":
#         print("Found")
#         break
# else:
#     print("Not found")


# # Q19. Skip Vowels
# for ch in "education":
#     if ch in "aeiou":
#         continue
#     print(ch, end="")
# print()


# # Q20. Stop at a Particular Character
# for ch in "programming":
#     if ch == "g":
#         break
#     print(ch, end="-")
# print()


# # Q21. Skip and Then Stop
# for ch in "computer":
#     if ch == "o":
#         continue
#     if ch == "t":
#         break
#     print(ch, end="")
# print()


# # Q22. pass Inside a String Loop
# for ch in "cat":
#     if ch == "a":
#         pass
#     print(ch.upper(), end=" ")
# print()


# # Q23. break in a while Loop
# n = 1

# while n <= 5:
#     print(n)
#     if n == 3:
#         break
#     n += 1

# print("Stopped")


# # Q24. continue in a while Loop
# n = 0

# while n < 5:
#     n += 1
#     if n == 3:
#         continue
#     print(n)


# # Q25. continue After Updating the Variable
# n = 1

# while n <= 5:
#     if n == 2:
#         n += 1
#         continue
#     print(n)
#     n += 1


# # Q26. break Before Updating the Variable
# n = 1

# while n <= 4:
#     if n == 3:
#         break
#     print(n)
#     n += 1

# print(n)


# # Q27. break in the Inner Loop
# for row in range(1, 4):
#     for col in range(1, 5):
#         if col == 3:
#             break
#         print(row, col)


# # Q28. continue in the Inner Loop
# for row in range(1, 3):
#     for col in range(1, 4):
#         if col == 2:
#             continue
#         print(row, col)


# # Q29. break Does Not Stop the Outer Loop
# for i in range(1, 4):
#     print("Outer", i)
#     for j in range(1, 4):
#         if j == 2:
#             break
#         print("Inner", j)


# # Q30. Inner Loop else
# for i in range(1, 4):
#     for j in range(1, 4):
#         if j == 2:
#             break
#         print(i, j)
#     else:
#         print("Inner else", i)


# # Q31. continue with Inner Loop else
# for i in range(1, 3):
#     for j in range(1, 4):
#         if j == 2:
#             continue
#         print(i, j)
#     else:
#         print("Inner loop complete")


# # Q32. continue, break, and for-else
# for i in range(1, 7):
#     if i == 2:
#         continue
#     if i == 5:
#         break
#     print(i)
# else:
#     print("Loop else")
# print("End")


# # Q33. pass Does Not Skip the Next Statement
# for i in range(1, 5):
#     if i == 3:
#         pass
#     else:
#         print("Else block", i)
#     print("Number", i)


# # Q34. Two print() Statements Around continue
# for i in range(1, 5):
#     print("X", end="")
#     if i == 2:
#         continue
#     print("Y", end="")
# print("Z")


# # Q35. Predict Carefully
# for i in range(1, 5):
#     if i == 2:
#         pass
#     elif i == 3:
#         continue
#     elif i == 4:
#         break
#     print(i)
# else:
#     print("Completed")
# print("Outside")