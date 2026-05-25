m=int(input("maths marks:"))
s=int(input("science marks:"))
p=int(input("physics marks:"))
total=m+s+p
average=total/3
percentage=(total/300)*100
grade=""
if percentage > 90:
    grade="A"
elif percentage > 80:
    grade="B"
elif percentage > 70:
    grade="C"
elif percentage > 60:
    grade="D"
else:
    grade="p"
print(total)
print(average)
print(grade)