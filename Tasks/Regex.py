import re
#Task 1: Create a class Numbers that returns numbers from 1 to n using iterator.
class Numbers:
    def __init__(self, n):
        self.n = n
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.n:
            num = self.current
            self.current += 1
            return num
        else:
            raise StopIteration
        
for i in Numbers(5):
    print(i)

#Task 2: Create a reverse iterator for list [10,20,30,40].
class ReverseList:
    def __init__(self, data):
        self.data = data
        self.index = len(data)

    def __iter__(self):
        return self

    def __next__(self):
        if self.index > 0:
            self.index -= 1
            return self.data[self.index]
        else:
            raise StopIteration

for i in ReverseList([10, 20, 30, 40]):
    print(i)

#Task 3: Create an iterator that returns only even numbers from a list.
class EvenIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.data):
            num = self.data[self.index]
            self.index += 1
            if num % 2 == 0:
                return num
        raise StopIteration

for i in EvenIterator([1,2,3,4,5,6]):
    print(i)

#Task 4: Create an iterator for string 'HELLO' to print characters one by one.
class StringIterator:
    def __init__(self, text):
        self.text = text
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.text):
            ch = self.text[self.index]
            self.index += 1
            return ch
        else:
            raise StopIteration

for ch in StringIterator("HELLO"):
    print(ch)

#Task 5: Create an infinite iterator that generates numbers starting from 1.
class InfiniteNumbers:
    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self

    def __next__(self):
        val = self.num
        self.num += 1
        return val

inf = InfiniteNumbers()
for _ in range(5):
    print(next(inf))

#GENERATORS (5 Tasks):

#Task 6: Write a generator that yields numbers from 1 to 5.
def gen_numbers():
    for i in range(1, 6):
        yield i

for i in gen_numbers():
    print(i)

#Task 7: Create a generator to yield squares up to n.
def square_gen(n):
    for i in range(1, n+1):
        yield i*i

for i in square_gen(5):
    print(i)

#Task 8: Create a Fibonacci generator.
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a+b

for i in fibonacci(6):
    print(i)

#Task 9: Generator to filter numbers divisible by 3 from a list.
def divisible_by_3(data):
    for i in data:
        if i % 3 == 0:
            yield i

for i in divisible_by_3([1,2,3,4,5,6,9]):
    print(i)

#Task 10: Create a generator expression for cubes and convert to list.
cubes = (x**3 for x in range(1, 6))
print(list(cubes))

#REGEX (5 Tasks):

#Task 11: Validate email using regex.
email = "test@gmail.com"
pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

print(bool(re.match(pattern, email)))

#Task 12: Extract numbers from string 'Order123 amount456'.
text = "Order123 amount456"
numbers = re.findall(r'\d+', text)

print(numbers)

#Task 13: Validate a 10-digit phone number.
phone = "9876543210"
pattern = r'^\d{10}$'

print(bool(re.match(pattern, phone)))

#Task 14: Replace spaces with underscores using regex.
text = "Hello World Python"
result = re.sub(r'\s+', '_', text)

print(result)

#Task 15: Match word 'python' ignoring case.
text = "I love Python"
match = re.search(r'python', text, re.IGNORECASE)

print(bool(match))