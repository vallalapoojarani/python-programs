#sum of 2 numbers
#num1=int(input())
#num2=int(input())
#print("sum of 2 numbers:",num1+num2)
#print("sum of 2 numbers:",num1+num2,sep="")
#print(f"sum:{num1+num2}")

#area of the circle
#radius=int(input())
#a=3.14*radius*radius
#print("area of the circle:",3.14*radius*radius)
#print("area of the circle:",a)
#print("area of the cricle:",3.14*(radius**2))

#quadratic equations
#a=int(input("give a:"))
#b=int(input("give b:"))
#c=int(input("give c:"))
#root1=0
#root2=0
#d=(b**2)-4*a*c
#root1=(-b+(d**(0.5)))/2*a
#root2=(-b-(d**(0.5)))/2*a
#print(f"roots:({root1},{root2})")


#swap 2 numbers with temporary varible
#a=int(input())
#b=int(input())
#temp=a
#a=b
#b=temp
#print(f"swap:{a}")
#print(f"swap:{b}")

#swap 2 numbers without temporary varible
a=int(input())
b=int(input())
a=a+b
b=a-b
a=a-b
print(a,b)