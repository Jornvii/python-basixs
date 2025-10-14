a = 5
b = 10
if a > b:
    print(a, "is largest")
else:
    print(b, "is largest")


c = float(input("Enter first number: "))
d = float(input("Enter second number: "))
e = float(input("Enter third number: "))

if c > d and c > e:
    print(c, "is largest")
elif d > e:
    print(d, "is largest")
else:
    print(e, "is largest")





# ////////////////////////////

numbers = [10, 25, 7, 99, 42]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number is:", largest)