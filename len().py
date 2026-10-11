tuple1 = (99,2,3,4,5,8,6,6,6,6,6)
print(len(tuple1))

#Sort the list by the length of the values

def myFunc(e):
 return len(e)
cars = ['Ford', 'Mitsubishi', 'BMW', 'VW']
cars.sort(key=myFunc)
print(cars)

#Sort the list by the length of the values and reverse

def myFunc(e):
 return len(e)
cars = ['Ford', 'Mitsubishi', 'BMW', 'VW']
cars.sort(reverse=True, key=myFunc)