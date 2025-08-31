#request user inputs for food charge
while True:
    try:
        food_charge = float(input("Please enter the food charge in dollars in the format of XX.XX: "))
        break
    except ValueError:
        print("Invalid input.  Please input value following this example: 22.15")
food_charge=round(food_charge, 2)
#find how much tip should be added based on food charge
tip=food_charge*.18
tip=round(tip,2)
#find how much sales tax for the food charge is
sales_tax=food_charge*0.07
sales_tax=round(sales_tax,2)
#find total and round up to nearest two decimal places
total=food_charge+tip+sales_tax
#display food charge, tip, sales tax, and total
print(f"The food charge is, $ {food_charge}")
print(f"The sales tax is, $ {sales_tax}")
print(f"The tip is, $ {tip}")
print(f"The total is, $ {total}")