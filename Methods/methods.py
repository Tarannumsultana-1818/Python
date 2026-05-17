'''Level 1 – Concept Practice Mini Projects
🔹 String Project – Text Analyzer
Problem:
Take a sentence from the user and analyze it.
Tasks
Count total characters
Count total words
Convert to uppercase and lowercase
Replace a word
Find how many times a word appears'''

sent = input("Enter a sentence: ")
# Total characters
char_count = len(sent)

# Total words
words = sent.split()
word_count = len(words)

# Uppercase and lowercase
upper_text = sent.upper()
lower_text = sent.lower()

# Replace a word
replaced = sent.replace("python", "java")

# Count how many times a word appears
count_word = sent.count("python")

print("Total characters:", char_count)
print("Total words:", word_count)
print("Uppercase:", upper_text)
print("Lowercase:", lower_text)
print("After replace:", replaced)
print("Word appearance:", count_word)


'''
Task 2: 🔹 List Project – Student Marks Manager
Tasks
● Store marks of students in a list
● Add new marks
● Find highest mark
● Find lowest mark
● Calculate average
'''
marks = [80,75,66,74]
print(marks)

m = int(input("Enter the new marks: "))
marks.append(m)

print("Marks list:", marks)

# Highest mark
print("Highest mark:", max(marks))

# Lowest mark
print("Lowest mark:", min(marks))

# Average marks
avg = sum(marks) / len(marks)
print("Average marks:", avg)


'''

Task 3: Set Project – Unique Visitor System
Objective
Create a program that:
● Stores visitor names
● Removes duplicate visitors
● Displays unique visitors
● Shows total unique visitor count
'''
# Store visitor names
visitors = ["Ali", "Sara", "John", "Ali", "Sara", "David"]

# Remove duplicates using set
unique_visitors = set(visitors)

# Display unique visitors
print("Unique Visitors:", unique_visitors)

# Total unique visitor count
print("Total Unique Visitors:", len(unique_visitors))


''' 
Task 4: Dictionary Project – Student Database
Tasks
● Store student name and marks
● Add new student
● Update marks
● Print all students
'''
# Store student name and marks
students = {"Ali": 85, "Sara": 90, "John": 78}

# Add new student
name = input("Enter new student name: ")
marks = int(input("Enter marks: "))
students[name] = marks

# Update marks
update_name = input("Enter student name to update marks: ")
new_marks = int(input("Enter new marks: "))
students[update_name] = new_marks

# Print all students
print("Student Database:")
for name, marks in students.items():
    print(name, ":", marks)
