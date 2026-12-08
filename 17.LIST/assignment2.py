#1.
# num=[1,5,9,6,38,7]

# print(num[0])
# print(num[5])


#2..

# color=["red","blue","orange","green"]

# print(color[2])

#3..

# food=["bread","rice","pasta","soup","salad"]

# print(food[-1])



#4..
# food=["bread","rice","pasta","soup","salad"]

# food[0]="pizza"

# print(food)


#5..
# food=["bread","rice","pasta","soup","salad"]

# print(food[0])
# print(food[1])
# print(food[2])

#6...

# alphabets=["a","b","c","d","e","f","g","h"]

# print(alphabets[3:])

#7...
# alphabets=["a","b","c","d","e","f","g","h"]

# print(alphabets[0::2])


#8...
# alphabets=["a","b","c","d","e","f","g","h"]

# print(alphabets[::-1])

#9..
# alphabets = ["a", "b", "c"]

# alphabets.append(["i"])

# print(alphabets)

#10..
# alphabets = ["a", "b", "c"]

# alphabets.extend(["i","j","k","l"])


# print(alphabets)


#11...

# n = int(input())

# numbers = list(map(int, input().split()))

# target = int(input())

# print(numbers.count(target))


#12..

# number=[5,2,4,36,456,5,258,22,1]

# number.sort()

# print(number)

#13...
# nested_list = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(nested_list[1][1])


#14..
# nested_list = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for i in range(len(nested_list)):
#     add=0
#     for j in range(len(nested_list[i])):
#         add+=nested_list[i][j]
#     print(add)

# print()




##################ALTERNATIVE#####################################

row = int(input("Enter the no. of rows: "))
col = int(input("Enter the no. of cols: "))

matrix = []

for i in range(row):
    lst = []
    for j in range(col):
        element = int(input(f"Enter your element at {i,j}: "))
        lst.append(element)

    matrix.append(lst)

# Printing the matrix
for i in range(row):
    for j in range(col):
        print(matrix[i][j], end=" ")
    print()