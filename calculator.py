def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

a=float(input("Enter First Number: "))
b=float(input("Enter Second Number: "))

print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")

choice=input("Choose: ")

if choice=="1":
    print(add(a,b))
elif choice=="2":
    print(sub(a,b))
elif choice=="3":
    print(mul(a,b))
elif choice=="4":
    print(div(a,b))