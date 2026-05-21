def summa(a,b):
    adding=a+b
    return adding
print(summa(133,149))

def getlargest(a,b,c):
    if a>b:
        if a>c:
            return a
        else:
            return c
    if a<b:
        if c<b:
            return b 
        else:
            return c
print(getlargest(120,165,134))

def factorial(N):
    fact=1
    i=1
    while i!=N+1:
        fact*=i
        i+=1
    return fact
print(factorial(5))

