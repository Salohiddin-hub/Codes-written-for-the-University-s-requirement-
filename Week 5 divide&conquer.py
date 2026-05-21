
# Lab Challenge: Challenge 3: The M&A Data Merge
# Business Scenario: You are executing the database merge for the acquisition of a rival
# startup.
# 1. Create a sorted list of your company’s Customer IDs: my_corp = [102, 105, 209,
# 411, 500].
# 2. Create a sorted list of the acquired startup’s Customer IDs: startup = [99, 104,
# 300, 450, 600, 605].
# 3. Pass both lists into the merge_databases(my_corp, startup) function.
# 4. Print the returned master_ledger and verify visually that it is in perfect sequential
# order without utilizing Python’s built-in .sort() method.
my_corp = [102, 105, 209, 411, 500]
startup = [99, 104, 300, 450, 600, 605]

def merge_databases(my_corp, startup):
    my_data_merge = []
    i = 0
    j = 0
    
    while i < len(my_corp) and j < len(startup):
        if my_corp[i] < startup[j]:
            my_data_merge.append(my_corp[i]) 
            i += 1                           
        else:
            my_data_merge.append(startup[j])
            j += 1                           
            
    while i < len(my_corp):
        my_data_merge.append(my_corp[i])
        i += 1

    while j < len(startup):
        my_data_merge.append(startup[j])
        j += 1
        
    return my_data_merge


master_ledger = merge_databases(my_corp, startup)
print(master_ledger)

# Lab Challenge: Challenge 4: Recursive Interest Calculator
# Business Scenario: Write a recursive function to calculate Compound Interest over a
# set number of years, proving that financial growth is natively recursive.
# 1. Define: def calc_interest(principal, rate, years):
# 2. Base Case: If years == 0, return the principal.
# 3. Recursive Step: Calculate the new principal for one year (principal * (1 +
# rate)).
# 4. Return the function call passing in the new principal, the same rate, and years -
# 1.
# 5. Test it: calc_interest(1000, 0.05, 10).

def calc_interest(principal, rate, years):
    if years == 0:
        return principal
    
    new_principal=principal*(1+rate)
    return calc_interest(new_principal, rate, years - 1)
print(calc_interest(1000, 0.05, 10))

def calc_interest(principal, rate, years):
    # 2. Base Case: Agar yillar 0 bo'lsa, asosiy summani qaytaramiz
    if years == 0:
        return principal
    
    # 3. Recursive Step: Bir yil uchun yangi summani hisoblaymiz
    new_principal = principal * (1 + rate)
    
    # 4. Funksiyani yangi summa va kamaygan yillar bilan qayta chaqiramiz
    return calc_interest(new_principal, rate, years - 1)

# 5. Test qilish
print(calc_interest(1000, 0.05, 10))















# Lab Challenge 1: Secure Admin Token Generation
# Corporate Lab Challenge: Secure Admin Token Generation
# Business Scenario: To protect internal communications and prevent insider threats,
# your cybersecurity team needs a Python script to obfuscate an administrator’s department
# code before it is transmitted across the corporate intranet.
# Instructions:
# 1. Create a string variable representing the department: dept_code = "FINANCE".
# 2. Create an empty string variable: secure_token = "".
# 3. Use a for loop to iterate through every character in dept_code.
# 4. Inside the loop, use the built-in ord() function to translate the human character
# into its decimal Unicode ID.
# 5. Subtract 3 from that integer to shift the value backwards (creating a reverse Caesar
# cipher).
# 6. Use the chr() function to translate the decimal ID back into human text and append
# it to secure_token.
# 7. Print the obfuscated token to verify the text is securely scrambled.













# Corporate Lab Challenge: IoT Sensor Calibration
# Business Scenario: A new temperature sensor in your company’s cold-chain logistics
# warehouse outputs data in raw binary strings. 
# You must convert these strings into readable base-10 decimals to alert the floor manager 
# if the refrigeration fails.
# Instructions:
# 1. Create a variable storing the sensor’s raw binary output: sensor_reading =
# "01011100".
# 2. Leverage Python’s built-in feature in the int() function, which accepts a string and
# a "Base" argument.
# 3. Convert the string to a decimal integer using: current_temp =
# int(sensor_reading, 2).
# 4. Print current_temp and manually verify the calculation by adding the powers of 2
# (128, 64, 32, 16, 8, 4, 2, 1) where the switches are "ON".













# Corporate Lab Challenge: Healthcare Telemetry Shield (Even Parity)
# Business Scenario: Your software receives 8-bit strings from a patient’s heart rate
# monitor in the ICU. To prevent hospital MRI machines from corrupting the telemetry
# via electromagnetic interference, the transmission protocol relies on Even Parity. This
# ensures the total number of ’1’s in the sequence is always an even number mathematically.
# Instructions:
# 1. Define a function: def audit_even_parity(received_byte):
# 2. Use the .count(’1’) method to count the occurrences of the character ’1’ in the
# string.
# 3. Use an if/else statement with the modulo operator (%) to determine if the count
# is even or odd.
# 4. If the count is even (% 2 == 0), return "VALID: Telemetry Safe".
# 5. If the count is odd, return "CRITICAL ERROR: Electromagnetic Corruption Detected".
# 6. Test your function with a clean byte ("10000111") and a corrupted byte
# ("10000110").













# Corporate Lab Challenge: The Double-Bit Vulnerability Simulator
# Business Scenario: Single parity possesses a severe architectural flaw: it can only detect
# an odd number of bit flips. If a severe network storm flips two bits simultaneously, the
# errors cancel each other out mathematically, creating a dangerous false positive. You will
# simulate this failure.
# Instructions:
# 1. Take the valid Even Parity string from Challenge 3: secure_data = "10000111".
# 2. Write a script that artificially flips both the first and second bits (changing the
# string to "01000111").
# 3. Pass this corrupted string into your audit_even_parity function.
# 4. Observe and print the output. You will see the auditor blindly accept completely
# destroyed data because the total number of 1s remains even (four).
# 5. Print an executive warning stating that modern enterprise systems must use Checksums or 
# Cryptographic Hashes (like SHA-256) to survive multi-bit corruption.











# Corporate Lab Challenge: Global Supply Chain Consolidation
# Business Scenario: Your automotive company manufactures vehicles in two different
# factories (Germany and the US). Both factories maintain their own sequentially sorted
# lists of Vehicle Identification Numbers (VINs). You must combine them into a master
# global dispatch ledger using the highly efficient O(n) "Two-Finger" (pointers) method.
# Instructions:
# 1. Create two sorted lists of strings representing VINs: german_plant = ["WBA01",
# "WBA05", "WBA09"] and us_plant = ["1HG02", "1HG06", "1HG08"].
# 2. Create a merge_vins(german_plant, us_plant) function.
# 3. Establish two state variables (pointers): i = 0 and j = 0.
# 4. Use a while loop to compare the records: whichever VIN is smaller gets appended
# to a global_ledger, and that specific pointer is moved forward.
# 5. Once one list is exhausted, use another loop to dump the remaining records from
# the active list into the ledger.
# 6. Print the unified global ledger









# Corporate Lab Challenge: Recursive Corporate Asset Depreciation
# Business Scenario: Enterprise software uses recursion to trace complex financial assets
# across fiscal quarters. You must build a recursive function to calculate the depreciated
# value of a massive cloud server farm over a set number of years.
# Instructions:
# 1. Define the function: def calc_depreciation(asset_value, rate, years):
# 2. Base Case: The vital stopping condition. If years == 0, return the asset_value.
# 3. Recursive Step: Calculate the new value for one year by subtracting the depreciation: 
# asset_value - (asset_value * rate).
# 4. Return the function calling itself, passing in the newly depreciated value, the same
# rate, and years - 1.
# 5. Test your recursive tree by running: calc_depreciation(500000, 0.20, 5).



