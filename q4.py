"""
Assignment 4: Travel Fare Calculator
========================================

A cab company charges ₹15 per kilometer.

Write a Python program that:
- Accepts the number of kilometers traveled.
- Calculates the total fare.
- Displays the result.

Example:
Distance = 20 km
Total fare = ₹300
"""
Distance = int(input("number of kilometers traveled"))
print(f"Distance = {Distance}")
print(f"Total Fare = Rs{Distance*15}")