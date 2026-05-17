#1. Create a list of numbers and add 5 to each element. Store the result in a new list
list=[1,2,3,4,5]
newlist=[i + 5 for i in list]
print(newlist)

#2. Find the sum of all elements in a list using arithmetic operators
Num=[15,3,99,34]
sum1=sum(Num)
print(sum)

#3. Check if 'apple' exists in the list ['apple', 'banana', 'mango'] using membership operator.
fruits=['apple','banana','mango']
print('apple'in fruits)

#4. Create two lists with same values and check if they are identical using identity operator.
list1=[22,4,38,24,4]
list2=[22,4,38,24,4]
#print(id(list1))
#print(id(list2))
print(list1 is list2)

#5. Assign one list to another variable and check if both refer to same object using identity operator.
list=['apple','mango','banana']
var=list
print(var)

#6. Check if both 'apple' and 'mango' exist in a list using logical operator.
fruit1=['apple','mango','banana','grapes']
print('apple' and 'mango' in fruit1)

#7. Create a tuple
t = (5,10,15,20)
total = sum(t)
print(total)

#8. Check if number 10 exists in the tuple (5, 10, 15, 20).
tuple=(5, 10, 15, 20)
print(10 in tuple)

#9. Compare two tuples using identity operator.
t1=(10,20,30)
t2=(30,40,50)
#print(id(t1))
#print(id(t2))
print(t1 is t2)

#10. Check if both 5 and 15 exist in a tuple using logical operator.
t3=(5,10,15,20,25)
print(5 and 15 in t3)

#11. Create a set and multiply each element by 2 and store in a new set.
s = {1,2,3}
newset = {i*2 for i in s}
print(newset)

#12. Check if 'dog' exists in set {'cat', 'dog', 'lion'}
s1={'cat', 'dog', 'lion'}
print('dog' in s1)

#13. Compare two sets and check identity
s3={1,2,3,3}
s4={1,2,3,3}
print(id(s3))
print(id(s4))
print(s3 is s4)

#14. Check if both 'cat' and 'lion' exist in set using logical operator
set={'cat','dog','lion'}
print('cat' and 'lion' in set)

#15. Create a dictionary with salary and increase salary by 5000 using arithmetic operator
dict={'salary':5000}
dict['salary']=dict['salary'] + 5000
print(dict)

#16. Check if key 'age' exists in dictionary {'name':'John', 'age':25}
person = {'name':'John','age':25}
print('age' in person)

#17. Check if value 'Python' exists in dictionary {'course':'Python', 'duration':6}.
course = {'course':'Python','duration':6}
print('Python' in course.values())

#18. Compare two dictionaries using identity operator.
d1 = {'a':1}
d2 = {'a':1}
print(d1 is d2)

#19. Assign one dictionary to another variable and check identity.
d1 = {'a':1}
d2 = d1
print(d1 is d2)

#20. Check if both keys 'name' and 'age' exist in dictionary using logical operator
person = {'name':'John','age':25}
print('name' in person and 'age' in person)