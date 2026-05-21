def celsius(f):
    return (f-32)*5/9
temp= celsius(86)
# print(temp)
# help(celsius)
# from math import sqrt
# help(sqrt)
def countertop(x):
    square=x**2
    triangle=((x/2)**2)/2
    return square - triangle
# print(countertop(100))
def tax_rate(income):
    if income < 10000:
        return 0.0
    elif income < 50000:
        return 5.0
    else:
        return 7.0
# print(tax_rate(1.500))
# print(tax_rate(15000))
# print(tax_rate(150_000))
# print(tax_rate(-10))

x= 7000
y= 17000
# print(x<10000)
# print(y<10000)
# print(x!=y)

# q=6>7
# print(q)

from math import sqrt
x=4
y=7
z=11
# print(x*2, 
#       x**2, 
#       x*y, 
#       x*z, 
#       y/x, 
#       y//x, 
#       sqrt(x),
#       x*y+z,                   
#       sep='\n',)

# print(celsius(60),
#       2*celsius(212),
#       countertop(10),
#       celsius(-3),
#       countertop(-10),
#       sep='\n')

s= "goal"
t="In GAelic football a goal is worth 3 points."

# print(len(s),
#       s*3,
#       (s+'!')*5,
#        s in t,
#        t.count('g'),
#        t.count(''),
#     #    t.endwith('?'),
#        sep="\n")

def fahrenheit(degree):
    return degree*9/5+32
# print(fahrenheit(25),
#       fahrenheit(100))

def mph(t):
    return 3600/t
# print(mph(60),
#       mph(48),
#       sep='\n')

def bmi(weight, height):
    if weight<=0:
        print(f"Weight must be greater than zero")
    elif height<=0:
        print(f"Height must be greater than zero")
    return (703*weight)/(height**2)
# print (bmi(210, 76))

def pmt(amt, rate, yrs):
    r=rate/100/12
    p=12*yrs
    payment=(r*amt)/(1-(1+r)**-p)
    return payment
# print(pmt(150000, 4.5, 30))

def era(runs, outs):
    ERA=27*(runs/outs)
    return ERA
# print(era(2,15))

def repeat(s,n):
    result=", ".join([s]*n)
    return result
# print(repeat('yeah', 3))

def gp(s):
    if s.startswith('A'):
        value=4.0
    elif s.startswith('B'):
        value=3.0
    elif s.startswith('C'):
        value=2.0
    elif s.startswith('D'):
        value=1.0
    else:
        value=0.0
    if s.endswith('+'):
        value+=0.3
    elif s.endswith('-'):
        value-=0.3
    return value
# print(gp('A-'))
