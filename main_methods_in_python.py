#len()
#min()

tuple1 = (99,2,3,4,5,8,6,6,6,6,6)
print(min(tuple1))

#max()
tuple1 = (99,2,3,4,5,8,6,6,6,6,6)
print(max(tuple1))

#sum() Gives the sum of element in the tuple as an output
tuple1 = (99,2,3,4,5,8,6,6,6,6,6)
print(sum(tuple1))

#count() Gives the count of  element repeated in the tuple as an output
tuple1 = (99,2,3,4,5,8,6,6,6,6,6)
print(tuple1.count(6))

#index() It searches for a given element from the start of the list and returns the index of the first ocurrence of the element

tuple1 = (99,2,3,4,5,8,6,6,6,6,6)
print(tuple1.index(8) )
print(len(tuple1))

#reversed() The reversed() method computes the reverse of a given sequence object and returns it in the form of a list

tuple1 = (99,2,3,4,5,8,6,6,6,6,6)
t=tuple(reversed(tuple1))
print(t)

#sorted  Note: You cannot sort a list that contains BOTH string values and numeric values

tuple1 = (99,2,3,4,5,8,6,6,6,6,6)
s = tuple(sorted(tuple1))
print(s)

#map() The map() function executes a specified function for each item in an iterable. The item is sent to the function as a parameter
def sq(x):
 return x*x
t=(1,2,3,4,5,6,7)
ut = map(sq,t)
print(list(ut))