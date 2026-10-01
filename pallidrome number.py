num=int (input("Enter any no:"))
rev=0
temp=num
while(num>0):
   rem=num%10
   rev=rev*10+rem
   num=num//10

print("reverse number is",rev)
if(temp==rev):
   print("given number is pallindrome number")
else:
   print("Give number is not pallidrome number")