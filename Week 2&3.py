 
# 1. Create a variable called coffee_price and assign it a float value of 4.50.
# 2. Create a variable called croissant_price and assign it a value of 3.75.
# 3. Calculate the total for a customer buying 2 coffees and 1 croissant.
# 4. Print a formatted string using concatenation that outputs exactly: "Your total is:
# $X" (where X is your evaluated total). -->

coffee_price=4.50
croissant_price=3.75
total=2*coffee_price+croissant_price
print(f"Your total is {total}")

# 1. Create a list called stock_levels containing the following numerical objects: [12,
# 5, 0, 20, 8].
# 2. Write a for loop to iterate through every item in this container.
# 3. Inside the loop, write an if statement. If the stock evaluates to 0, print "WARNING: Item out of stock!".
# 4. Write an else statement that triggers for any other number, printing "Item stock
# is sufficient."

stock_levels=[12, 5, 0, 20, 8]
for a in stock_levels:
    if a == 0:
        print(f"WARNING: {a} out of stock")
    else:
        print(f"{a} is sufficient")

# Define a reusable function called apply_tax.
# 2. Ensure the function takes two parameters: subtotal and tax_rate.
# 3. Inside the function, calculate the final price (subtotal + tax).
# 4. Use the return keyword to pass the final price back out of the function.
# 5. Call your new function using an argument of 150.00 for the subtotal and 0.08 for
# the tax rate. Print the final result to the screen.

def apply_tax(subtotal,tax_rate):
    tax_amount=subtotal*tax_rate
    final_price= subtotal + tax_amount
    return final_price
customer_invoice=apply_tax(150.00,0.08)
print("Final price after tax is: $" + str(customer_invoice))

