def analyzen(n):
    if n > 0:
        print("Positive Number")
    elif n < 0:
        print("Nagative Number")
    if n % 2 == 0:
        print("Even Number")
    else:
        print("odd Number")
    if n <= 1:
        print("Neither Prime nor Composite")
    else: 
        prime = True

        for i in range (2,int(n**0.5)+1):
            if n %  i == 0:
                prime = False
                break
        if prime :
            print("Prime Number")
        else:
            print("Composite")

def operation (a,b,choice):
    if choice == 1:
        return a + b
    elif choice == 2:
        return a-b
    elif choice == 3:
        return a * b 
    elif choice == 4:
        return a / b

a = int (input("Enter you Number :"))
b = int (input("Enter your Number :"))
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int (input("Enter your Choice:"))
result = operation(a,b,choice)

if result is None:
    print("Division by zero is not allowed")
else:
    print("Result :",result)
    print("Analysis:")
    analyzen(result)