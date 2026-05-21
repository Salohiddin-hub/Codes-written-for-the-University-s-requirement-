# Bizga quyidagi massiv berilgan:
# myList = [1,3,4,6,7,8,10,12,23,45,56,78,99]
# Massiv ichidan bizga kerakli qiymatning indeksini (tartib raqamini) 
# linear search yordamida qaytaruvchi funksiya yozing. 
# Agar qidiralayotgan qiymat massiv ichida mavjud bo'lmasa -1 yoki None qiymatini qaytaring.

my_list = [1,3,4,6,7,8,10,12,23,45,56,78,99]

def l_search(my_list, target):
    for i in range(len(my_list)):
        if my_list[i] == target:
            return i 
    return -1
print(l_search(my_list, 23))