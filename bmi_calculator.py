"""

Joel Siguaw
IS 303 - A01

BMI Calculator
This program calculates the BMI of an individual based on their height and weight.

#INPUT
- name = (String)
- height = (Float)
- weight = (Float)

#PROCESSES
- calculate BMI using a formula

#OUTPUT
- print the customer's name and their BMI.

"""

name = input("What is your name? ")
height = float(input("What is your height in inches? "))
weight = float(input("What is your weight in pounds? "))

bmi = (weight / (height ** 2)) * 703

print(f"{name}, your BMI is {bmi:.2f}.")