# Python for Data Science, AI & Development 
IBM - Coursera

## Table of Contents


## Basics
```python
# This is a comment

# Concatenation
result = "Hello" + " John"

# Indexing
my_string="Hello"
char = my_string[0]

# Length
my_string="Hello"
length = len(my_string)

# Converts string to lowercase.
uppercase_text = my_string.lower()

# Prints the message or variable
print("Hello, world")
print(a+b)

# Operators
x = 9 y = 4 

result_add= x + y # Addition
result_sub= x - y # Subtraction
result_mul= x * y # Multiplication
result_div= x / y # Division
result_fdiv= x // y # Floor Division
result_mod= x % y # 

# Replaces substrings.
my_string="Hello"
new_text = my_string.replace("Hello", "Hi") 

# Slicing: Extracts a portion of the string.
my_string="Hello" substring = my_string[0:5]

# Splits string into a list based on a delimiter.
my_string="Hello"
split_text = my_string.split(",")

# Removes leading/trailing whitespace.
my_string="Hello"
trimmed = my_string.strip()

# Converts string to uppercase.
my_string="Hello"
uppercase_text = my_string.upper()    

# Assigns a value to a variable.
name="John" # assigning John to variable name
x = 5 # assigning 5 to variable x      
```

## Data Structure
### Creating a Dictionary
```python
dict_name = {} #Creates an empty dictionary
person = { "name": "John",  "age": 30, "city": "New York"}
```

### Accessing Values

```python
Value = dict_name["key_name"]
```

### Add or modify
```python
dict_name[key] = value
```

### del
```python
del dict_name[key]
```

### Key existence
```python
if "name" in person:
    print("Name exists in the dictionary.")
```

### Keys()

```python
keys_list = list(dict_name.keys())
```

### Values()

```python
values_list = list(dict_name.values())
```

### Items()

```python
items_list = list(dict_name.items())
```

### Sets

```python
set_name.add(element)
```

### Defining Sets

```python
empty_set = set() #Creating an Empty Set
fruits = {"apple", "banana", "orange"}
colors = ("orange", "red", "green")
```

### in
```python
element in set_name
```

### issubset()

```python
is_subset = set1.issubset(set2)
```

### issuperset()

```python
is_superset = set1.issuperset(set2)
```

### remove()

```python
set_name.remove(element)
```

### Set Operations

```python
union_set = set1.union(set2)
intersection_set = set1.intersection(set2)
difference_set = set1.difference(set2)
sym_diff_set = set1.symmetric_difference(set2)
```

##  Programmin Fundamentals

### Operator
```python
a == b # Equality
a != b # Inequality
a >= b # Greater than and less than
```

### Branching

#### The IF statement
```python
age = 20
if age >= 21:
    print("You can enter the bar.")
else:
    print("Sorry, you cannot enter.")
```

#### The ELIF Statement
```python
if age >= 21:
    print("You can enter the bar.")
elif age >= 18:
    print("You can watch a movie.")
else:
    print("Sorry, you cannot do either.")
```

### Logical operators

#### The NOT operator
```python
is_do_not_disturb = True
if not is_do_not_disturb:
    send_notification("New message received")
```

#### The AND operator
```python
has_valid_id_card = True
has_matching_fingerprint = True
if has_valid_id_card and has_matching_fingerprint:
    open_high_security_door()
```

#### The OR operator
```python
friend1_likes_comedy = True
friend2_likes_action = False
friend3_likes_drama = False
if friend1_likes_comedy or friend2_likes_action or friend3_likes_drama:
    choose a movie()
```

## Programming fundamentals

### AND
```python
statement1 and statement2 
```
### Class
```python
class Person: 
    def __init__(self, name, age): 
        self.name = name 
        self.age = age
```

### Define Function
```pyhton
def greet(name): print("Hello,", name)
```

```python
# Equal (==)
variable1 == variable2 

# for Loop
fruits = ["apple", "banana", "orange", "grape", "kiwi"] 
for fruit in fruits:
    print(fruit)

# Function call
function_name(arguments)

# Greater Than or Equal To(>=)
5 >= 5 and 9 >= 5 
# Output = True

# Greater Than(>)
variable1 > variable2 

# If Statement
if temperature > 30: 
    print("It's a hot day!")

# If-Elif-Else
score = 85  # Example score
if score >= 90:
    print("You got an A!")
elif score >= 80:
    print("You got a B.")
else:
    print("You need to work harder.")

# Output = You got a B.

# If-Else Statement
if age >= 18:
    print("You're an adult.")
else:
    print("You're not an adult yet.")

# Less Than or Equal To(<=)
size = 38 
max_size = 40 
size <= max_size 
# Ouput = True

# Less Than(<)
score = 60 
passing_score = 65 
score < passing_score 
Output = True

# Loop Controls
for: # Code to repeat 
    if # boolean statement
        break 
# NOT
isLocked = False
print(not isLocked)

# Not Equal(!=)	
variable1 != variable2 

# Object Creation
person1 = Person("Alice", 25)

# OR
"Farewell Party Invitation" 
grade = 12 
if grade == 11 or grade == 12:
    print("Farewell Party Invitation")
else:
    print("Not eligible") 
Output = True

# range()
range(5) #generates a sequence of integers from 0 to 4. 
range(2, 10) #generates a sequence of integers from 2 to 9. 
range(1, 11, 2) #generates odd integers from 1 to 9.

# Return Statement
return value 

# Try-Except Block
try: 
    num = int(input("Enter a number: ")) 
except ValueError: 
    print("Invalid input. Please enter a valid number.")

# Try-Except with Else Block
try: 
    num = int(input("Enter a number: ")) 
except ValueError: 
    print("Invalid input. Please enter a valid number") 
else: 
    print("You entered:", num)

# Try-Except with Finally Block
try: 
    file = open("data.txt", "r") 
    data = file.read() 
except FileNotFoundError: 
    print("File not found.") 
finally: 
    file.close()

# While Loop
count = 0 
while count < 5:
    print(count)
    count += 1
```

