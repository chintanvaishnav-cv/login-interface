num1=int(input("Enter the Number:"))
num2=int(input("Enter the Number:"))

print("1. Addition")
print("2. substraction")
print("3. Multiplication")
print("4. Division")   
 
choice=int(input("Enter choice="))

if choice==1:
    print("Addition is:",num1+num2)
elif choice==2:
    print("Substraction is:",num1-num2)
elif choice==3:
    print("Multiplication is:",num1*num2)
elif choice==4:
    print("Division is:",num1/num2)
else :
    print("Invaild choice")