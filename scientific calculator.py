#scientific Calculator
import math
print("---------SCIENTIFIC CALCULATOR----------")
while True:
    print("\n Choose Operation \n 1.add \n 2.sub \n 3.mul \n 4.div \n 5.power \n 6.squre root \n 7.sine \n 8.cosine \n 9.tangent \n10.log \n 11.factorial \n 12.Exit")
    choice=int(input("Enter Your choice: "))
    if choice==12:
        a=float(input("enter the number: "))
        b=float(input("enter the number: "))
        print("Claculator closed")
        break
    elif choice==1:
        a=float(input("enter the first number: "))
        b=float(input("enter the second number: "))
        print("Result=",a+b)
    elif choice==2:
        a=float(input("enter the first number: "))
        b=float(input("enter the second number: "))
        print("Result=",a-b)
    elif choice==3:
        a=float(input("enter the first number: "))
        b=float(input("enter the second number: "))
        print("Result=",a*b)
    elif choice==4:
        a=float(input("enter the first number: "))
        b=float(input("enter the second number: "))
        if b==0:
            print("Cannot divide by zero")
        else:
            print("Result=",a/b)
    elif choice==5:
        a=float(input("enter the  number: "))
        b=float(input("enter the power number: "))
        print("Result=",math.pow(a,b))
    elif choice==6:
        a=float(input("enter the  number: "))
        print("Result=",math.sqrt(a))
        
    elif choice==7:
        angle=float(input("enter the angle in degrees: "))
        print("Result=",math.sin(math.radians(angle)))
    elif choice==8:
        angle=float(input("enter the angle in degrees: "))
        print("Result=",math.cos(math.radians(angle)))
    elif choice==9:
        angle=float(input("enter the angle in degrees: "))
        print("Result=",math.tan(math.radians(angle)))
    elif choice==10:
        a=float(input("enter the number: "))
        print("Result=",math.log10(a))
    elif choice==11:
        a=int(input("enter the number: "))
        print("Result=",math.factorial(a))
    else:
        print("Invalid Choice")
    
    
    
    
        
    
    
        



    
