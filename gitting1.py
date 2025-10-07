import math

print("I am here")

for i in range (2):
    print(i)

def ficha1(num):
    if num <= 2:
        return "This number is prime"
    b = 2
    while b <= math.sqrt(num):
        if (num % b == 0):
            return "This number is not prime"
        b += 1
    return "This number is prime"

print(ficha1(17))