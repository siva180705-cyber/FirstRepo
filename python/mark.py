#pass markes program
mark=int(input(" Enter your markes: "))
if(mark>50):
    print("pass: ",end="")
    if(mark>90 and mark<100):
        print("O class")
    elif(mark>=80 and mark>90):
           print("A class")
    elif(mark>=70 and mark<80):
           print("B class")
    elif(mark>=60 and mark<70):
           print("C class")
    elif(mark>=50 and mark<60):
           print("D class")
    else:
        print("your marks should be in range of 0 to 100")
else:
    print("Fail")
    print("0 to 50 Fail")
        
         
         
 
