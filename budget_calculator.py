"""
Design a Python program that prompts users to enter their total budget (ask them for their net monthly income)
 and amounts for spending categories:
Housing (rent or mortgage)
"""
monthly_income = int(input("What is your monthly income: "))
Housing = int(input("what is your budget for rent: "))
Utlities = int(input("what is your budget for utilities: "))
Groceries = int(input("what is your budget for groceries: "))
Transportaition = int(input("what is your budget for transportaition: "))
Health_care = int(input("what is your budget for health care: "))
Personal_care = int(input("what is your budget for personal care: "))
Clothing = int(input("what is your budget for clothing: "))
Debt = int(input("what is your Debt: "))
budget = Housing + Utlities + Groceries + Transportaition + Health_care + Personal_care + Clothing + Debt

money_left = monthly_income - budget

print(f"the total budget spent is {budget:.2f} and the amount of money left is {monthly_income:,.2f}")
print(f"Housing: {(Housing / monthly_income):.2%}")
print(f"ultilities: {(Utlities / monthly_income):.2%}")
print(f"groceries: {(Groceries / monthly_income):.2%}")
print(f"Transportaition: {(Transportaition / monthly_income):.2%}")
print(f":Health_care {(Health_care / monthly_income):.2%}")
print(f"Personal_care: {(Personal_care / monthly_income):.2%}")
print(f":Clothing {(Clothing / monthly_income):.2%}")
print(f":Dept {(Debt / monthly_income):.2%}")