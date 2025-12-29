num=int(input("ENter the number"))
a=num%10#this will find last number
b=(num//10)%10
c=num//100
if a*a*a+b*b*b+c*c*c==num:
	print("It's an armstrong number")
else:
	print("It's not armstrong no.")