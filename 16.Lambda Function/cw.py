
# ex-1
# square=lambda number : number*number
# print(square(6))


# ex-2

# greater=lambda a,b: a if a>b else b
# print(greater(5,8))

# check_marks=lambda a:"fail"  if a<35 else "pass" if a>35 else "B grade " if a>75 else "A grade" if a>90 else "invalid"

# print(check_marks(50))


# check=lambda a: "even" if a%2==0 else "odd" 
# print(check(5))



##SORTING 

numbers = [23, 15, 42, 31, 18]

result = sorted(numbers, key=lambda n: n % 10)

print(result)10