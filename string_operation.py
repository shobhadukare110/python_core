str1 = "welcome" 
str2=str1.capitalize()   
print(str2) 
print(id(str1))
print(id(str2))

str3=str1.isupper()
print(str3)
str4=str1.lower()
print(str4)

# upper() converts all characters of a string into uppercase letters.
#lower() converts all characters of a string into lowercase letters.

str4=str1.islower()
print(str4)

str="Hello World"
print(len(str))

str6=str1.replace("java","python")
print(str6)

str7=""
list=['h','e','l','l','o']
str7=str7.join(list)
print(str7)
