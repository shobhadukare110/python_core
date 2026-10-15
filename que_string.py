#count the number of vowels in a string

s="programming"
count=0
for ch in s:
   if ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u':  
      count+=1
         
print("Total number of vowels in the string:", count)