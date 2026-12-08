# #List Method...
# #1...append
# # numbers=[10,20,30]
# # numbers.append(40)

# # print(numbers)

# # #[10,20,30,40]


# # num=[10,20]
# # num.append([30,40])

# # print(num)
# # #output will be none because python consider [30,40] as whole


# # #2..insert

# # fruits=["apple","mango"]

# # fruits.insert(1,"banana")

# # print(fruits)


# #output-["apple","banana","mango"]


# #3...extend
# numbers = [10, 20]

# numbers.extend([30, 40])

# print(numbers)
# # [10, 20, 30, 40]

# #same as append but it cannot add the things like [30,40] but extend does this in python
# #append() adds its argument as a single element.
# # extend() adds the elements from its argument one by one.

# #4..remove
# # remove()
# # Removes the first matching value. It raises a ValueError if the value is not found.

# # numbers = [10, 20, 30, 20]

# # numbers.remove(20)

# # print(numbers)
# # # [10, 30, 20]


# #5....pop

# # Removes and returns an element.

# # pop() removes the last element.
# # pop(index) removes the element at the given index.
# # numbers = [10, 20, 30, 40]

# # last_value = numbers.pop()
# # print(last_value)  # 40
# # print(numbers)     # [10, 20, 30]

# # removed_value = numbers.pop(1)
# # print(removed_value)  # 20
# # print(numbers)        # [10, 30]




#6.. del

# numbers = [10, 20, 30, 40]

# del numbers[0:]

# print(numbers)
# #[]


#7...
# number=[2,5,8,6,4,3]
# print(number.index(8))

# # it finds the index 

#8...
# number=[5,8,6,9,6,9]
# print(number.count(8))

# it gives the count 


#9...
# number=[5,8,6,9,6,9]

# print(number.sort())


# it sorts 

#10...
number = [1, 2, 3, 4, 5, 6, 7, 89]

number.reverse()

print(number)