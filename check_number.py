num = 5
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

    # /////////////////////////////


num_a = float(input("Enter a number: "))
if num_a > 0:
    print("Positive")
elif num_a < 0: 
    print("Negative")
else:
    print("Zero")



# ///////////////////

numbers = [10, -5, 0, 7, -3]
for num1 in numbers:
    if num1 > 0:
        print(num1, "is Positive")
    elif num1 < 0:
        print(num1, "is Negative")
    else:
        print(num1, "is Zero")