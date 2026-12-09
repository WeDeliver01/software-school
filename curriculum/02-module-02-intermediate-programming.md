# Module 02: Intermediate Programming and Software Logic

*Software Engineering Academy · Programme A: Software Engineering*
*Instructional design pack · Beginner to intermediate · 5-6 weeks · 20 lessons · Version 1.0*

Module 02 moves students from writing simple Python instructions to building structured applications.

The central change is that students will stop thinking of a programme as a collection of isolated commands. They will learn to organise information, repeat operations, create reusable functions, handle errors and design software using objects.

The module culminates in a command-line business management system. This is the first substantial project where students combine multiple programming concepts into one application.

## 1. Module specification

| Attribute | Specification |
|---|---|
| Estimated duration | 5-6 weeks |
| Lessons | 20 |
| Study commitment | 8-10 hours/week |
| Primary language | Python |

#### Prerequisites

- Module 01 completed.
- Basic Python syntax.
- Variables and data types.
- Operators and user input.
- Conditional statements.
- Basic debugging.

#### Learning outcomes

By the end of this module, students should be able to:

- Store and manipulate collections of information.
- Use lists, tuples, sets and dictionaries appropriately.
- Implement loops and nested loops.
- Create reusable functions.
- Understand parameters, arguments, return values and scope.
- Manipulate strings.
- Read from and write to files.
- Handle exceptions and invalid input.
- Understand object-oriented programming.
- Create classes and instantiate objects.
- Apply encapsulation, inheritance and composition.
- Understand basic algorithms and computational complexity.
- Search and sort collections of data.
- Organise Python code into modules.
- Use basic command-line tools.
- Track code changes using Git and GitHub.
- Build a structured business management application.

## 2. The 20-lesson curriculum

| # | Lesson | Focus |
|---|---|---|
| 01 | Introduction to Data Structures | Why applications need to organise collections of information. |
| 02 | Python Lists | Creating, accessing, modifying and removing list elements. |
| 03 | Tuples and Sets | Immutable collections and unique values. |
| 04 | Dictionaries | Working with key-value pairs and structured records. |
| 05 | Loops and Iteration | For loops, while loops and iteration. |
| 06 | Nested Loops and Complex Logic | Combining repetition and decision-making. |
| 07 | Functions and Reusable Code | Creating functions and organising program logic. |
| 08 | Parameters, Arguments and Return Values | Passing information into and out of functions. |
| 09 | Scope and Variable Lifetime | Local and global variables. |
| 10 | String Manipulation | Searching, formatting, splitting and joining strings. |
| 11 | File Handling | Reading and writing text and CSV files. |
| 12 | Exception Handling | Managing runtime errors using try, except and finally. |
| 13 | Introduction to Object-Oriented Programming | Classes, objects, attributes and methods. |
| 14 | Encapsulation and Object Design | Organising data and behaviour responsibly. |
| 15 | Inheritance and Composition | Reusing behaviour and designing object relationships. |
| 16 | Algorithms and Computational Complexity | Understanding algorithm efficiency. |
| 17 | Searching and Sorting Algorithms | Linear search, binary search and sorting. |
| 18 | Python Modules and Project Structure | Imports, packages and separating responsibilities. |
| 19 | Command Line and Version Control | Terminal basics, Git and GitHub. |
| 20 | Project: Business Management System | Build an integrated command-line application. |

## 3. Detailed instructional design

### Lesson 01: Introduction to Data Structures

*Programming foundations · 40-50 minutes*

#### Learning objectives

- Explain why data structures are necessary.
- Understand the difference between a single variable and a collection.
- Identify common Python collection types.
- Select a suitable data structure for a basic problem.

#### Narration script

In our previous module, we learned how to store information using variables.

But imagine building an application for a business that has 500 customers.

Would you create 500 individual variables, one for each customer?

That would be extremely difficult to manage.

Instead, programming languages provide data structures. These allow us to organise multiple pieces of information in a structured way.

Python provides several built-in data structures, including lists, tuples, sets and dictionaries.

Each structure has its own characteristics and is useful for different situations.

A list allows us to store an ordered collection of items. A tuple is similar, but is designed for values that should not be changed. A set stores unique values, while a dictionary stores information using key-value pairs.

Learning when to use each structure is an important part of becoming a software engineer.

Throughout this module, we will use these structures to build applications that manage increasingly complex information.

#### Visual direction

- A desk buried in 500 sticky notes, each labelled customer_1, customer_2 and so on, collapsing into a single labelled container called customers.
- Four shelves appear side by side for list, tuple, set and dictionary, each with an icon for ordered, mutable, unique or key-value.
- Comparison table that fills in row by row as each structure is introduced.

#### Demonstration

```python
customer_name = "Ashley"

customers = ["Ashley", "Refiloe", "Sibusiso"]

customer_details = {
    "name": "Ashley",
    "city": "Pretoria"
}
```

#### Knowledge check

1. Why would 500 individual customer variables be difficult to manage?

2. Which structure stores key-value pairs?

3. Which structure stores unique values?

4. Which Python structure is ordered and mutable?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Each value needs its own name, so you cannot loop over them, count them, sort them or add a new customer without writing new code. A single collection solves all four problems.
2. A dictionary (dict).
3. A set.
4. A list.

#### Practical exercise

Create a simple representation of a bakery's business information using:

- A variable for its name.
- A list of products.
- A tuple for its opening hours.
- A set of product categories.
- A dictionary for business contact information.

**Competency:** `PYTHON_DATA_STRUCTURES_01`

### Lesson 02: Python Lists

*Python data structures · 50-60 minutes*

#### Learning objectives

- Create lists.
- Access elements using indexes.
- Modify list elements.
- Add and remove elements.
- Understand list length.
- Iterate through a list.

#### Narration script

A list is one of the most frequently used data structures in Python.

It allows us to store multiple values inside a single variable.

Imagine a courier business that needs to keep track of its deliveries.

Instead of creating a separate variable for every delivery, we can create a list containing all the delivery references.

Python lists are ordered, meaning each item has a position. These positions are called indexes.

Python uses zero-based indexing. This means the first item is at index zero, the second item is at index one, and so on.

Lists are also mutable. This means we can change them after creating them.

We can add new items, remove existing items and modify values.

Lists become especially powerful when combined with loops and functions, which we will explore in later lessons.

#### Visual direction

- A row of numbered boxes labelled 0 to 4 holding product names, with an index pointer moving as items are read.
- Live code view of append, insert, remove and pop, with the box row animating after each call.
- Slicing shown as a highlighted window sliding across the boxes, with the start included and the stop excluded.

#### Code demonstration

```python
deliveries = [
    "DC001",
    "DC002",
    "DC003"
]

print(deliveries[0])

deliveries.append("DC004")

deliveries.remove("DC002")

print(len(deliveries))
print(deliveries)
```

#### Practical exercise

Create a product inventory list.

The programme must:

- Create a list containing five products.
- Display the first product.
- Add another product.
- Remove one product.
- Display the total number of products.
- Display the updated list.

#### Knowledge check

1. What index does the first item in a Python list have?

2. What is the difference between append() and insert()?

3. What does prices[1:3] return for prices = [10, 20, 30, 40]?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. 0. Python lists are zero-indexed, so the last item of a list of length n is at index n - 1, or index -1.
2. append(x) adds x to the end of the list. insert(i, x) places x at position i and shifts later items one place to the right.
3. [20, 30]. The slice starts at index 1 and stops before index 3.

**Competency:** `PYTHON_LISTS_01`

### Lesson 03: Tuples and Sets

*Python data structures · 40-50 minutes*

#### Learning objectives

- Create tuples.
- Understand immutability.
- Create sets.
- Understand uniqueness.
- Convert between basic collection types.

#### Narration script

Lists are useful, but not every collection of information should be changed.

Python provides tuples for storing ordered collections that are immutable.

Immutable means that once a tuple is created, its individual elements cannot be reassigned.

Consider the days of the week or fixed coordinates. These are examples of information that might be represented using tuples.

Python also provides sets.

A set is a collection that stores unique values. If you add the same value more than once, the set will only retain one occurrence.

Imagine a business collecting the email addresses of customers who subscribed to a newsletter.

If the same customer subscribes twice, you do not necessarily want two identical entries.

A set can help eliminate duplicate values.

Understanding these differences will help you select the right structure when designing applications.

#### Visual direction

- A tuple drawn as a sealed box with a padlock icon beside an open list box, with an attempted change bouncing off the tuple.
- Venn diagram of two customer sets showing union, intersection and difference as each operation is run.
- A list with duplicate email addresses passed through set(), with the duplicates fading out.

#### Code demonstration

```python
opening_hours = ("08:00", "17:00")

product_categories = {
    "Cakes",
    "Bread",
    "Platters",
    "Cakes"
}

print(opening_hours)
print(product_categories)
```

#### Practical exercise

A business needs to store:

- Its fixed operating days.
- A collection of unique customer email addresses.
- Students must use an appropriate tuple and set.

#### Knowledge check

1. Why might you use a tuple instead of a list?

2. What happens to duplicate values when a list is converted to a set?

3. Which set operation returns items that appear in both sets?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. For a fixed group of values that should not change, such as coordinates or a record returned from a function. Tuples are immutable, which prevents accidental changes, and they can be used as dictionary keys.
2. They are removed. A set keeps only one copy of each value, and it does not keep the original order.
3. Intersection, written a & b or a.intersection(b).

**Competency:** `PYTHON_COLLECTIONS_02`

### Lesson 04: Dictionaries

*Python data structures · 50-60 minutes*

#### Learning objectives

- Create dictionaries.
- Access values through keys.
- Add, update and remove key-value pairs.
- Iterate through dictionaries.
- Represent real-world records.

#### Narration script

A dictionary is a data structure that stores information as key-value pairs.

Think about a customer record.

A customer has a name, email address, telephone number and location.

We can represent that information in a dictionary, where each field has a key and each key points to a value.

This makes it easy to access specific information without needing to remember its numerical position in a list.

For example, if we want a customer's email address, we can access it using the email key.

Dictionaries are particularly useful when working with structured records such as customers, products, employees and transactions.

Later in this programme, you will see similar structures when working with databases and APIs.

#### Visual direction

- A filing cabinet where each drawer label is a key (name, email, balance) and the drawer contents are the values.
- Live code view of reading with square brackets and get(), with a missing key producing a KeyError beside get() returning None.
- A loop over items() animating each key and value pair moving into a printed report.

#### Code demonstration

```python
customer = {
    "id": 1,
    "name": "Ashley",
    "email": "ashley@example.com",
    "city": "Pretoria"
}

print(customer["name"])

customer["city"] = "Johannesburg"

customer["phone"] = "0123456789"

print(customer)
```

#### Practical exercise

Create a dictionary representing a product with:

- Product ID.
- Product name.
- Category.
- Price.
- Stock quantity.
- Then update the stock quantity and display the product details.

#### Knowledge check

1. What is the difference between customer["email"] and customer.get("email")?

2. Can two entries in one dictionary share the same key?

3. Which method lets you loop over both keys and values at the same time?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Square brackets raise a KeyError if the key does not exist. get() returns None, or a default you supply, instead of raising an error.
2. No. Keys are unique. Assigning to an existing key replaces its value.
3. items(), as in for key, value in customer.items():

**Competency:** `PYTHON_DICTIONARIES_01`

### Lesson 05: Loops and Iteration

*Programming logic · 50-60 minutes*

#### Learning objectives

- Understand repetition in programming.
- Use for loops.
- Use while loops.
- Understand loop conditions.
- Use break and continue.
- Iterate over collections.

#### Narration script

Imagine that you have an application containing 1,000 customers.

You want to display the name of every customer.

You could write 1,000 print statements, but that would be inefficient and difficult to maintain.

Instead, we use loops.

A loop allows a programme to repeat a set of instructions.

Python provides two commonly used loop structures: for loops and while loops.

A for loop is particularly useful when you want to iterate over a collection of items.

A while loop repeats instructions while a particular condition remains true.

Loops are fundamental to programming because applications constantly need to process collections of information, perform repeated calculations and execute tasks until a condition is satisfied.

As we progress, you will use loops in almost every substantial application you build.

#### Visual direction

- A conveyor belt carrying list items under a for loop label, with each item highlighted as the loop body runs.
- A while loop drawn as a circular track with the condition as a gate that closes when it becomes False.
- Side by side runs of break and continue on the same list, showing where the loop exits and where an item is skipped.

#### Code demonstration

```python
customers = [
    "Ashley",
    "Refiloe",
    "Sibusiso"
]

for customer in customers:
    print(customer)
```

A while loop:

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

#### Practical exercise

Create a programme that:

- Stores five customer names.
- Iterates over the collection.
- Displays each name.
- Counts the total number of customers.
- Displays the final count.

#### Knowledge check

1. When is a while loop more suitable than a for loop?

2. What causes an infinite loop?

3. What is the difference between break and continue?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. When the number of repetitions is not known in advance and the loop must run until a condition changes, such as asking for input until it is valid.
2. A loop condition that never becomes False, usually because the variable it checks is never updated inside the loop.
3. break exits the loop immediately. continue skips the rest of the current iteration and moves on to the next one.

**Competency:** `PYTHON_LOOPS_01`

### Lesson 06: Nested Loops and Complex Logic

*Programming logic · 45-60 minutes*

#### Learning objectives

- Understand nested loops.
- Combine loops and conditions.
- Understand how loop execution works.
- Avoid unnecessary repetition.
- Trace program execution.

#### Narration script

Sometimes a problem requires more than one loop.

A nested loop is a loop placed inside another loop.

Imagine an application that needs to display the products available in several categories.

The outer loop could iterate through the categories. The inner loop could iterate through the products in each category.

Each time the outer loop moves to another category, the inner loop processes its collection.

Nested loops are useful, but they can become expensive when working with large amounts of information.

This is why software engineers need to understand not only how to write loops, but also how they execute.

You should always consider whether a simpler solution is possible before introducing additional complexity.

#### Visual direction

- Grid animation for a nested loop: the outer loop moves down the rows while the inner loop sweeps across each row.
- Counter overlay showing the inner body running rows times columns, for example 3 x 4 = 12 executions.
- Flowchart of a compound condition with and, or and not inside a loop, used to filter overdue invoices.

#### Code demonstration

```python
categories = {
    "Bakery": ["Cake", "Bread"],
    "Florist": ["Roses", "Tulips"],
    "Platters": ["Fruit platter", "Snack platter"]
}

for category, products in categories.items():
    print(category)

    for product in products:
        print("-", product)
```

#### Practical exercise

Create a classroom marks application that:

- Stores three students.
- Stores three marks for each student.
- Displays each student's name and marks.
- Calculates each student's average.

#### Knowledge check

1. If an outer loop runs 5 times and an inner loop runs 4 times per outer iteration, how many times does the inner body run?

2. Why can deeply nested loops become a problem?

3. How can you make complex conditions easier to read?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. 20 times (5 x 4).
2. They are harder to read and test, and the number of operations grows quickly with input size, which can make the program slow.
3. Break them into well-named Boolean variables or helper functions, and use parentheses to make the intended order of evaluation explicit.

**Competency:** `PYTHON_LOOPS_02`

## 4. Detailed instructional design (continued)

### Lesson 07: Functions and Reusable Code

*Programming structure · 50-60 minutes*

#### Learning objectives

- Explain why functions are important.
- Define and call functions.
- Understand function execution.
- Organise code into reusable blocks.
- Apply functions to real-world problems.

#### Narration script

As programmes become larger, writing every instruction in one place becomes difficult.

Imagine a business application that needs to calculate the total price of an order in several different parts of the programme.

We could write the same calculation repeatedly, but that creates unnecessary duplication.

Instead, we can create a function.

A function is a reusable block of code designed to perform a particular task.

We define a function using the def keyword in Python. Once it has been defined, we can call it whenever we need that functionality.

Functions help us organise applications into smaller, understandable pieces.

A well-designed function should generally have a clear responsibility. For example, one function might calculate an order total, while another displays the order summary.

This makes software easier to understand, test, maintain and improve.

#### Visual direction

- A long repeated block of code collapsing into one named function box that is then called three times.
- Anatomy labels on a function definition: def keyword, name, parameters, colon, indented body and return.
- Call stack animation showing the program jump into the function and back to the line after the call.

#### Code demonstration

```python
def calculate_total():
    price = 100
    quantity = 3

    total = price * quantity

    print(total)

calculate_total()
```

#### Practical exercise

Create three functions:

- display_welcome() displays a welcome message.
- display_products() displays a list of products.
- display_goodbye() displays a closing message.
- Call all three functions in the correct order.

#### Knowledge check

1. Why do developers put code into functions?

2. What is the difference between defining and calling a function?

3. What does a function return if it has no return statement?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. To reuse logic without copying it, give a block of work a clear name, test it on its own and change it in one place.
2. Defining with def creates the function and stores it. Calling it by name with parentheses runs its body.
3. None.

**Competency:** `PYTHON_FUNCTIONS_01`

### Lesson 08: Parameters, Arguments and Return Values

*Programming structure · 55-65 minutes*

#### Learning objectives

- Understand parameters and arguments.
- Pass information into functions.
- Return values from functions.
- Use default parameters.
- Understand why returning values is useful.

#### Narration script

In our previous lesson, we learned how to create functions.

However, functions become much more useful when they can receive information and return results.

A parameter is a variable defined in a function's definition. It represents information that the function expects to receive.

An argument is the actual value supplied when the function is called.

Consider a function that calculates the total cost of an order.

We can pass the product price and quantity into the function rather than hardcoding those values.

The function can then calculate the result and return it.

A return statement sends a value back to the part of the programme that called the function.

This allows us to reuse the result in other calculations, store it in a variable or display it to the user.

Understanding parameters and return values is essential because most professional applications are built using functions that communicate with one another.

#### Visual direction

- A function drawn as a machine with labelled input slots (parameters) and an output chute (return value).
- Side by side calls using positional arguments, keyword arguments and a default value, with the bound values shown.
- A print-versus-return comparison: the printed value appears on screen, while the returned value flows into a variable for later use.

#### Code demonstration

```python
def calculate_total(price, quantity):
    return price * quantity

order_total = calculate_total(150, 3)

print(order_total)
```

#### Practical exercise

Create a function named calculate_delivery_fee.

It should:

- Accept a distance in kilometres.
- Accept a rate per kilometre.
- Calculate and return the delivery fee.

#### Example

```python
fee = calculate_delivery_fee(20, 1.50)
```

Expected result: 30.0

#### Knowledge check

1. What is the difference between a parameter and an argument?

2. Why is returning a value usually better than printing it inside a function?

3. What is a default parameter value?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A parameter is the name in the function definition. An argument is the actual value passed when the function is called.
2. A returned value can be stored, tested and passed to other code. A printed value is only displayed and cannot be reused.
3. A value used when the caller does not supply that argument, as in def greet(name, greeting="Hello"):

**Competency:** `PYTHON_FUNCTIONS_02`

### Lesson 09: Scope and Variable Lifetime

*Programming structure · 40-50 minutes*

#### Learning objectives

- Understand variable scope.
- Distinguish local and global variables.
- Understand variable lifetime.
- Avoid unnecessary global state.
- Pass information between functions correctly.

#### Narration script

Not every variable in a programme is accessible from every location.

This is because programming languages use scope.

Scope describes where a variable can be accessed.

A local variable is created inside a function and is normally accessible only within that function.

A global variable is defined outside functions and can be accessed from other parts of the programme, subject to Python's rules.

Consider a customer management application. You might have one function that calculates a customer's balance and another that displays the result.

Instead of making every variable global, you can pass information into functions and return results.

This approach makes your application easier to understand and reduces unexpected changes to shared information.

As applications become larger, controlling how information is accessed becomes increasingly important.

#### Visual direction

- Nested boxes for the global scope and a function's local scope, with variables appearing inside the box where they are created.
- A local variable fading out when the function returns, to show its lifetime ending.
- A shadowing example where a local total hides the global total, with arrows showing which one each line reads.

#### Code demonstration

```python
business_name = "Delicate Bakery"

def display_business():
    customer_count = 25

    print(business_name)
    print(customer_count)

display_business()
```

#### Practical exercise

Create two functions:

- One calculates the total value of inventory.
- Another displays the calculated value.
- Pass the result between functions using return values rather than relying on unnecessary global variables.

#### Knowledge check

1. What is a local variable?

2. Why should you avoid relying on global variables?

3. What happens to a function's local variables after the function returns?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A variable created inside a function. It exists only while that function runs and cannot be accessed from outside it.
2. Any part of the program can change them, which makes behaviour harder to predict, test and debug. Passing values in and returning results is clearer.
3. They are discarded. A new set is created the next time the function is called.

**Competency:** `PYTHON_FUNCTIONS_03`

### Lesson 10: String Manipulation

*Data manipulation · 50-60 minutes*

#### Learning objectives

- Manipulate strings.
- Access characters and substrings.
- Use common string methods.
- Format strings.
- Split and join strings.
- Validate basic text input.

#### Narration script

Applications work with much more than numbers.

They also process names, addresses, email addresses, product descriptions and messages.

In Python, text is represented using strings.

String manipulation means changing, examining or extracting information from text.

For example, you might need to remove unnecessary spaces from a customer's name, convert an email address to lowercase or check whether a product description contains a particular word.

Python provides built-in string methods to help us do this.

We can use upper and lower to change letter case, strip to remove surrounding whitespace, replace to substitute text and split to divide a string into smaller pieces.

These operations are useful in almost every application that collects information from users.

#### Visual direction

- A string drawn as a row of indexed characters, with slicing and negative indices highlighted.
- Method chain animation: "  Jane DOE  " passing through strip(), lower() and title() one step at a time.
- f-string template with placeholders filling in from variables to build an invoice line.

#### Code demonstration

```python
customer_name = "  ASHLEY BALOYI  "

clean_name = customer_name.strip().title()

email = "ASHLEY@EXAMPLE.COM"

clean_email = email.lower()

print(clean_name)
print(clean_email)
```

#### Practical exercise

Create a customer information cleaner that:

- Accepts a customer's name.
- Removes unnecessary spaces.
- Formats the name correctly.
- Converts an email address to lowercase.
- Displays the cleaned information.

#### Knowledge check

1. Are Python strings mutable?

2. What does "a,b,c".split(",") return?

3. Why are f-strings preferred for building output text?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. No. String methods return a new string and leave the original unchanged.
2. The list ["a", "b", "c"].
3. They place variables and expressions directly in the text, which is shorter and easier to read than concatenation and handles conversion to text automatically.

**Competency:** `PYTHON_STRINGS_01`

### Lesson 11: File Handling

*Data persistence · 55-65 minutes*

#### Learning objectives

- Explain file persistence.
- Open and close files.
- Read text files.
- Write and append to files.
- Understand file modes.
- Use context managers.

#### Narration script

So far, most of our programmes have stored information while they are running.

But what happens when we close the programme?

In many cases, the information stored in variables disappears.

Real applications need ways to preserve information so it can be accessed later.

This is called persistence.

One basic method is storing information in files.

Python allows us to open files, read their contents, write new information and append information to existing files.

We use different file modes depending on what we want to do.

The read mode allows us to read a file. The write mode creates or overwrites a file. The append mode adds information without removing existing contents.

A useful Python feature is the with statement. It manages the file resource and ensures that the file is properly closed when we finish working with it.

File handling introduces an important idea: our applications can now remember information beyond a single execution.

#### Visual direction

- File lifecycle diagram: open, read or write, close, with the with statement drawn as a box that closes the file automatically.
- Terminal and editor side by side as a script appends lines to a CSV file and the file updates live.
- Mode cards for "r", "w" and "a", with "w" shown wiping existing contents before writing.

#### Code demonstration

```sql
with open("customers.txt", "w") as file:
    file.write("Ashley\n")
    file.write("Refiloe\n")

with open("customers.txt", "r") as file:
    customers = file.read()

print(customers)
```

#### Practical exercise

Build a customer registration programme that:

- Accepts a customer name and email address.
- Saves the details to a text file.
- Reads the saved information.
- Displays all registered customers.

Important engineering note: Text files are suitable for introductory exercises. They are not a replacement for a proper database in a multi-user production application.

#### Knowledge check

1. Why is the with statement recommended when working with files?

2. What is the difference between opening a file with "w" and with "a"?

3. Which exception is raised when you open a file that does not exist for reading?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It closes the file automatically when the block ends, even if an error occurs, which prevents leaked file handles and lost writes.
2. "w" creates the file or erases its existing contents before writing. "a" adds new content to the end and keeps existing contents.
3. FileNotFoundError.

**Competency:** `PYTHON_FILE_HANDLING_01`

### Lesson 12: Exception Handling

*Reliable programming · 50-60 minutes*

#### Learning objectives

- Explain exceptions.
- Understand common runtime errors.
- Use try and except.
- Understand else and finally.
- Raise exceptions.
- Build more reliable input handling.

#### Narration script

Software does not always receive perfect information.

Users can enter incorrect values, files can be missing and calculations can fail.

A professional application should handle these situations rather than unexpectedly crashing.

Python provides exception handling to manage errors that occur while a programme is running.

We use try to identify code that might produce an exception. We use except to define what should happen when a particular exception occurs.

We can also use else for instructions that should execute when no exception occurs, and finally for instructions that should execute regardless of whether an exception occurred.

We should handle specific exceptions whenever possible rather than catching every possible error without understanding it.

Exception handling is an important part of building software that people can rely on.

#### Visual direction

- A program running into a red error wall, then the same program with a try block catching the error and showing a friendly message.
- Flow diagram of try, except, else and finally with arrows for the success path and the error path.
- Comparison of a bare except catching everything beside a specific except ValueError.

#### Code demonstration

```python
try:
    age = int(input("Enter your age: "))

    print("Your age is:", age)

except ValueError:
    print("Please enter a valid whole number.")
```

#### Practical exercise

Improve the previous customer registration application:

- Reject empty names.
- Handle invalid email input.
- Handle file access errors.
- Display useful error messages.
- Prevent invalid information from being saved.

#### Knowledge check

1. Why should you catch specific exceptions instead of using a bare except?

2. When does a finally block run?

3. What does raise do?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A bare except also hides unexpected errors and bugs, such as typos or KeyboardInterrupt. Catching specific exceptions handles only the failures you planned for.
2. Always, whether or not an exception occurred, which makes it suitable for clean-up.
3. It signals an error deliberately, for example raise ValueError("Amount must be positive"), so the caller can handle an invalid situation.

**Competency:** `PYTHON_EXCEPTIONS_01`

### Lesson 13: Introduction to Object-Oriented Programming

*Object-oriented programming · 60-70 minutes*

#### Learning objectives

- Explain object-oriented programming.
- Understand classes and objects.
- Create classes.
- Define attributes and methods.
- Instantiate objects.
- Understand constructors.

#### Narration script

As software applications become larger, we need better ways to organise related information and behaviour.

Object-oriented programming, commonly called OOP, is a programming approach that organises software around objects.

An object represents something that has information and behaviour.

Consider a product in an inventory application.

A product has information such as a name, price and quantity. It can also have behaviours, such as updating its stock quantity.

We can represent this using a class.

A class acts as a blueprint that describes what an object should contain and what it should be able to do.

When we create an object from a class, we call that process instantiation.

The object receives its own attributes and can use the methods defined by its class.

Object-oriented programming helps us model complex systems using concepts that are easier to organise and maintain.

#### Visual direction

- A blueprint labelled Customer class producing three customer objects, each with its own name and balance.
- Anatomy labels on a class: class keyword, __init__, self, attributes and methods.
- Method call animation showing self pointing to the specific object the method was called on.

#### Code demonstration

```python
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print(self.name)
        print(self.price)
        print(self.quantity)

product_one = Product("Chocolate Cake", 250, 10)

product_one.display_product()
```

#### Practical exercise

Create a Customer class with:

- Customer name.
- Email address.
- Telephone number.
- A method to display customer information.
- Create at least three customer objects.

#### Knowledge check

1. What is the difference between a class and an object?

2. What does __init__ do?

3. What does self refer to inside a method?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A class is a blueprint that defines attributes and behaviour. An object is an instance created from that class with its own data.
2. It initialises a new object, setting its starting attributes when the object is created.
3. The particular object the method is being called on.

**Competency:** `PYTHON_OOP_01`

### Lesson 14: Encapsulation and Object Design

*Object-oriented programming · 50-60 minutes*

#### Learning objectives

- Explain encapsulation.
- Understand public and conventionally private attributes.
- Use properties and methods.
- Protect object state through validation.
- Design classes with clear responsibilities.

#### Narration script

Creating classes and objects is only the beginning of object-oriented programming.

We also need to think about how information should be accessed and modified.

This brings us to encapsulation.

Encapsulation is the principle of grouping data and related behaviour together while controlling how the internal state of an object is accessed.

Imagine an inventory system.

A product has a stock quantity. We do not want other parts of the application changing that quantity to an invalid value.

We can provide a method that validates changes before updating the stock.

Python does not enforce private attributes in exactly the same way as some other languages. However, naming conventions and properties help developers communicate and manage access.

Good object design also means keeping responsibilities clear. A product should manage product-related information, not perform unrelated tasks such as sending customer marketing emails.

#### Visual direction

- A bank-account object drawn as a vault where the balance can only change through deposit and withdraw buttons.
- Attempted direct change of _balance shown with a warning label explaining the convention.
- A @property getter shown reading the balance while validation inside withdraw rejects an overdraft.

#### Code demonstration

```python
class Product:
    def __init__(self, name, quantity):
        self.name = name
        self._quantity = quantity

    @property
    def quantity(self):
        return self._quantity

    def add_stock(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self._quantity += amount

product = Product("Bread", 20)

product.add_stock(5)

print(product.quantity)
```

#### Practical exercise

Extend the product class:

- Prevent negative stock additions.
- Add a method to remove stock.
- Prevent removal of more stock than available.
- Provide a method that returns the current stock level.

#### Knowledge check

1. What is encapsulation?

2. What does a leading underscore on an attribute name signal in Python?

3. Why validate inside a method such as withdraw() rather than in every place it is called?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Keeping an object's data and the rules that protect it together, and exposing controlled methods instead of letting outside code change internal state directly.
2. That the attribute is internal and should not be accessed directly from outside the class. Python does not enforce it, but developers follow the convention.
3. The rule then lives in one place, so every caller is protected and the rule only needs changing once.

**Competency:** `PYTHON_OOP_02`

### Lesson 15: Inheritance and Composition

*Object-oriented programming · 55-65 minutes*

#### Learning objectives

- Explain inheritance.
- Create parent and child classes.
- Understand method overriding.
- Explain composition.
- Distinguish inheritance from composition.

#### Narration script

When building larger applications, we often discover that different objects share similar characteristics.

For example, a business management system might contain different types of employees.

A driver and an administrator are both employees. They may share information such as a name and employee number, but they also have different responsibilities.

Inheritance allows one class to reuse or extend the behaviour of another class.

The original class is called the parent class, and the class that inherits from it is called the child class.

A child class can add new methods or override inherited methods.

Another important concept is composition.

Composition describes a relationship where one object contains or uses another object as part of its functionality.

For example, an order can contain multiple order items.

Both concepts are useful, but inheritance should not be used simply because two objects share a few attributes. Good software design requires us to understand the relationships between objects.

#### Visual direction

- Class hierarchy diagram with Employee at the top and Manager and Contractor inheriting from it.
- An "is a" arrow for inheritance beside a "has a" arrow for composition, using Invoice has LineItems.
- Method override shown by calling the same method on two subclasses and getting different output.

#### Code demonstration

Inheritance:

```python
class Employee:
    def __init__(self, name):
        self.name = name

    def work(self):
        print("Employee is working")

class Driver(Employee):
    def deliver(self):
        print(self.name, "is delivering an order")

driver = Driver("Sibusiso")

driver.work()
driver.deliver()
```

Composition:

```python
class OrderItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

class Order:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)
```

#### Practical exercise

Create:

- A parent Employee class.
- A child Driver class.
- A child Administrator class.
- An Order class containing multiple order items.
- Explain why composition is suitable for the relationship between an order and its items.

#### Knowledge check

1. What is the difference between inheritance and composition?

2. What does super().__init__() do?

3. Why do many engineers prefer composition over deep inheritance hierarchies?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Inheritance models an "is a" relationship, where a subclass reuses and extends a parent class. Composition models a "has a" relationship, where an object contains other objects.
2. It calls the parent class's initialiser so the inherited attributes are set up before the subclass adds its own.
3. Composition keeps classes loosely coupled and easier to change. Deep hierarchies spread behaviour across many levels, so a change to a parent can break subclasses unexpectedly.

**Competency:** `PYTHON_OOP_03`

### Lesson 16: Algorithms and Computational Complexity

*Algorithmic thinking · 55-65 minutes*

#### Learning objectives

- Understand algorithm efficiency.
- Explain time complexity at an introductory level.
- Understand Big O notation.
- Recognise constant, linear and quadratic growth.
- Compare different approaches to solving problems.

#### Narration script

Two programmes can produce exactly the same result but use very different amounts of computing resources.

This is why software engineers need to think about algorithm efficiency.

Algorithmic complexity describes how the resource requirements of an algorithm change as the amount of input increases.

One commonly used measurement is time complexity.

We often describe time complexity using Big O notation.

Constant time, represented by O of one, means the amount of work does not grow with the size of the input in the way we are measuring.

Linear time, O of n, means the work grows roughly in proportion to the number of items.

Quadratic time, O of n squared, often appears when we have nested loops that each process the input collection.

You do not need to become an algorithm specialist in this lesson. The goal is to understand that the way you write code can affect how well it performs as an application grows.

#### Visual direction

- A growth chart with O(1), O(log n), O(n), O(n log n) and O(n squared) curves drawn as input size increases.
- A step counter running alongside a linear loop and a nested loop for the same input, showing the gap widening.
- Everyday analogies on cards: looking up a page number, scanning a list, comparing every pair.

#### Demonstration

```python
# Linear example: O(n)

numbers = [1, 2, 3, 4, 5]

for number in numbers:
    print(number)

# Quadratic example: O(n²)

numbers = [1, 2, 3, 4, 5]

for first in numbers:
    for second in numbers:
        print(first, second)
```

#### Practical exercise

Students should:

- Identify the number of iterations in each example.
- Explain why nested loops can become expensive.
- Compare an operation that processes 10 items with one that processes 1,000 items.

#### Knowledge check

1. What does Big O notation describe?

2. What is the time complexity of checking every item in a list once?

3. Why does O(n squared) become a problem for large inputs?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. How the running time or memory use of an algorithm grows as the input size grows, focusing on the dominant term.
2. O(n), linear time.
3. The work grows with the square of the input size, so doubling the input roughly quadruples the time.

**Competency:** `ALGORITHMS_01`

### Lesson 17: Searching and Sorting Algorithms

*Algorithmic thinking · 60-70 minutes*

#### Learning objectives

- Understand linear search.
- Understand binary search.
- Explain why binary search requires sorted data.
- Understand sorting.
- Implement basic searching and sorting algorithms.

#### Narration script

Many applications need to find information.

Imagine an inventory system containing thousands of products. A user wants to find a particular product by its identification number.

Searching algorithms help us locate information within collections.

Linear search checks items one by one until it finds the requested value or reaches the end.

Binary search works differently. It repeatedly divides a sorted collection into smaller sections, eliminating half of the remaining search space at each step.

This makes binary search much more efficient for large, sorted collections.

Sorting algorithms organise information into a particular order.

For example, a business might want to display products from the cheapest to the most expensive.

Understanding these algorithms helps you make better decisions when building applications that work with large collections of data.

#### Visual direction

- Linear search animation checking boxes one by one beside binary search halving a sorted row.
- Sorting animation with bars swapping places for a simple sort, then the same data sorted instantly with sorted().
- Step counters showing how many comparisons each search used on 1,000 items.

#### Code demonstration: linear search

```python
def linear_search(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index

    return -1

products = ["Bread", "Cake", "Milk"]

print(linear_search(products, "Cake"))
```

#### Code demonstration: binary search

```python
def binary_search(numbers, target):
    low = 0
    high = len(numbers) - 1

    while low <= high:
        middle = (low + high) // 2

        if numbers[middle] == target:
            return middle

        elif numbers[middle] < target:
            low = middle + 1

        else:
            high = middle - 1

    return -1

numbers = [10, 20, 30, 40, 50]

print(binary_search(numbers, 40))
```

#### Practical exercise

Create an application that:

- Stores a collection of product prices.
- Searches for a particular price.
- Sorts the prices in ascending order.
- Displays the sorted collection.

Students should implement at least one search algorithm themselves, rather than relying exclusively on Python's built-in functions.

#### Knowledge check

1. What condition must be true before binary search can be used?

2. What is the time complexity of binary search?

3. Why do developers usually use sorted() or list.sort() rather than writing their own sort?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The data must be sorted.
2. O(log n), because each step halves the remaining search space.
3. They are well tested and efficient (O(n log n)), and they support custom ordering with the key argument.

**Competency:** `ALGORITHMS_02`

### Lesson 18: Python Modules and Project Structure

*Software organisation · 50-60 minutes*

#### Learning objectives

- Explain modules.
- Import functions and classes.
- Create custom Python modules.
- Organise application files.
- Understand the purpose of if __name__ == "__main__":.

#### Narration script

So far, most of our programmes have been written inside individual files.

But professional applications can contain hundreds or even thousands of files.

Keeping everything in one file would make the application difficult to maintain.

Python allows us to organise code into modules.

A module is a Python file that can contain functions, classes and variables that other files can import.

For example, we could create one module for customer management and another for inventory management.

Our main application can import these modules and use their functionality.

This separation allows us to organise code according to its responsibilities.

We can also use the main execution guard to ensure that certain instructions only run when a file is executed directly, rather than when it is imported by another file.

This is an important step towards building larger, maintainable applications.

#### Visual direction

- A single long script splitting into modules (models.py, services.py, storage.py, main.py) inside a project folder tree.
- Import arrows drawn between modules, with a circular import highlighted as a warning.
- Terminal capture creating a virtual environment, installing a package and writing requirements.txt.

#### Demonstration

Project structure:

```text
business_app/
├── main.py
├── customers.py
└── products.py
```

customers.py:

```python
def display_customer(name):
    print("Customer:", name)
```

main.py:

```python
from customers import display_customer

if __name__ == "__main__":
    display_customer("Ashley")
```

#### Practical exercise

Create a small application with:

```python
main.py

customers.py

products.py

reports.py
```

Move related functions into their respective files and import them into the main application.

#### Knowledge check

1. What does if __name__ == "__main__": do?

2. Why use a virtual environment?

3. What is requirements.txt used for?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It runs the block only when the file is executed directly, not when it is imported as a module.
2. To give each project its own isolated set of installed packages and versions, so projects do not conflict.
3. It lists the packages a project depends on, so the environment can be recreated with pip install -r requirements.txt.

**Competency:** `PYTHON_MODULES_01`

### Lesson 19: Command Line and Version Control

*Professional development practices · 60-75 minutes*

#### Learning objectives

- Understand the command line.
- Navigate directories.
- Execute Python files from a terminal.
- Understand version control.
- Create Git repositories.
- Commit changes.
- Push code to GitHub.

#### Narration script

Software engineers need more than a code editor.

They also need to understand how to interact with their computers through the command line.

The command line allows you to execute commands by typing instructions into a terminal.

You can use it to navigate folders, create directories, run programmes and manage development tools.

Another essential tool is version control.

Imagine working on an application for several months. You make changes, introduce new features and fix bugs.

What happens if a change breaks something that was working previously?

Version control allows you to track changes to your code over time.

Git is a widely used version control system. GitHub provides a platform for hosting Git repositories and collaborating with other developers.

A commit records a set of changes. A push sends local commits to a remote repository.

Version control is not just a tool for large development teams. Individual software engineers should use it from the beginning of their careers.

#### Visual direction

- Terminal capture of navigation commands (pwd, ls, cd, mkdir) with the folder tree updating beside it.
- Git workflow diagram: working directory, staging area and repository, with add and commit moving changes between them.
- A commit history drawn as a timeline with meaningful messages and a branch splitting off and merging back.

#### Essential commands

```bash
pwd
ls
cd business_app
mkdir customers
python main.py

git init
git status
git add .
git commit -m "Initial application"
git remote add origin REPOSITORY_URL
git push -u origin main
```

Explain that commands can differ slightly across operating systems and repository configurations.

#### Practical exercise

Students must:

- Create a GitHub account.
- Create a repository.
- Initialise Git in their project folder.
- Add and commit their code.
- Push the project to GitHub.
- Make a change and create a second commit.
- View the project's commit history.

#### Knowledge check

1. What is the difference between git add and git commit?

2. What makes a good commit message?

3. Why should .gitignore exclude files such as .env and virtual environment folders?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. git add stages changes for the next commit. git commit records the staged changes as a snapshot in the repository history.
2. A short, specific summary of what changed and why, written in the imperative, for example "Add validation for negative amounts".
3. They contain secrets or machine-specific, regenerable files that should not be shared or stored in the repository.

**Competency:** `GIT_FOUNDATIONS_01`

## 5. Lesson 20: Final project: Business Management System

Major module assessment Estimated duration: 8-12 hours

This is the most important assessment in Module 02.

Students must build a small business management application using the programming concepts they have learned.

The project introduces students to the way real business software is structured.

#### Project scenario

A small business needs a system to manage its customers, products, inventory and sales transactions.

Currently, the business manages everything manually. The owner wants a basic application that can:

- Register customers.
- Maintain a product catalogue.
- Track inventory.
- Record sales.
- Calculate transaction totals.
- Generate basic business reports.
- Save information between application sessions.
- Students must build this application using Python.

#### Functional requirements

| Feature | Required functionality |
|---|---|
| Customer management | Register, view and search customers |
| Product management | Create and view products |
| Inventory | Add and remove stock |
| Sales | Record transactions |
| Calculations | Calculate order totals |
| Reporting | Display sales and inventory summaries |
| Persistence | Save and retrieve application data |
| Validation | Reject invalid information |
| Navigation | Provide a command-line menu |

#### Recommended application architecture

Students should organise their applications into separate modules.

```text
business-management-system/
│
├── main.py
│
├── models/
│   ├── customer.py
│   ├── product.py
│   └── transaction.py
│
├── services/
│   ├── customer_service.py
│   ├── inventory_service.py
│   ├── sales_service.py
│   └── reporting_service.py
│
├── storage/
│   ├── customer_data.json
│   ├── product_data.json
│   └── transaction_data.json
│
├── utils/
│   ├── validators.py
│   └── formatting.py
│
├── tests/
│   ├── test_customers.py
│   ├── test_inventory.py
│   └── test_sales.py
│
├── README.md
└── requirements.txt
```

JSON is introduced here as a simple structured file format. Students should learn to serialise and deserialise their data using Python's built-in json module.

This prepares them for the database concepts introduced in Module 06.

#### Required classes

**Customer**

```python
class Customer:
    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email
```

**Product**

```python
class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def add_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        self.stock += quantity

    def remove_stock(self, quantity):
        if quantity <= 0 or quantity > self.stock:
            raise ValueError("Invalid stock quantity")

        self.stock -= quantity
```

**Transaction**

```python
class Transaction:
    def __init__(self, transaction_id, customer):
        self.transaction_id = transaction_id
        self.customer = customer
        self.items = []

    def add_item(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Invalid quantity")

        if quantity > product.stock:
            raise ValueError("Insufficient stock")

        self.items.append({
            "product": product,
            "quantity": quantity
        })

    def calculate_total(self):
        total = 0

        for item in self.items:
            total += (
                item["product"].price *
                item["quantity"]
            )

        return total
```

These are starter examples. Students must complete the application, implement persistence, ensure stock is only deducted when a sale is successfully recorded and handle the relevant errors.

#### Required command-line interface

The application should provide a menu similar to this:

```text
BUSINESS MANAGEMENT SYSTEM
MAIN MENU

1. Customer management
2. Product management
3. Inventory management
4. Record a sale
5. Business reports
6. Save application data
0. Exit application

Select an option to continue: _
```

#### Project assessment rubric

Total: 100 marks

| Assessment category | Marks |
|---|---|
| Lists, dictionaries and collections | 10 |
| Loops and conditional logic | 10 |
| Functions and code reuse | 10 |
| Object-oriented programming | 15 |
| File handling and persistence | 15 |
| Exception handling and validation | 10 |
| Application functionality | 15 |
| Project structure and Git usage | 5 |
| Code explanation and understanding | 10 |
| Total | 100 |

Passing standard: 70%, with mandatory minimums for application functionality, persistence and error handling.

#### Automated test scenarios

The assessment engine should include at least these scenarios:

| Test | Scenario | Expected outcome |
|---|---|---|
| 01 | Register a valid customer | Customer saved |
| 02 | Register duplicate customer ID | Rejected |
| 03 | Create a valid product | Product saved |
| 04 | Add positive stock | Stock increases |
| 05 | Add negative stock | Rejected |
| 06 | Sell available stock | Sale recorded |
| 07 | Sell more than available stock | Rejected |
| 08 | Calculate multi-product sale | Correct total |
| 09 | Restart application | Previous data restored |
| 10 | Search for existing customer | Correct customer returned |
| 11 | Search for missing customer | Appropriate response |
| 12 | Generate sales report | Correct figures displayed |

The automated grader should run the student's actual application through a defined interface, preferably with testable service functions separated from interactive terminal input.

## 6. AI tutor specification for Module 02

Module 02 introduces more complex concepts. The tutor must now be capable of examining code structure, not just explaining individual lines.

#### Additional tutor capabilities

| Capability | Example |
|---|---|
| Code explanation | Explain how a nested loop works |
| Code review | Identify duplicated functions |
| Debugging assistance | Explain why a function returns None |
| OOP guidance | Explain the relationship between classes |
| Algorithm tutoring | Compare linear and binary search |
| Architecture guidance | Recommend how to divide a project into modules |
| Git assistance | Explain commits and repository history |
| Project feedback | Identify missing project requirements |

#### Example: debugging a student's code

Student submission:

```python
def calculate_total(price, quantity):
    total = price * quantity

result = calculate_total(100, 3)

print(result)
```

> **AI tutor response:** Your function successfully calculates the total internally, but it does not send the result back to the part of the programme that called it.
>
> Consider the difference between displaying a value and returning a value.
>
> Here is a hint: Python uses a specific keyword to send a result back from a function.
>
> Can you identify which keyword you need?

The tutor should allow the student to attempt the correction before showing a complete solution.

## 7. Module 02 competency map

The academy should track the following competencies independently.

| Competency | Expected evidence |
|---|---|
| PYTHON_DATA_STRUCTURES_01 | Select appropriate collections |
| PYTHON_LISTS_01 | Manipulate lists |
| PYTHON_COLLECTIONS_02 | Use tuples and sets |
| PYTHON_DICTIONARIES_01 | Manage structured records |
| PYTHON_LOOPS_01 | Implement loops |
| PYTHON_LOOPS_02 | Implement nested loops |
| PYTHON_FUNCTIONS_01 | Create reusable functions |
| PYTHON_FUNCTIONS_02 | Use parameters and returns |
| PYTHON_FUNCTIONS_03 | Manage scope |
| PYTHON_STRINGS_01 | Manipulate strings |
| PYTHON_FILE_HANDLING_01 | Read and write files |
| PYTHON_EXCEPTIONS_01 | Handle exceptions |
| PYTHON_OOP_01 | Create classes and objects |
| PYTHON_OOP_02 | Apply encapsulation |
| PYTHON_OOP_03 | Apply inheritance and composition |
| ALGORITHMS_01 | Explain algorithmic complexity |
| ALGORITHMS_02 | Implement searching and sorting |
| PYTHON_MODULES_01 | Organise multi-file projects |
| GIT_FOUNDATIONS_01 | Use Git and GitHub |
| MODULE_02_PROJECT | Build an integrated business application |

## 8. Assessment and examination strategy

In addition to the individual lesson assessments, Module 02 should include a formal module examination.

#### Module examination

**Format:** 60 marks, 90 minutes.

| Section | Marks |
|---|---|
| Data structures | 10 |
| Loops and functions | 10 |
| File handling and exceptions | 10 |
| Object-oriented programming | 10 |
| Algorithms | 10 |
| Code interpretation and debugging | 10 |
| Total | 60 |

The exam should contain:

- Multiple-choice questions.
- Code interpretation.
- Identify-the-error questions.
- Short coding exercises.
- Small problem-solving scenarios.

The examination and final project should be separate assessment records. A student should not be able to compensate for an inability to write code simply by scoring highly on multiple-choice questions.

## 9. Production requirements for Module 02

The content production pipeline established in Module 01 should now support more advanced visual demonstrations.

| Lesson type | Production approach |
|---|---|
| Data structures | Animated containers and memory illustrations |
| Loops | Step-by-step execution animations |
| Functions | Input/output and call-stack illustrations |
| File handling | File-system demonstrations |
| Exceptions | Code execution with highlighted errors |
| OOP | Class diagrams and object relationships |
| Algorithms | Animated search and sorting demonstrations |
| Git | Repository history and branching visualisations |
| Final project | Complete application walkthrough |

For algorithm lessons, I recommend creating interactive visualisers. Students should be able to watch a search or sorting algorithm operate on a collection and see each step.

That is considerably more effective than showing only static slides.

## 10. Module completion requirements

Students must:

- Complete all 20 lessons.
- Complete the required practical exercises.
- Demonstrate the core programming competencies.
- Complete the module examination.
- Submit the business management system.
- Push their project to GitHub.
- Pass the automated assessment tests.
- Explain the architecture and important parts of their code.
- Achieve at least 70% overall in the final project.

## 11. How Module 02 connects to Module 03

The next module is Web Development Foundations.

Students will move from command-line applications to applications that users can interact with through a browser.

| | Covered |
|---|---|
| **End of Module 02** | Python, OOP, Git. Students can write structured programmes, manage data, work with files and build a multi-feature application. |
| **Module 03** | HTML, CSS, JavaScript, TypeScript. Students will learn how browsers render websites and how users interact with software through graphical interfaces. |

#### An important curriculum improvement

I recommend introducing a consistent engineering standard from this point onward:

- Every substantial project must have a GitHub repository.
- Students must write a README explaining how to run their application.
- Projects must include basic tests.
- Students must explain important design decisions.
- AI coding tools can assist, but students must be able to independently modify and debug their code.

This will make the academy more than a collection of programming tutorials. It will teach students the working habits and problem-solving practices expected of software developers.
