try:
    a = int(input("Enter your Number: "))
    b = 50
    c = b / a
    print(c)
except ZeroDivisionError:
    print("Can't divide by zero")
except ValueError:
    print("Please enter numbers only")