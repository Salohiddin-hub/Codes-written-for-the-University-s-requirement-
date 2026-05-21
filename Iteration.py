
notes=['do', 're', 'mi', 'fa', 'sol', 'la', 'ti']
# print(notes.index('re'))

def isearch(a,x):
    for i in range(0,len(a)):
        if a[i] == x:
            return i
    return None
print(isearch(notes,'mi'))

def search(a,x):
    i=0
    while i<len(a):
        if a[i] ==x:
            return i
        i+=1
    return None