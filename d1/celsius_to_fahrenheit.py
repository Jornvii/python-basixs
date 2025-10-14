celsius = 25
fahrenheit = (celsius * 9/5) + 32
print(celsius, "C =", fahrenheit, "F")




celsius1 = float(input("Enter Celsius: "))
fahrenheit = (celsius1 * 9/5) + 32
print(celsius1, "C =", fahrenheit, "F")



# list na bart 
temps_c = [0, 20, 37, 100]
temps_f = [(c * 9/5) + 32 for c in temps_c]
for c, f in zip(temps_c, temps_f):
    print(c, "C =", f, "F")