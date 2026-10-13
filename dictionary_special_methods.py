#get() Get the value of the item

'''mydict = {
"Id": 101,
"name": "Merry",
"Age": 19
}
v = mydict.get("name")
print(v)'''

#copy() Returns a shallow copy of the dictionary *****************

'''mydict = {
"Id": 101,
"name": "jack",
"Age": 19
}
c = mydict.copy
print(c)'''

#pop() Removes the specified item from the dictionary

mydict = {
"Id": 101,
"name": "Merry",
"Age": 19
}
mydict.pop("Age")
print(mydict)

#sorted() Returns a sorted list of the dictionary's keys

names = {1:'Pune' ,2:'Satara' ,4:'Sangali' ,3:'Amravti' ,6:'Mumbai'}
#print a sorted list of the keys
print(sorted(names.keys()))
#print the sorted list with items.
print(sorted(names.items()))

#items() Returns a list containing a tuple for each key value pair

mydict = {
"Id": 101,
"name": "Merry",
"Age": 19
}
i = mydict.items()
print(i)

#popitem() Removes the last inserted item (in versions before 3.7, a random item is removed instead)

mydict = {
"Id": 101,
"name": "Merry",
"Age": 19
}
p = mydict.popitem()
print(p)

###update() Updates the dictionary with the specified key-value pairs

mydict = {
"Id": 101,
"name": "Merry",
"Age": 19
}
mydict.update({"City":"Pune"})
print(mydict)

#setdefault() Returns the value of the specified key. If the key does not exist: insert the key, with the specified value

mydict = {
"Id": 101,
"name": "Merry",
"Age": 19
}
mydict.setdefault("City","Pune")
print(mydict)





