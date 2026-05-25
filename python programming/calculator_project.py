#calculation project

num1=int(input("enter num1 number:"))
num2=int(input("enter num1 number:"))
operator=input()
if operator == "+":
    print(f"adddition of{num1+num2}")
elif operator == "-":
    print(f"subtraction of{num1-num2}")
elif operator == "/":
    print(f"division of{num1/num2}")
elif operator == "*":
    print(f"multipication of{num1*num2}")
else:
    print("invalid numbers")
