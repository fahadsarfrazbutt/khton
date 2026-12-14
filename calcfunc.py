def add(a,b):
    sum = a+b
    return sum
def sub(a,b):
    minus = a-b
    return minus
def mul(a,b):
    product = a*b
    return product
def div(a,b):
    diff = a/b
    return diff

n1 = int(input("Enter 1st Num"))
n2 = int(input("Enter 2nd Num"))

print(add(n1,n2))
print(sub(n1,n2))
print(mul(n1,n2))
print(div(n1,n2))