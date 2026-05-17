#lstrip
text="   hello"
print(text.lstrip())

#rstrip
text2="hello guyzzz    "
print(text2.rstrip())

#join()
name=["Tarannum " ,"sultana"]

print(" ".join(name))


#set
sent = "Python is very easy to learn"
print(sent.split())
print("-".join(sent))




'''    
Task _
stng = "Python is very to learn."
i want both postive and negative slcing
use skip 4
[::skip]
[start:stop:skip]
[:stp:3]
'''

stng = "Python is very to learn."
#positive skip
print(stng[::4])

#start:stop:skip using positive skip
print(stng[0:20:4])

#negative skip
print(stng[::-4])



#list methods

#extend()-add value to end of the list
l1=[10,20,30]
l1.extend([4,5,6])
print(l1)

#reverse()-returns reverse of a string
l=[10,20,30,40]
l.reverse()
print(l)

#index()-returns position(index) value
l=[10,20,30,40]
print(l.index(30))

#count()-how many times a value appears
l=[10,20,30,20,30,20]
print(l.count(20))

#sort()-sorts the list in ascending order
l=[30,20,2]
l.sort()
print(l)