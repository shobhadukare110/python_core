#get() Get the value of the item

'''mydict = {
"Id": 101,
"name": "Merry",
"Age": 19
}
v = mydict.get("name")
print(v)'''

#copy() Returns a shallow copy of the dictionary *****************

mydict = {
"Id": 101,
"name": "jack",
"Age": 19
}
c = mydict.copy
print(c)

#pop() Removes the specified item from the dictionary

mydict = {
"Id": 101,
"name": "Merry",
"Age": 19
}
mydict.pop("Age")
print(mydict)



