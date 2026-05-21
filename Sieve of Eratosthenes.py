# # # a=[2,4,6,8]
# # # len(a)
# # # a.append(10)
# # # b=[]
# # # colors=["green", "yellow", "black"]
# # # len(colors)
# # # colors.append("steel")

# # # a=[1,3,5,7]
# # # b=[9,11,13,15]
# # # print(a+b)
# # # print(a*3)
# # # print(((a+b)*2))

# # # def print_list(a):
# # #     for x in (a):
# # #         print(x)

# # # colors=["green", "yellow", "black"]
# # # print(print_list(colors))

def total(a):
    sum=0
    for x in a:
        sum+=x
    return sum
# # numbers=[2,4,6,8]
# # print(total(numbers))
# # print(sum(numbers))
# # print([])

def partial_total(n,a):
    sum=0
    for i in range(0,n):
        sum+=a[i]
#     return sum
# a=[2,4,6,8,10]
# print(partial_total(3,a))

# from math import sqrt
# for i in range(1,100):
#     print(i, i**2)

notes=['do', 're', 'mi', 'fa', 'sol', 'la', 'ti' ]
# print(notes[0])
# print(notes[len(notes)-1])
# print('re' in notes)
# print('bzzt' in notes)
# print(notes.index('re'))
# print(notes.index('sol'))

# for i in range(0,len(notes)):
#     print(notes[i], "has", len(notes[i]), "letters")
# list(range(2,99,2))
# print(list(range(2,99,2)))

# import math 
# from PythonLabs.SieveLab import*
# worksheet=[None, None]+(list(range(2,100)))
# # print(worksheet)
# view_sieve(worksheet)
# mark_multiples(worksheet)         

def print_list(a):
    for x in a:
        print(x)

colors=['blue', 'yellow', 'black', 'green', 'red']
# print(print_list(colors))
# n=4
# n+=1
# print(n)

def total(a):
    sum=0
    for x in a:
        sum+=x
    return sum

a=[3,4,3,2,1]
# print(sum(a))
# print(total(a))
# print(total([]))

vowels=['a', 'e', 'i', 'o', 'u']
# print(vowels[0],
#       vowels[3],
#       sep="\n")

from math import sqrt, ceil
def sieve(n):
    worksheet=[None, None]+list(range(2,n))
    for k in range(2, ceil(sqrt(n))):
        if worksheet[k] is not None:
            sift(k,worksheet)
    return non_nulls(worksheet)
def sift(k,a):
    for i in range(2*k, len(a), k):
        a[i]=None
def non_nulls(a):
    res=[]
    for x in a:
        if x is not None:
            res.append(x)
    return res
# print(sieve(10000))

