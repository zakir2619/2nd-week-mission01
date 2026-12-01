name = input("Enter your name: ")
unit = int(input("Enter the number of units consumed: "))
demand_charge = 50
if unit < 0:
    print("Invalid input, please enter a valid number of units consumed.")
else:
  if unit >=0 and unit <= 75:
    bill = unit * 5
  elif unit >= 76 and unit <= 200:
    bill = (75 * 5) + ((unit - 75) * 7)
  elif unit >= 201 and unit <= 300:
    bill = (75 * 5) + (125 * 7) + ((unit - 200) * 8)
  elif unit > 300:
    bill = (75 * 5) + (125 * 7) + (100 * 8) + ((unit - 300) * 10)
    total_bill = (bill + demand_charge) * 1.05
    print(f"Hello {name}, your electricity bill is: ${total_bill:.2f}")

