num=int(input("Enter any number:"))
sum=0
temp=num
while(num>0):
   rem=num%10
   sum=sum+rem**3
   num=num//10
print("reverse number is:",sum)
if(temp==sum):
   print("Given number is armstrong number")
else:
   print("Given number is not armstrong number")
