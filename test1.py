num=int(input("Enter any number:"))
sum=0
temp=num
while(num>0):
   
   sum=sum+num*num*num
   num=num//10
print("sum is:",sum)
'''if(temp==sum):
   print("Given number is armstrong number")
else:
   print("Given number is not armstrong number")'''
