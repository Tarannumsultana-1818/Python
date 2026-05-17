import re

fruits=["apple","banana","mango"]
for i,fruit in enumerate (fruits):
    print(i,fruit)


    #decorater
    #it adds extra functionality to another function without changing its original code
    #it acts like wrapper around the function

    #list comprehension
    number=[1,2,3,4,5]

    squares=[x*x for x in number]
    print(squares)

    #regex
text="My name is sultana"
if re.search("sultana",text):
    print("found")