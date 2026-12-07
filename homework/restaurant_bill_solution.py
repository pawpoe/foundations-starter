# Get the original restaurant bill
def get_bill(amount):
    """Return the original restaurant bill amount."""
    return amount


# Calculate the tip using the selected percentage
def calculate_tip(amount, tip_percentage):
    """Calculate the tip based on the bill amount."""
    return amount * (tip_percentage / 100)


# Add the tip to the original bill
def calculate_total(amount, tip):
    """Calculate the final bill including the tip."""
    return amount + tip


# Divide the total bill between multiple people
def calculate_split(total, people):
    """Calculate the amount each person owes."""
    return total / people


# Ask the user for their restaurant bill
bill_amount = float(input("Enter your restaurant bill: $"))

# Ask the user for their preferred tip percentage
tip_percentage = float(input("Enter your tip percentage: "))

# Ask how many people are splitting the bill
people = int(input("How many people are splitting the bill? "))

# Call the functions to calculate the bill
bill = get_bill(bill_amount)
tip = calculate_tip(bill, tip_percentage)
total = calculate_total(bill, tip)
split = calculate_split(total, people)

# Display the results
print("\n----- Restaurant Bill Summary -----")
print(f"Subtotal: ${bill:.2f}")
print(f"Tip: ${tip:.2f}")
print(f"Final Total: ${total:.2f}")
print(f"Amount Per Person: ${split:.2f}")

# Thank the user
print("Thank you for dining with us!")