# Caleb Laws
# 2/27/2026
# P1HW1 - Calculation of exponent integers
# This program calculates the value of a base raised to an exponent, where both the base and exponent are integers.

print ("Calculating Exponents")
print()

#Inputs for base and exponents
base_val= int(input("Enter the integer value of the base: "))
exponent_val= int(input("Enter the integer value of the exponent: "))

#Calculate the result of base raised to the exponent
result= base_val ** exponent_val

#print the result
print(f"{base_val} raised to the power of {exponent_val} is {result}")
print()

# Addition and subtraction
print("---Adding and subtracting integers---")
num1= int(input("Enter the first integer: "))
num2= int(input("Enter the second integer: "))
num3 = int(input("Enter the third integer: "))

#calculate the result
result= (num1 + num2) - num3

#print the result
print(num1, "+", num2, "-", num3, "=", result)
