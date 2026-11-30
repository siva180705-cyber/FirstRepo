try:
    age=int(input("Enter Your Age : "))
    if age >= 18:
        print("Eligible")
        print("Sucessfull")
    if age <=18 :
        raise ValueError("Above 18 Years Only Elig")
except ValueError :
    print("Enter tha Number")

    
