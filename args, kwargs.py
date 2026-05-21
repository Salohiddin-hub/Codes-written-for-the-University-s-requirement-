# def add(*nums):
#     e_list=[]
#     for number in nums:
#         e_list.append(str(number)), 
#     return e_list
# print(add('hello', 'goodbye', 'greeting'))

# def print_address(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}:{value}")
# print(print_address(street='26th Guldasta',
#                     apt='121',
#                     city='Andijan',
#                     state='Uzbekistan',
#                     zip='177'))

def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    for values in kwargs.values():
        print(values, end=" " )
    

print(shipping_label('Salohiddin', 'Abdulhomidov', 'Abdugoffor', 'Ugli',
                    street='26th Guldasta',
                    apt='121',
                    city='Andijan',
                    state='Uzbekistan',
                    zip='177'))