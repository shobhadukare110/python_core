'''t=(1,2,3)
print(t)
t[3]=22 # tuple only the read version not edit the tuple any way
print(t)'''

#list converted into tuple
l=[10,20,"hi",3+5j]
#print(l)
t=tuple(l)
print(t)

#inderxing
t=(10,20,"true","hi",30.5, 3+5j)
print(t[5])

#slicing
print(t[1:4])
print(t[0::2])

# addition in list ele
list=[1,2,3,4]
sum=0
for i in list:
   sum=sum+i
   print("sum", sum)



