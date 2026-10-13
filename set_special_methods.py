#pop() The pop() method removes a random item from the set. This method returns the removed item

flowers = {"rose", "lotus", "lily"}
flowers.pop()
print(flowers)

#discard() The discard() method removes the specified item from the set. This method does not raise an error if the specified item does not exist

flowers = {"rose", "lotus", "lily"}
flowers.discard("lily")
print(flowers)

#update() The update() method updates the current set, by adding items from another set (or any other iterable).

a = {"lotus", "rose", "lily"}
b = {"Python", "Java", "C"}
a.update(b)
print(a)

#union() The union() method returns a set that contains all items from the original set, and all items from the specified set(s).

a = {"lotus", "rose", "lily"}
b = {"Python", "Java", "C"}
c = a.union(b)
print(c)

#intersection() The intersection() method returns a set that contains all items that are present in both sets.

a = {"lotus", "rose", "lily", "C"}
b = {"Python", "Java", "C"}
c = a.intersection(b)
print(c)

#difference() The difference() method returns a set that contains all items from the original set, that are not present in the specified set.
a = {"lotus", "rose", "lily"}
b = {"Python", "Java", "C"}
c = a.difference(b)
print(c)

#issubset() The issubset() method returns True if all items in the set exists in the specified set, otherwise it retuns False.

a = {"lotus", "rose", "lily"}
b = {"Python", "Java", "C"}   
print(a.issubset(b))

#symmetric_difference() The symmetric_difference() method returns a set that contains all items from both sets, except items that are present in both sets.

x = {"apple", "banana", "cherry"}
y = {"orange", "grapes", "apple"}
z = x.symmetric_difference(y)
print(z)

#insersection_update() The intersection_update() method removes the items in this set that are not present in other, specified set(s).

x = {"a", "b", "c"}
y = {"c", "d", "e"}
z = {"f", "g", "c"}
x.intersection_update(y, z)
print(x)
