# Objective: Use character encoding to create a simple Caesar Cipher.
# 1. Create a string variable containing your first name.
# 2. Use a for loop to iterate through every letter in your name.
# 3. Inside the loop, use ord() to find the numerical value of the letter. Add 1 to that
# number (e.g., ’A’ becomes ’B’).
# 4. Use chr() to print the new shifted letter.
name='Salohiddin'
for i in name:
    x=ord(i)+1
print(chr(x), end='')

# Objective: Use chained logical operators to approve a bank loan.
# 1. Create three variables: credit_score = 720, annual_income = 55000, and
# criminal_record = False.
# 2. Write a single if statement using and and not operators.
# 3. The logic must enforce: The loan is approved if the credit score is greater than
# 700 AND the income is greater than 50,000 AND they do NOT have a criminal
# record.
# 4. Print the final approval or denial status.

credit_score= 720
annual_income= 55_000
criminal_record= False
if credit_score>700 and annual_income>50_000 and not criminal_recordA:
    print("Final approval")
else:
    print("Denial status") 