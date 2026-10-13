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