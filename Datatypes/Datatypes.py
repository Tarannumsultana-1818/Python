#int
a=10
print(type(a))

#float
b=10.5
print(type(b))

#complex 
c=3+4j
print(type(c))

#none
x=None
print(type(x))

#string
name='tarannum'
print(name)


#list methods

#append()
number=[1,2,3]
number.append(4)
print(number)

#insert()
number.insert(1,10)
print(number)

#extend()
number.extend([5,6])
print(number)

#deleting methods

#remove()
number.remove(10)
print(number)

#pop()
number.pop(2)
print(number)

#clear()
number.clear()
print(number)

#index()
num=[10,20,30]
print(num.index(20))

#count()
nums=[1,2,22,2,3,2]
print(nums.count(2))

#sort
num=[5,2,3,7]
num.sort()
print(num)

#reverse
num=[0,1,2,3,3]
num.reverse()
print(num)
