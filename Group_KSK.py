"""
Python - Number Exercises
Solutions for all 10 exercises from the "Python - Number" exercise deck.
"""

# ---------------------------------------------------------
# #1: The Sum of Two
# Goal: Addition
# Create two variables, a and b. Assign them values and calculate their total sum.
# ---------------------------------------------------------
a = 15
b = 27
total_sum = a + b
print("#1 Sum of Two:", total_sum)


# ---------------------------------------------------------
# #2: Age Calculator
# Goal: Subtraction
# Subtract a user's birth_year from the current_year to determine their age.
# ---------------------------------------------------------
birth_year = 2000
current_year = 2026
age = current_year - birth_year
print("#2 Age Calculator:", age)


# ---------------------------------------------------------
# #3: The Grocery Bill
# Goal: Multiplication
# Calculate the cost of 5 apples if each apple costs $1.50.
# ---------------------------------------------------------
apple_price = 1.50
num_apples = 5
total_cost = apple_price * num_apples
print("#3 Grocery Bill: $", total_cost)


# ---------------------------------------------------------
# #4: Pizza Party
# Goal: Division & Modulo
# You have 20 slices and 6 friends. How many whole slices does each get,
# and how many are left over?
# ---------------------------------------------------------
slices = 20
friends = 6
slices_each = slices // friends
slices_left_over = slices % friends
print(f"#4 Pizza Party: Each friend gets {slices_each} slices, {slices_left_over} left over")


# ---------------------------------------------------------
# #5: Square Area
# Goal: Powers
# Given a side length of 8, calculate the area of the square using exponentiation.
# Area = side^2
# ---------------------------------------------------------
side = 8
area = side ** 2
print("#5 Square Area:", area)


# ---------------------------------------------------------
# #6: Fair Bill Split
# Goal: Float Division
# A group of 4 friends needs to split a $95.50 bill exactly.
# How much does each person owe?
# ---------------------------------------------------------
bill_total = 95.50
num_friends = 4
share_per_person = bill_total / num_friends
print("#6 Fair Bill Split: $", share_per_person)


# ---------------------------------------------------------
# #7: Average Grade
# Goal: Order of Operations
# Calculate the average of scores: 85, 90, and 100. Remember to use parentheses!
# ---------------------------------------------------------
score1 = 85
score2 = 90
score3 = 100
average_grade = (score1 + score2 + score3) / 3
print("#7 Average Grade:", average_grade)


# ---------------------------------------------------------
# #8: Savings Goal
# Goal: Mixed Operations
# You save $50 per week. How much will you have after 12 weeks,
# minus a one-time $100 purchase?
# ---------------------------------------------------------
weekly_savings = 50
weeks = 12
one_time_purchase = 100
final_savings = weekly_savings * weeks - one_time_purchase
print("#8 Savings Goal: $", final_savings)


# ---------------------------------------------------------
# #9: Temp Conversion
# Goal: Formulas
# Convert 100°F to Celsius using the standard formula.
# C = (F - 32) * 5/9
# ---------------------------------------------------------
fahrenheit = 100
celsius = (fahrenheit - 32) * 5 / 9
print("#9 Temp Conversion:", round(celsius, 2), "°C")


# ---------------------------------------------------------
# #10: Seconds to Mins
# Goal: Time Logic
# Convert 500 seconds into minutes and remaining seconds.
# ---------------------------------------------------------
total_seconds = 500
minutes = total_seconds // 60
remaining_seconds = total_seconds % 60
print(f"#10 Seconds to Mins: {minutes} minutes and {remaining_seconds} seconds")
