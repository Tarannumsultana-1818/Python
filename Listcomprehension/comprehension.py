#Easy Level

#1. Squares of Numbers: Create a list comprehension that stores the square of numbers from
#1 to 10.
num = [x**2 for x in range(1, 11)]
print(num)

#2. Convert Words to Uppercase: Given words = ['python','java','react','html'], create a list
#comprehension that converts all words to uppercase.
words = ['python','java','react','html']
to_upper=[w.upper() for w in words]
print(to_upper)

#3. Word Length List: Given words = ['apple','banana','kiwi','mango'], create a list
#comprehension that stores the length of each word.
words = ['apple','banana','kiwi','mango']
leng=[len(w) for w in words]
print(leng)

#4. Even Numbers List: From numbers 1–20, create a list containing only even numbers
#using list comprehension.
num=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
even=[even for even in num if even%2==0]
print(even)

#5. Unique Characters Set: Given word = 'programming', create a set comprehension to store
#unique characters.
word = 'programming'
unique_chars = {ch for ch in word}
print(unique_chars)

#Medium Level

#6. Replace Words Using If–Else: Given words = ['good','bad','nice','bad','excellent'], create a
#list comprehension that replaces 'bad' with 'good'.
words = ['good','bad','nice','bad','excellent']
result = ['good' if w == 'bad' else w for w in words]
print(result)

#7. Dictionary of Word Lengths: Given words = ['python','java','sql','react'], create a
#dictionary comprehension where key = word and value = length of word.
words = ['python','java','sql','react']
word_length = {word: len(word) for word in words}
print(word_length)

#8. Numbers and Cubes: From numbers 1–10, create a dictionary comprehension where key=number
#  and value = cube of the number.
numbers_cubes = {x: x**3 for x in range(1, 11)}
print(numbers_cubes)

#9. Uppercase Unique Words: Given words = ['python','java','python','react','java'], create a
#set comprehension that stores unique words in uppercase.
words = ['python','java','python','react','java']
result = {w.upper() for w in words}
print(result)

#10. Filter Long Words: Given words = ['apple','kiwi','banana','fig','mango'], create a list
#comprehension that stores words with length greater than 4.
words = ['apple','kiwi','banana','fig','mango']
res = [w for w in words if len(w) > 4]
print(res)

#Tricky Level

#11. Word Length Dictionary: Take a sentence from the user and create a dictionary
#comprehension where key = word and value = length of the word.
sentence = input("Enter a sentence: ")
words = sentence.split()
result = {w: len(w) for w in words}
print(result)

#12. Even/Odd Label: Create a list comprehension for numbers 1–10 that returns 'Even' if
#the number is even and 'Odd' if the number is odd.
numbers=[1,2,3,4,5,6,7,8,9,10]
result=['Even' if n%2==0 else 'Odd' for n in numbers]
print(result)

#13. Character Frequency Dictionary: Given word = 'banana', create a dictionary
#comprehension to count the frequency of each character.
word = "banana"
freq = {ch: word.count(ch) for ch in word}
print(freq)

#14. Words Starting With Vowel: Given words = ['apple','banana','orange','grape','umbrella'],
#create a list comprehension to store only words starting with vowels.
words = ['apple','banana','orange','grape','umbrella']
result = [w for w in words if w[0] in 'aeiou']
print(result)

#15. Tuple Word Analyzer: Given words = ('apple','banana','kiwi','grape'), create a list
#comprehension that stores (word, length_of_word).
words = ('apple','banana','kiwi','grape')
result = [(w, len(w)) for w in words]
print(result)

