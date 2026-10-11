#map()

def mycube(x):
 return x*x*x
list1 = [1,2,3,4,5]
newlist1 = list(map(mycube,list1))
print(newlist1)

#reverse()

fruits = ['apple', 'banana', 'cherry']
fruits.reverse()
print(fruits)