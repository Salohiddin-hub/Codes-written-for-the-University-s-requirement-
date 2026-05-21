# Business Scenario: Your company needs a lightweight way to obscure product activation keys before saving them to a plain-text database log.
# 1. Create a string variable representing a 5-letter product code: prod_code =
# "NEXUS".
# 2. Create an empty string variable: encrypted_code = "".
# 3. Use a for loop to iterate through every character in the prod_code.
# 4. Inside the loop, use ord() to convert the character to its integer value, and add 5
# to that integer to shift it (a Caesar cipher).
# 5. Use chr() to convert the new integer back into a character, and append it to
# encrypted_code.
# 6. Print the final encrypted product code to the terminal.



# Lab Challenge: Challenge 2: The Binary Auditor
# Business Scenario: You are auditing an old legacy system that outputs status codes
# strictly in binary strings. You need to write a Python script to convert them back to
# standard decimal numbers for the executive report.
# 1. Python has a built-in feature in the int() function. It accepts a string, and a
# "Base" argument.
# 2. Create a variable with a binary string: legacy_data = "11010110".
# 3. Convert it to a decimal integer using: decimal_value = int(legacy_data, 2).
# (The ’2’ tells Python it is reading Base-2 binary).
# 4. Print the resulting integer and verify the calculation manually on paper!


# Objective: Witness the mathematical superiority of O(log n) over O(n).
# 1. Instantiate a massive sorted database: massive_db = SortedDatabase(1000000).
# 2. Select the worst-case target at the very end of the list: target = massive_db[-1].
# 3. Execute your linear_search and log the required comparisons using the Counter.
# (It will take exactly 1,000,000 comparisons).
# 4. Execute your binary_search and log the required comparisons.
# 5. Analyze the Result: You will see Binary Search find the exact same transaction
# ID in ≤ 20 operations. The database size increased 1,000,000x, but the workload
# only increased by a fraction!


# Let us calculate an Even Parity bit for the ASCII letter ’C’ (1000011).
# 1. Count the number of 1s in the data: There are three 1s.
# 2. Three is an ODD number.
# 3. To make the total EVEN, our parity bit must be a 1.
# 4. The final transmitted sequence becomes: 10000111.
# If the receiver gets this sequence, counts four 1s (an even number), it assumes the data
# is safe. If a bit flips during transit and the receiver counts three 1s, it immediately raises
# an error flag!


# Business Scenario: Your server is receiving 8-bit strings from a remote banking terminal. The terminal uses Odd Parity (meaning the total number of 1s in the 8-bit sequence
# must always be an odd number). You must write an auditing function to accept or reject
# the data.
# 1. Define a function: audit_odd_parity(received_byte).
# 2. Inside the function, count the number of ’1’s in the received_byte string.
# 3. Use an if/else statement with the modulo operator (%).
# 4. If the count is odd, return "VALID: Data Integrity Confirmed".
# 5. If the count is even, return "ERROR: Corruption Detected! Request
# Re-transmission".
# 6. Test your function with a valid byte ("10110101") and a corrupted byte
# ("10110100").
# Lab Challenge: Challenge 4: Simulating Network Noise
# Business Scenario: To test your new Auditor function, you need to simulate a bad
# network cable that randomly flips bits.
# 1. Import Python’s random library: import random.
# 2. Create a valid list of bytes: network_stream = ["10110101", "11100000",
# "00011111"].
# 3. Write a for loop that iterates through the list.
# 4. Inside the loop, use random.choice([True, False]) to simulate a 50% chance of
# a bit flip.
# 5. If True, artificially corrupt the string (e.g., replace the last character) and pass it
# to your audit_odd_parity function.
# 6. If False, pass the original, clean string to the auditor.
# 7. Print the dynamic results to the console to watch your error-detection system catch
# the simulated network noise in real-time!