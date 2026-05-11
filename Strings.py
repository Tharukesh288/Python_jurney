# the quotes ''&""&''' ''' are used to define a string in python
# the single and double quotes are used for one line strings while the triple quotes are used for multi-line strings

course="python for beginners"
print(course[0]) #this prints the first charecter of the string it index starts form 0
print(course[-1]) #this prints the last charecter of the string it index starts from -1
print(course[0:6]) #this prints the charecters from index 0 to 5
print(course[:6]) #this also prints the charecters from index 0 to 5
print(course[6:]) #this prints the charecters from index 6 to the end of the string
print(course[:]) #this prints the entire string
print(course[0:]) #this also prints the entire string
print(course[0:100]) #this also prints the entire string because it exceeds the length of the string
print(course[0:6:2]) #this prints the charecters from index 0 to 5 with a step of 2
print(course[::2]) #this prints the entire string with a step of 2