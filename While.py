print("Programm that calculates the square of number.")
savol="Enter optional number."
savol+="If you want to stop the program type('exit' \n>>>"
value=""
while value!='exit':
    value=input(savol).lower()
    if value != 'exit':
        print(float(value)**2)
print("Program stopped")