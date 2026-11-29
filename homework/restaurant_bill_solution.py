def get_bill(amount):
  return amount

def calculate_tip(amount):
  return amount * 0.15

def calculate_total(amount, tip):
  return amount + tip

bill = get_bill(50)
tip = calculate_tip(bill)
total = calculate_total(bill, tip)

print("Subtotal:", bill)
print("Tip:", tip)
print("Final Total:", total)