#append() method adds an element to the end of the list. It can also add another list as a single element, creating a nested list.

'''fruits=["apple", "banana", "cherry", "date", "elderberry"]
fruits.append("orange")  # Adds "orange" to the end of the list
print(fruits)  # Prints the updated list

a = ["apple", "banana", "cherry"]
b = ["Ford", "BMW", "Volvo"]
a.append(b)  # Appends list b as a single element to list a
print(a)  # Prints the updated list a with b as a sublist'''

#clear() method removes all elements from the list, resulting in an empty list.

'''fruits = ["apple", "banana", "cherry"]
fruits.clear()
print(fruits)  # Prints an empty list: [] '''

#copy() method creates a shallow copy of the list, allowing you to create a new list with the same elements.

'''fruits = ["apple", "banana", "cherry"]
x = fruits.copy()
print(x)'''

#count() method returns the number of occurrences of a specified element in the list.

'''fruits = [1, 4, 2, 9, 7, 8, 9, 3, 1]
x = fruits.count(9)
print(x)  # Prints the count of occurrences of 9 in the list'''

#index() method returns the index of the first occurrence of a specified element in the list.

'''fruits = [4, 55, 64, 32, 16, 32]
x = fruits.index(32)
print(x)  # Prints the index of the first occurrence of 32 in the list  '''

#insert() method allows you to insert an element at a specific index in the list, shifting subsequent elements to the right.  

'''fruits = ['apple', 'banana', 'cherry']
fruits.insert(1, "orange")
print(fruits)  # Prints the updated list with "orange" inserted at index 1'''

#pop() method removes and returns the element at the specified index. If no index is specified, it removes and returns the last element of the list.

fruits = ['apple', 'banana', 'cherry']
fruits.pop(1)
print(fruits)  # Prints the updated list after removing the element at index 1