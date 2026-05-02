"""

Joel Siguaw
IS 303 - A01

Tip Splitter
This program calculates the tip amount and splits it among friends.

#INPUT
- name = (String)
- restaurant_name = (String)
- bill = (Float)
- tip_percentage = (Float)
- num_friends = (Integer)

#PROCESSES
- calculate tip amount 
- calculate total with tip
- calculate total per person  

#OUTPUT
- Print the customer's name, bill amount, tip amount, total with tip, and how much each person should pay.

"""

#INPUT
name = input("What is your name? ")
restaurant_name = input("What restaurant did you go to? ")
bill = float(input("What was the bill amount? "))
tip_percentage = float(input("What percentage would you like to tip? "))
num_friends = int(input("How many friends are splitting the bill? "))

#PROCESSES
tip_amount = bill * (tip_percentage / 100)
total_with_tip = bill + tip_amount
total_per_person = total_with_tip / num_friends

#OUTPUT
print(f"Hi {name}, thank you for dining at {restaurant_name}.\n"
f"Your bill was ${bill:.2f}\n"
f"Your tip amount is ${tip_amount:.2f}\n"
f"Your total with tip is ${total_with_tip:.2f}\n"
f"Each person in your party should pay ${total_per_person:.2f}.")

