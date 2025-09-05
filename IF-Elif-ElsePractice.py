# Write a program to check if a number enter by user is even or odd

num = int(input("enter the number"))
if( num % 2 == 0):
    print("Even")
else:
    print("Odd")

# Write a program to fibnd the greatest of three numbers 

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))

if(a > b and a > c):
    print("First number is largest")
elif(b > c):
    print("Second number is greatest")
else:
    print("Third number is largest")

# Write a program to check if a number is multiple of 7 

num = int(input("Enter the number"))

if(num % 7 == 0):
    print("Multiple of 7")
else:
    print("Not a multiple")
