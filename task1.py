#1. positive, negative or zero number
# num = int(input("Enter a number: "))
# if num > 0:
#     print("The number is positive.")
# elif num < 0:
#     print("The number is negative.")
# else:
#     print("The number is zero.")

# 2. zero or non-zero number
# num = int(input("Enter a number: "))
# if num == 0:
#     print("The number is zero.")
# else:
#     print("The number is non-zero.")

#3. greater number
# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the second number: "))
# if num1 > num2:
#     print( num1, "is greater")
# else:
#     print( num2, "is greater")


#4. divisible by 5 or not
# num = int(input("Enter a number: "))
# if num % 5==0:
#     print("divisible by 5")
# else:
#     print("not divisible by 5")

#5.if-elif-else programs
#voting eligibility
# age=int(input("Enter your age:"))
# if age>18:
#     print("you are eligible for vote")
# else:
#     print("you are not eligible for vote")

#6. largest of three numbers
# num1=int(input("enter a number:"))
# num2=int(input("enter a number:"))
# num3=int(input("enter a number:"))
# if(num1>num2 and num1>num3):
#     print("num1 is greater:",num1)
# elif(num2>num1 and num2>num3):
#     print("num2 is greater:",num2)
# else:
#     print("num3 is greater:",num3)

#7. student grade
# marks=int(input("enter your marks:"))
# if(marks>=90 and marks<=100):
#     print("grade A")
# elif(marks>=80 and marks<90): 
#     print("grade B")
# elif(marks>=70 and marks<80):
#     print("grade C")
# elif(marks>=60 and marks<70):
#     print("grade D")
# else:
#     print("fail")

#8. Temperatute checking
# temp=int(input("enter temperature:"))
# if(temp>35):
#     print("Hot")
# elif(temp>25 and temp<35):
#     print("Warm")
# elif(temp>15 and temp<25):
#     print("normal")
# else:
#     print("Cold")

#9. Day number
# num=int(input("enter a number:"))
# if(num==1):
#     print("Monday")
# elif(num==2):
#     print("Tuesday")
# elif(num==3): 
#     print("Wednesday")
# elif(num==4):
#     print("Thursday")
# elif(num==5):
#     print("Friday")
# elif(num==6):
#     print("Saturday") 
# elif(num==7):
#     print("Sunday")
# else:
#   print("You have entered a invalid day number")

#10. Operators and Logical operators
# num=int(input("enter a number:"))
# if (num%3==0 and num%5==0):
#     print("number is divisible by both 3 and 5")
# else:
#     print("number is not divisible")

#11. Leap year checking
# year=int(input("enter a year:"))
# if(year%400==0):
#     print("leap year")
# elif(year%100!=0 and year%4==0):
#     print("leap year")
# else:
#     print("not a leap year")

#12. login validation
# username=input("Enter username: ")
# password=int(input("enter password: "))
# if(username=="admin" and password==12345):
#     print("login successful")
# else:
#     print("invalid credentials")

#13. electricity bill category
# units=int(input("enter units consumed: "))
# price=0
# if(units<=100):
#     price=(units*2)
#     print("price:",price)
# elif(units>100 and units<=200):
#     price=(100*2)+((units-100)*3)
#     print("price:",price)
# elif (units>200):
#     price=(100*2)+(100*3)+(units-200)*5
#     print("price:",price)

#14. triangle validity
# a=int(input("enter first angle: "))
# b=int(input("enter second angle: "))
# c=int(input("enter third angle: "))
# sum=a+b+c
# if(sum==180 and a>0 and b>0 and c>0):
#     print("yes it is a triangle")
# else:
#     print("it is not a triangle")

#15. smallest of three numbers
# num1=int(input("enter first number: "))
# num2=int(input("enter second number: "))
# num3=int(input("enter third number: "))
# if(num1<num2 and num1<num3):
#     print("num1 is smaller:", num1)
# elif(num2<num1 and num2<num3):
#     print("num2 is smaller:", num2)
# else:
#     print("num3 is smaller:", num3) 