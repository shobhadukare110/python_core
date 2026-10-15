str="Hello World"
print(len(str))

#replace() method replaces a specified phrase with another specified phrase.
str1 = "Java is a programming language"
str2 = str1.replace("Java", "Python")
print(str2)

#join() method takes all items in an iterable and joins them into one string. 
str3=""
list=['h','e','l','l','o']
str3=str3.join(list)
print(str3)

#index() method returns the index of the first occurrence of the specified value.
str4 = "Welcome"  
str5 = str4.index("c")  
print(str5)

str6 = "Welcome to the python"
str7 = str6.index("p",9,21)
print(str7)

#rindex() method returns the index of the last occurrence of the specified value.
str8="communication"
str9=str8.rindex("c")
print(str9)


#rfind() method returns the highest index of the substring if found in given string. If not found, it returns -1.
str12="communication"
str13=str12.rfind("c")
print(str13)

str14="communication"
str15=str14.rfind("z")
print(str15)








