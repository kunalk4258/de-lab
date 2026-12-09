# Python Revision Notes
> Based on *Automate the Boring Stuff with Python (3rd Edition)* by Al Sweigart  
> Chapters 1–4 | Python 3

---

## Chapter 1 — Python Basics

### 1. Basic concepts

- **Expression:** Combination of values, operators and function calls that evaluates to a value.
- **Statement:** An instruction that performs an action.
- **Variable:** A named reference used to store a value.
- **Assignment (`=`):** Assigns a value to a variable.
- **REPL:** Read-Evaluate-Print Loop; runs Python instructions interactively.

```python
x = 10             # Assignment statement
y = x + 5          # Expression inside assignment
print(y)           # Function call
```

### 2. Basic data types

| Data type | Description | Example |
|---|---|---|
| `int` | Whole numbers | `10`, `-5` |
| `float` | Decimal numbers | `10.5`, `3.14` |
| `str` | Text | `"Python"` |
| `bool` | True or False | `True`, `False` |
| `NoneType` | Absence of a value | `None` |

```python
age = 23
height = 5.11
name = "Kunal"
is_employed = True
result = None

print(type(age))       # <class 'int'>
print(type(height))   # <class 'float'>
print(type(name))     # <class 'str'>
```

### 3. Operators

| Operator | Operation | Example | Result |
|---|---|---|---|
| `+` | Addition | `5 + 2` | `7` |
| `-` | Subtraction | `5 - 2` | `3` |
| `*` | Multiplication | `5 * 2` | `10` |
| `/` | Division | `5 / 2` | `2.5` |
| `//` | Floor division | `5 // 2` | `2` |
| `%` | Modulus (remainder) | `5 % 2` | `1` |
| `**` | Exponentiation | `5 ** 2` | `25` |

**Operator precedence (high to low):**

1. `()` — Parentheses
2. `**` — Exponentiation
3. `*`, `/`, `//`, `%` — Multiplication and division
4. `+`, `-` — Addition and subtraction

Use parentheses to make expressions clear.

```python
print(2 + 3 * 4)      # 14
print((2 + 3) * 4)    # 20
```

### 4. String operations

```python
first = "Hello"
second = "World"

print(first + " " + second)  # Hello World
print(first * 3)             # HelloHelloHello
```

- `+` concatenates strings.
- `*` repeats strings.
- You cannot directly concatenate a string and an integer.

```python
age = 23

# print("Age: " + age)       # TypeError
print("Age: " + str(age))    # Age: 23
```

### 5. Variables and naming rules

```python
name = "Kunal"
age = 23
total_marks = 450
```

Rules:
- Can contain letters, numbers and underscores.
- Cannot start with a number.
- Cannot use Python keywords.
- Variable names are case-sensitive.
- Use `snake_case` for variable names.

```python
name = "Kunal"
Name = "Rahul"    # Different variable
```

### 6. Comments

```python
# This is a single-line comment

"""
This is a multiline
string commonly used as
a documentation string.
"""
```

Comments explain code and are ignored by Python during execution.

### 7. Important built-in functions

| Function | Use | Example |
|---|---|---|
| `print()` | Display output | `print("Hello")` |
| `input()` | Accept user input | `input("Name: ")` |
| `len()` | Get length | `len("Python")` → `6` |
| `type()` | Check data type | `type(10)` |
| `str()` | Convert to string | `str(10)` |
| `int()` | Convert to integer | `int("10")` |
| `float()` | Convert to float | `float("10.5")` |
| `round()` | Round a number | `round(3.567, 2)` → `3.57` |
| `abs()` | Absolute value | `abs(-10)` → `10` |

**Important:** `input()` always returns a string.

```python
age = input("Enter age: ")
age = int(age)

print(age + 1)
```

### 8. f-strings

Used to insert variables and expressions directly into strings.

```python
name = "Kunal"
age = 23

print(f"My name is {name} and I am {age} years old.")
```

Formatting:

```python
price = 99.5678

print(f"{price:.2f}")     # 99.57
print(f"{price:,.2f}")    # 99.57 (with grouping for larger values)
print(f"{0.85:.2%}")      # 85.00%
```

### 9. Binary numbers

Computers represent data using binary digits: `0` and `1`.

- Binary is base 2.
- Decimal is base 10.
- Each binary position represents a power of 2.

```python
bin(10)    # '0b1010'
int('1010', 2)  # 10
```

---

## Chapter 2 — If-Else and Flow Control

### 1. Boolean values

Boolean data type has only two values:

```python
True
False
```

Remember: Python uses capital `T` and `F`.

### 2. Comparison operators

Comparison operators return `True` or `False`.

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

```python
age = 23

print(age == 23)  # True
print(age != 20)  # True
print(age >= 18)  # True
```

**Remember:**
- `=` assigns a value.
- `==` compares two values.

### 3. Boolean operators

| Operator | Meaning | Condition |
|---|---|---|
| `and` | Both conditions | Both must be True |
| `or` | Either condition | At least one True |
| `not` | Reverses result | True becomes False |

```python
age = 23
has_id = True

print(age >= 18 and has_id)  # True
print(age < 18 or has_id)    # True
print(not has_id)            # False
```

**Truth table:**

| A | B | A and B | A or B |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

`not True` → `False`  
`not False` → `True`

### 4. Mixing operators

You can combine comparison and Boolean operators.

```python
age = 23
salary = 40000

if age >= 18 and salary >= 30000:
    print("Eligible")
```

Use parentheses when conditions become complex.

```python
if (age >= 18 and salary >= 30000) or has_id:
    print("Allowed")
```

### 5. if statement

Executes a block only when the condition is True.

```python
age = 23

if age >= 18:
    print("Adult")
```

### 6. if-else statement

Chooses between two blocks.

```python
age = 17

if age >= 18:
    print("Adult")
else:
    print("Minor")
```

### 7. if-elif-else statement

Used when multiple conditions need to be checked.

```python
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")
```

Python checks conditions from top to bottom and executes the first matching block.

### 8. Truthy and Falsy values

Values that behave like False in conditions:

- `False`
- `None`
- `0` and `0.0`
- `""` (empty string)

Most other values are Truthy, including non-empty strings and non-zero numbers.

```python
name = ""

if name:
    print("Name exists")
else:
    print("Name is empty")
```

### 9. Important concepts

- Conditions must evaluate to a Boolean-like result.
- Indentation defines code blocks.
- Use `:` after `if`, `elif` and `else`.
- `elif` can appear multiple times.
- `else` is optional.
- Python executes only the first matching branch in an if-elif-else chain.

---

## Chapter 3 — Loops

Loops are used to execute a block of code repeatedly.

Python has two main loops:
- `while`
- `for`

### 1. while loop

Repeats as long as the condition is True.

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

Output: `1 2 3 4 5`

**Important:** Update the condition variable, otherwise an infinite loop may occur.

### 2. Infinite loop

A loop that never terminates on its own.

```python
while True:
    print("Running...")
```

Usually requires a `break` statement or another exit mechanism.

### 3. break statement

Immediately terminates the nearest enclosing loop.

```python
count = 1

while count <= 10:
    if count == 5:
        break

    print(count)
    count += 1
```

Output: `1 2 3 4`

### 4. continue statement

Skips the remaining code in the current iteration and moves to the next iteration.

```python
for i in range(1, 6):
    if i == 3:
        continue

    print(i)
```

Output: `1 2 4 5`

**Difference:**
- `break` → Exit the loop completely.
- `continue` → Skip the current iteration.

### 5. for loop

Used to iterate over a sequence or iterable.

```python
for i in range(5):
    print(i)
```

Output: `0 1 2 3 4`

### 6. range() function

Generates a sequence of integers.

**Three forms:**

```python
range(stop)
range(start, stop)
range(start, stop, step)
```

Examples:

```python
range(5)        # 0, 1, 2, 3, 4
range(2, 6)     # 2, 3, 4, 5
range(1, 10, 2) # 1, 3, 5, 7, 9
range(5, 0, -1) # 5, 4, 3, 2, 1
```

**Remember:**
- Start is inclusive.
- Stop is exclusive.
- Step determines the increment or decrement.
- Default start = `0`.
- Default step = `1`.

### 7. for vs while

| for loop | while loop |
|---|---|
| Iterates over an iterable | Runs while condition is True |
| Common for known iterations | Common for condition-based repetition |
| Automatically moves to next item | You usually update the condition yourself |

```python
# for loop
for i in range(5):
    print(i)

# Equivalent while loop
i = 0

while i < 5:
    print(i)
    i += 1
```

### 8. Importing modules

Modules contain reusable Python code, including functions and variables.

```python
import random

print(random.randint(1, 10))
```

Other examples:

```python
import math
import sys
import random
```

**Different import styles:**

```python
import random
random.randint(1, 10)

from random import randint
randint(1, 10)

import random as r
r.randint(1, 10)
```

Prefer importing only what you need. Avoid `from module import *` because it can cause naming conflicts.

### 9. Useful random functions

```python
import random

random.randint(1, 10)       # Integer between 1 and 10 (inclusive)
random.choice(["A", "B"])   # Random element
random.shuffle([1, 2, 3])   # Shuffles a list in place
```

### 10. sys.exit()

Used to terminate a program early.

```python
import sys

name = input("Enter name: ")

if name == "":
    sys.exit()

print(f"Hello, {name}")
```

### 11. Nested loops

A loop inside another loop.

```python
for i in range(3):
    for j in range(2):
        print(i, j)
```

The inner loop completes all its iterations for each outer-loop iteration.

### 12. Loop control summary

| Keyword | Purpose |
|---|---|
| `break` | Exit nearest loop |
| `continue` | Skip current iteration |
| `pass` | Do nothing; placeholder |
| `range()` | Generate integer sequence |
| `sys.exit()` | Terminate program |

---

## Chapter 4 — Functions

Functions are reusable blocks of code that perform a particular task.

Benefits:
- Code reusability.
- Less duplication.
- Easier debugging.
- Better readability.
- Easier maintenance.

### 1. Defining and calling functions

```python
def greet():
    print("Hello!")

greet()  # Function call
```

- `def` defines a function.
- Function body contains its instructions.
- Calling the function executes its body.
- Defining a function does not automatically execute it.

### 2. Parameters and arguments

- **Parameter:** Variable defined in the function definition.
- **Argument:** Actual value passed during the function call.

```python
def greet(name):      # name = parameter
    print(f"Hello {name}")

greet("Kunal")        # "Kunal" = argument
```

### 3. Multiple parameters

```python
def add(a, b):
    print(a + b)

add(10, 20)
```

### 4. Return statement

`return` sends a value back to the caller.

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)  # 30
```

**print vs return:**

| print() | return |
|---|---|
| Displays output | Sends value back |
| Mainly for displaying information | Used to produce a result |
| Does not provide a usable result to the caller | Can be stored or reused |

```python
def add_print(a, b):
    print(a + b)

def add_return(a, b):
    return a + b

x = add_print(5, 10)   # Prints 15
y = add_return(5, 10)  # Stores 15

print(x)  # None
print(y)  # 15
```

### 5. None value

`None` represents the absence of a value.

A function without an explicit return statement returns `None`.

```python
def greet():
    print("Hello")

result = greet()

print(result)  # None
```

### 6. Keyword and positional arguments

**Positional arguments:** Values are assigned based on their position.

```python
def introduce(name, age):
    print(name, age)

introduce("Kunal", 23)
```

**Keyword arguments:** Values are assigned using parameter names.

```python
introduce(age=23, name="Kunal")
```

Keyword arguments make function calls more readable.

### 7. Default parameter values

A parameter can have a default value.

```python
def greet(name="Guest"):
    print(f"Hello {name}")

greet()          # Hello Guest
greet("Kunal")   # Hello Kunal
```

Default parameters must come after non-default parameters.

```python
def calculate(a, b=10):
    return a + b
```

### 8. Local and global scope

**Local variable:** Created inside a function. Accessible within that function's local scope.

**Global variable:** Created outside functions. Accessible throughout the module.

```python
name = "Kunal"  # Global variable

def greet():
    age = 23    # Local variable
    print(name)
    print(age)

greet()
```

### 9. Scope rules

- Local variables cannot normally be accessed outside their function.
- Functions can read global variables.
- Local and global variables can have the same name.
- A local variable takes precedence inside its function.

```python
x = 10

def test():
    x = 20
    print(x)

test()      # 20
print(x)    # 10
```

### 10. global keyword

Used to modify a global variable from inside a function.

```python
count = 0

def update():
    global count
    count += 1

update()
print(count)  # 1
```

Avoid unnecessary use of global variables. Prefer passing arguments and returning values.

### 11. Call stack

The call stack keeps track of active function calls.

When a function calls another function:
1. The new function is added to the call stack.
2. Its instructions execute.
3. When it finishes, it is removed from the stack.
4. Execution returns to the previous function.

```python
def first():
    second()

def second():
    print("Inside second")

first()
```

### 12. Exception handling

Exceptions are errors that occur while a program is running.

Use `try` and `except` to handle expected errors.

```python
try:
    number = int(input("Enter a number: "))
    print(100 / number)

except ValueError:
    print("Enter a valid integer.")

except ZeroDivisionError:
    print("Cannot divide by zero.")
```

**Important:**
- `try` → Code that might raise an exception.
- `except` → Handles a matching exception.
- Multiple `except` blocks are allowed.
- Catch specific exceptions instead of using a bare `except`.

### 13. Exception handling with else and finally

```python
try:
    number = int(input("Enter number: "))
    result = 100 / number

except ValueError:
    print("Invalid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print(result)

finally:
    print("Execution completed.")
```

- `else` executes when no exception occurs.
- `finally` executes whether an exception occurs or not.

---

## Quick Revision — Chapters 1–4

| Concept | Remember |
|---|---|
| Expression | Evaluates to a value |
| Variable | Stores a reference to a value |
| `input()` | Always returns a string |
| `int()` | Converts to integer |
| `//` | Floor division |
| `%` | Remainder |
| `**` | Exponentiation |
| `==` | Comparison |
| `=` | Assignment |
| `and` | Both conditions True |
| `or` | At least one condition True |
| `not` | Reverses Boolean result |
| `if-elif-else` | Conditional execution |
| `while` | Repeats while condition is True |
| `for` | Iterates over an iterable |
| `range()` | Generates integer sequence |
| `break` | Exits loop |
| `continue` | Skips current iteration |
| `import` | Imports a module |
| `def` | Defines a function |
| Parameter | Variable in function definition |
| Argument | Value passed to function |
| `return` | Sends a value back |
| `None` | Represents no value |
| Local scope | Inside a function |
| Global scope | Outside functions |
| `try-except` | Handles exceptions |

---

## Common Mistakes to Avoid

1. Using `=` instead of `==` in a condition.
2. Forgetting that `input()` returns a string.
3. Forgetting indentation after `if`, `for`, `while` or `def`.
4. Creating an infinite `while` loop by not updating its condition.
5. Forgetting that `range()` excludes the stop value.
6. Confusing `break` with `continue`.
7. Expecting `print()` to return a value.
8. Forgetting to call a function after defining it.
9. Trying to access a local variable outside its function.
10. Using broad exception handling instead of specific exceptions.
