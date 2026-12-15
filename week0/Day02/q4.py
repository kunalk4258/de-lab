# grade(marks): A for 90 or more, B for 75 or more, C for 50 or more, otherwise F.

n = int(input("Enter the marks : "))

def grade(n):
    if(n >= 90):
        return 'A'
    elif(n >=75 and n < 90):
        return 'B'
    elif(n >=50 and n < 75):
        return 'C'
    else:
        return 'F'

g = grade(n)

print(g)
