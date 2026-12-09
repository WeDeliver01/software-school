# Module 01: Computing and Programming Foundations

*Software Engineering Academy · Programme A: Software Engineering*
*Instructional design pack · Beginner · 4-5 weeks · 12 lessons*

> **Source status.** The start of this pack (original sections 1-4 and the detailed design of Lessons 01-04) was not in the pasted material: the paste began part-way through the conversation. Sections 1-4 below are rebuilt from the Academy Curriculum Blueprint and the Module 01 competency map. Lessons 01-04 are outline only and still need full narration scripts, exercises and knowledge checks. Section 5 onward is the original detailed pack.

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Beginner |
| Estimated duration | 4-5 weeks |
| Lessons | 12 |
| Primary language | Python |
| Prerequisites | None |
| Module project | Personal Finance Calculator (command line) |

**Objective:** Teach students how computers work and introduce programming through Python.

**Module assessment:** A command-line personal finance calculator that accepts income and expenses and calculates remaining money.

**Competency gate:** Students must demonstrate that they can write simple programs without copying solutions.

## 2. The 12-lesson curriculum

This list follows the detailed pack and the lesson directory structure in section 9. It replaces the earlier blueprint list, which had separate lessons for "User input and output" and "Practical problem solving". Those topics are now covered in Lessons 09 and 11.

| # | Lesson | Focus | Competency |
|---|---|---|---|
| 01 | Introduction to Computing | Hardware, software, operating systems and applications | `COMPUTING_FOUNDATIONS_01` |
| 02 | How the Internet and the Web Work | Servers, clients, browsers, DNS and HTTP | `COMPUTING_FOUNDATIONS_02` |
| 03 | Introduction to Programming | What programming languages are and how programs execute | `COMPUTING_FOUNDATIONS_03` |
| 04 | Computational Thinking | Breaking problems into smaller steps | `PROBLEM_SOLVING_01` |
| 05 | Algorithms and Pseudocode | Sequence, selection, repetition and pseudocode | `PROBLEM_SOLVING_02` |
| 06 | Your Development Environment | Installing Python, VS Code and running programs | `DEVELOPMENT_ENVIRONMENT_01` |
| 07 | Your First Python Program | `print()`, comments and sequential execution | `PYTHON_FUNDAMENTALS_01` |
| 08 | Variables and Data Types | Strings, integers, floats, booleans and type conversion | `PYTHON_FUNDAMENTALS_02` |
| 09 | Operators and User Input | Arithmetic, comparison and logical operators; `input()` | `PYTHON_FUNDAMENTALS_03` |
| 10 | Making Decisions with Python | `if`, `elif`, `else` and indentation | `PYTHON_FUNDAMENTALS_04` |
| 11 | Problem Solving and Debugging | Syntax, runtime and logical errors | `DEBUGGING_FOUNDATIONS_01` |
| 12 | Module Project: Personal Finance Calculator | Combining all Module 01 fundamentals | `MODULE_01_PROJECT` |

## 3. Lessons 01-04: outline only

The detailed design for these lessons is missing. Each still needs learning objectives, a narration script, visual direction, a demonstration, a knowledge check and a practical exercise, in the same format as Lessons 05-11.

### Lesson 01: Introduction to Computing

- **Must learn:** hardware, software, operating systems and applications.
- **Competency:** `COMPUTING_FOUNDATIONS_01`: distinguish hardware and software.

### Lesson 02: How the Internet and the Web Work

- **Must learn:** servers, clients, browsers, DNS and HTTP.
- **Competency:** `COMPUTING_FOUNDATIONS_02`: explain client-server communication.

### Lesson 03: Introduction to Programming

- **Must learn:** what programming languages are and how programs execute.
- **Competency:** `COMPUTING_FOUNDATIONS_03`: explain programming concepts.

### Lesson 04: Computational Thinking

- **Must learn:** breaking problems into smaller steps.
- **Competency:** `PROBLEM_SOLVING_01`: break problems into smaller tasks.

## 4. Practical exercises across the module

- Build a basic calculator.
- Create a simple age calculator.
- Develop a programme that determines whether a number is even or odd.
- Build a basic shopping total calculator.
- Create a simple password validation exercise.

## 5. Detailed instructional design: Lessons 05-12

### Lesson 05: Algorithms and Pseudocode

*Foundation · 40-50 minutes*

#### Learning objectives

Students should be able to:

- Explain what an algorithm is.
- Write simple algorithms in plain language.
- Understand sequence, selection and repetition.
- Write pseudocode.
- Interpret basic flowcharts.

#### Narration script

Before a software engineer writes code, they should understand the steps required to solve the problem.

These steps form an algorithm.

An algorithm is a clear sequence of instructions designed to achieve a particular result.

Think about an ATM. When you withdraw money, the system follows a logical sequence. It identifies your account, checks your PIN, verifies that you have sufficient funds and processes the withdrawal.

We can describe this process without writing any programming code. This is called pseudocode.

Pseudocode allows us to express programming logic using simple, structured language.

Three important building blocks are sequence, selection and repetition.

Sequence means instructions execute in order.

Selection means the program makes a decision based on a condition.

Repetition means the program performs an instruction more than once.

Once you understand these building blocks, you can start translating your solutions into actual programming languages.

#### Visual direction

- Animated ATM flow: card inserted, PIN checked, balance checked, cash dispensed, each step lighting up in order to show sequence.
- Split screen: plain-language steps on the left, the same steps as pseudocode on the right, with matching lines highlighted together.
- Three icons build on screen for sequence (straight arrow), selection (fork) and repetition (loop), each with a one-line delivery-fee example.
- Flowchart of the free-delivery rule drawn shape by shape: oval start, parallelogram input, diamond decision, two rectangles, oval end.

#### Demonstration

Problem: Determine whether a customer qualifies for free delivery when an order is at least R500.

Pseudocode:

```text
START

INPUT order_total

IF order_total >= 500 THEN
    DISPLAY "Free delivery"
ELSE
    DISPLAY "Delivery fee applies"
END IF

END
```

#### Knowledge check

1. What is an algorithm?
   - A computer component
   - A sequence of instructions to solve a problem
   - A programming language
   - A database

2. Which programming concept represents making a decision?
   - Sequence
   - Selection
   - Storage
   - Output

3. What is pseudocode?
   - Code that must execute in Python
   - A type of computer hardware
   - A plain-language representation of program logic
   - A database query

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A sequence of instructions to solve a problem. An algorithm is a finite, ordered set of clear steps that produces a result.
2. Selection. The program chooses a path based on whether a condition is true or false.
3. A plain-language representation of program logic. It is written for people, so it does not need to run in Python or any other language.

#### Practical exercise

Write pseudocode for a programme that:

1. Asks a user for their age.
2. Checks whether they are 18 or older.
3. Displays an appropriate message.

**Competency:** `PROBLEM_SOLVING_02`

**Evidence:** Student creates logical pseudocode using input, selection and output.

### Lesson 06: Your Development Environment

*Practical setup · 45-60 minutes*

#### Learning objectives

- Understand a development environment.
- Install or access Python.
- Use Visual Studio Code.
- Create and save a Python file.
- Run a Python program.

#### Narration script

Now that you understand the basic principles of programming, it is time to prepare your development environment.

A development environment is the collection of tools you use to write, run and manage software.

We will use Python as our first programming language and Visual Studio Code as our code editor.

Python must be installed or made available through the learning platform before you can execute Python programmes on your computer.

Visual Studio Code provides an environment where you can create files, write code, organise projects and use helpful development extensions.

A Python programme is commonly saved in a file ending with the extension dot py.

For example, our first file will be called hello dot py.

Once we have created the file, we can execute it using the Python interpreter.

Do not worry if setting up your environment feels unfamiliar. Software engineers regularly configure development environments, and this is a skill you will use throughout your career.

#### Visual direction

- Screen capture of Visual Studio Code with the explorer, editor, terminal and extensions panels each outlined and labelled as the narration names them.
- Animated pipeline: a .py file passes into the Python interpreter box, which reads it line by line and produces output in the terminal.
- Folder tree animation building a tidy project folder (main.py, README.md, data/) beside a cluttered desktop of loose files for contrast.

#### Guided practical

1. Install Python 3 from the official Python website.
2. Install Visual Studio Code.
3. Install the Python extension.
4. Create a folder named `software-engineering`.
5. Create a file named `hello.py`.
6. Enter:

   ```python
   print("Hello, Software Engineering!")
   ```

7. Run the file using the editor or terminal.

#### Expected output

```text
Hello, Software Engineering!
```

Platform requirement: Provide a browser-based Python editor with the same starter file so students can continue even if local installation fails.

#### Knowledge check

1. What is a code editor?

2. What does a Python interpreter do?

3. What file extension is commonly used for Python?

4. Why do developers use project folders?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. A program for writing and editing source code. It adds features such as syntax highlighting, autocompletion, error hints and an integrated terminal.
2. It reads Python source code and executes it, translating each instruction into actions the computer performs and reporting errors when it cannot.
3. .py
4. They keep related files together, make projects easier to find, share and version control, and stop files from different projects being mixed up.

**Competency:** `DEVELOPMENT_ENVIRONMENT_01`

**Evidence:** Student successfully executes their first Python programme.

### Lesson 07: Your First Python Program

*Python fundamentals · 35-45 minutes*

#### Learning objectives

- Understand basic Python syntax.
- Use print() to display information.
- Understand comments.
- Recognise that instructions execute in sequence.

#### Narration script

You are now ready to write your first Python programme.

Python is a high-level programming language designed to be readable and relatively easy to learn.

One of the simplest things we can do in Python is display information.

We use a function called print.

When we write print followed by opening and closing parentheses, Python executes the instruction and displays the information inside those parentheses.

Text values are written inside quotation marks.

Python also allows us to add comments. Comments are notes written for humans reading the code. They are ignored by the Python interpreter.

As your programmes become more complex, comments and clear code structure will help you understand what your programme is doing.

Remember that Python executes instructions in sequence. In a simple programme, the first instruction runs before the second, and the second before the third.

#### Visual direction

- Live editor capture: an empty main.py, typing print("Hello, world"), running it, and the output appearing in the terminal with a short highlight.
- Callout labels on one print call naming the function name, the parentheses and the string argument.
- A deliberate typo (missing closing quote) run on screen, then the error message zoomed in with the line number and error type circled.

#### Demonstration

```python
# My first Python programme
print("Welcome to my application")
print("I am learning Python")
print("I am becoming a software engineer")
```

#### Practical exercise

Create a programme that displays:

- Your first name.
- Your country.
- The name of the course.
- One reason you want to learn programming.

#### Automated assessment

The platform should check that:

- The file executes without errors.
- Four output lines are produced.
- All required information is present.
- The student has used print() correctly.

#### Knowledge check

1. What does the print() function do?

2. Why must text values in Python be wrapped in quotation marks?

3. A program fails with SyntaxError: unterminated string literal on line 3. What should you check first?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. It displays the value passed to it as text in the terminal or console output.
2. Quotation marks tell Python the characters are a string value. Without them, Python treats the word as a name, such as a variable or function, and raises a NameError if no such name exists.
3. Line 3, for a string that opens with a quotation mark but never closes, or whose opening and closing quotation marks do not match.

**Competency:** `PYTHON_FUNDAMENTALS_01`

### Lesson 08: Variables and Data Types

*Python fundamentals · 50-60 minutes*

#### Learning objectives

- Explain variables.
- Create and assign variables.
- Identify strings, integers, floats and booleans.
- Understand basic type conversion.
- Display variable values.

#### Narration script

Most programmes need to work with information.

A business management application, for example, needs to store customer names, product prices, quantities and payment statuses.

In programming, we use variables to store information that a programme can access and work with.

Think of a variable as a named container. The name helps us identify the information stored inside it.

In Python, we can create a variable by giving it a name, using an equals sign and assigning a value.

There are several fundamental data types.

A string represents text. An integer represents a whole number. A float represents a decimal number. A boolean represents either true or false.

Choosing the correct data type matters because different types support different operations.

For example, adding two numbers produces a numerical result. Combining two strings produces a text result.

As you progress, you will learn how to use more complex data structures to manage larger amounts of information.

#### Visual direction

- Labelled boxes appear for each variable (name, age, balance, is_active) with the value dropped inside and the type written on the box lid.
- Reassignment animation: the value inside the balance box is replaced while the label stays the same.
- A type() call run in the terminal for each value, with str, int, float and bool printed and colour-coded consistently with the boxes.

#### Code demonstration

```python
customer_name = "Ashley"
customer_age = 26
account_balance = 1250.75
is_customer_active = True

print(customer_name)
print(customer_age)
print(account_balance)
print(is_customer_active)
```

#### Practical exercise

Create variables for a fictional bakery order:

- Customer name.
- Product name.
- Product quantity.
- Product price.
- Whether payment has been received.

Display all five values.

#### Knowledge check

1. Which data type stores text?

2. Which data type stores whole numbers?

3. What is the difference between an integer and a float?

4. Which data type represents true or false?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. str (string).
2. int (integer).
3. An integer is a whole number with no fractional part, such as 42. A float is a number with a decimal point, such as 42.5.
4. bool (Boolean), which has only two values: True and False.

**Competency:** `PYTHON_FUNDAMENTALS_02`

### Lesson 09: Operators and User Input

*Python fundamentals · 50-60 minutes*

#### Learning objectives

- Use arithmetic operators.
- Understand comparison operators.
- Understand logical operators.
- Collect user input.
- Convert input into numerical data.

#### Narration script

A useful programme does more than display information. It receives information and processes it.

In Python, we use the input function to collect information from a user.

For example, we can ask someone to enter their name or the price of a product.

We also use operators to perform calculations and comparisons.

Arithmetic operators allow us to add, subtract, multiply and divide values.

Comparison operators help us determine whether one value is greater than, smaller than or equal to another.

Logical operators allow us to combine conditions.

There is one important detail to understand. Python's input function returns text, even when a user enters a number.

If we want to perform calculations, we often need to convert that input into an integer or a floating-point number.

This is called type conversion.

#### Visual direction

- Calculator-style panel showing each arithmetic operator (+, -, *, /, //, %, **) with a worked example and its result.
- Terminal capture of input() asking for a price, the user typing 250, and the program printing the value, followed by a type() check showing it is a str.
- Before and after view: "250" + "10" producing "25010", then int("250") + int("10") producing 260.

#### Code demonstration

```python
product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("Product:", product_name)
print("Total:", total)
```

#### Operator reference

| Category | Operators |
|---|---|
| Arithmetic | `+` `-` `*` `/` `//` `%` `**` |
| Comparison | `==` `!=` `>` `<` `>=` `<=` |
| Logical | `and` `or` `not` |
| Assignment | `=` `+=` `-=` `*=` |

#### Practical exercise

Build a simple shopping calculator:

- Ask for a product name.
- Ask for the price.
- Ask for the quantity.
- Calculate the total.
- Display the result.

#### Expected behaviour

For a product costing R75.50 with a quantity of 3, the result should be R226.50.

#### Knowledge check

1. What type of value does input() return?

2. What is the difference between / and // in Python?

3. Why does int(input("Age: ")) crash when the user types "twenty"?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. Always a string (str), even when the user types digits.
2. / performs true division and returns a float (7 / 2 is 3.5). // performs floor division and returns the whole-number part rounded down (7 // 2 is 3).
3. int() can only convert text that represents a whole number. "twenty" is not numeric text, so Python raises a ValueError.

**Competency:** `PYTHON_FUNDAMENTALS_03`

### Lesson 10: Making Decisions with Python

*Python fundamentals · 50-60 minutes*

#### Learning objectives

- Understand conditional statements.
- Use if, elif and else.
- Write comparison expressions.
- Combine conditions using logical operators.
- Understand indentation in Python.

#### Narration script

Real-world applications need to make decisions.

Consider a delivery application. Before accepting a booking, the system might check whether a delivery address is valid, whether a driver is available and whether the customer has completed payment.

These are examples of conditional logic.

Conditional statements allow a programme to execute different instructions depending on whether a condition is true or false.

Python uses the keywords if, elif and else.

If checks the first condition. Elif allows us to check another condition when the earlier one is not true. Else provides a final alternative when none of the previous conditions are satisfied.

Python uses indentation to identify which instructions belong to a particular condition.

This is important. Incorrect indentation can cause errors or change how a programme behaves.

Once you understand conditional logic, you can start building programmes that respond intelligently to different situations.

#### Visual direction

- Animated decision diamond for an age check: the value enters, the condition evaluates to True or False, and the flow takes the matching branch.
- Code view with indentation blocks shaded so students see which lines belong to the if, elif and else branches.
- Truth table for and, or and not built row by row with a discount-eligibility example.

#### Code demonstration

```python
order_total = float(input("Enter order total: "))

if order_total >= 500:
    print("You qualify for free delivery.")
elif order_total >= 250:
    print("You qualify for discounted delivery.")
else:
    print("Standard delivery fees apply.")
```

#### Practical exercise

Build an eligibility checker:

- Ask the user for their age.
- If they are under 13, display "Child".
- If they are between 13 and 17, display "Teenager".
- If they are 18 or older, display "Adult".
- Handle an invalid negative age.

#### Automated assessment cases

| Input | Expected result |
|---|---|
| 8 | Child |
| 13 | Teenager |
| 17 | Teenager |
| 18 | Adult |
| -2 | Invalid age |

#### Knowledge check

1. What is the difference between = and == in Python?

2. In an if, elif and else chain, how many branches can run?

3. Write a condition that is True when total is at least 500 and the customer is a member.

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. = assigns a value to a variable. == compares two values and returns True or False.
2. At most one. Python checks conditions from the top and runs the first branch whose condition is True, or the else branch if none are.
3. total >= 500 and is_member (or total >= 500 and is_member == True).

**Competency:** `PYTHON_FUNDAMENTALS_04`

### Lesson 11: Problem Solving and Debugging

*Engineering practice · 45-60 minutes*

#### Learning objectives

- Explain debugging.
- Identify syntax, runtime and logical errors.
- Read Python error messages.
- Use print statements to inspect program behaviour.
- Test different inputs.

#### Narration script

Writing code is only one part of software engineering. You also need to identify problems and correct them.

This process is called debugging.

There are different types of programming errors.

A syntax error occurs when code does not follow the rules of the programming language.

A runtime error occurs while a programme is executing. For example, attempting to divide a number by zero can cause an exception.

A logical error occurs when a programme executes but produces the wrong result.

Logical errors can be particularly difficult to find because the programme may appear to work normally.

When debugging, start by reproducing the problem. Look at the error message, identify the relevant line of code and investigate what the programme is doing.

You can use print statements to inspect variable values and follow the execution of your programme.

Good software engineers do not simply try random changes until something works. They investigate problems systematically and verify that their corrections solve the actual issue.

#### Debugging exercise

Students receive this deliberately broken code:

```python
price = 100
quantity = "3"

total = price * quantity

print("Total:", total)
```

Ask students:

1. Does the programme execute?
2. Does it calculate the intended numerical total?
3. What is the type of quantity?
4. How would you correct it?

Expected correction:

```python
price = 100
quantity = int("3")

total = price * quantity

print("Total:", total)
```

#### Visual direction

- A five-step debugging loop drawn as a cycle: read the error, reproduce, isolate, fix, retest.
- Traceback anatomy: a real Python traceback with the file, line number, error type and message each boxed and labelled.
- Screen capture of adding print statements to trace a variable's value through a short calculation until the incorrect step is found.

#### Knowledge check

1. What is the first thing you should read in a Python traceback?

2. Why should you reproduce a bug before trying to fix it?

3. A program prints the wrong total but shows no error. What kind of error is this, and how would you find it?

**Answer key** (instructors and AI tutor; hidden from students until submission)

1. The last line, which names the error type and message, followed by the file and line number shown just above it.
2. So you can confirm what triggers it and later prove the fix works. A fix you cannot test may hide the problem rather than solve it.
3. A logic error. Trace the values step by step, with print statements or a debugger, and compare each intermediate value with the value you expect until you find the step where they differ.

**Competency:** `DEBUGGING_FOUNDATIONS_01`

### Lesson 12: Module Project: Personal Finance Calculator

*Module assessment · 3-5 hours*

#### Visual direction

- Opening shot of the finished calculator running in the terminal: income and expenses entered, summary and savings advice printed.
- Requirement checklist overlay that ticks off each functional requirement as the demonstration reaches it.
- Short split screen of the automated test runner output alongside the program, showing passing and failing cases.

#### Project objective

Students must build a command-line personal finance calculator that accepts income and expenses, calculates the remaining balance and provides a basic financial status.

This project brings together the foundational concepts taught throughout Module 01.

#### Scenario

A user wants a simple application to help them understand how much money they have left after their monthly expenses.

The application must collect information, calculate totals and make decisions based on the results.

#### Functional requirements

The application must:

1. Ask the user for their name.
2. Ask for their monthly income.
3. Ask for at least three expense categories.
4. Accept an amount for each expense.
5. Calculate total monthly expenses.
6. Calculate the remaining balance.
7. Calculate the percentage of income spent.
8. Display a summary.
9. Identify whether the user has a positive, zero or negative balance.
10. Reject negative income or expense amounts.

#### Example programme

```python
print("PERSONAL FINANCE CALCULATOR")

name = input("Enter your name: ")
income = float(input("Enter monthly income: "))

rent = float(input("Enter monthly rent: "))
food = float(input("Enter food expenses: "))
transport = float(input("Enter transport expenses: "))

total_expenses = rent + food + transport
remaining_balance = income - total_expenses

if income > 0:
    spending_percentage = (total_expenses / income) * 100
else:
    spending_percentage = 0

print("\nFINANCIAL SUMMARY")
print("Name:", name)
print("Monthly income:", income)
print("Total expenses:", total_expenses)
print("Remaining balance:", remaining_balance)
print("Income spent:", spending_percentage, "%")

if remaining_balance > 0:
    print("You have money remaining.")
elif remaining_balance == 0:
    print("Your income and expenses are equal.")
else:
    print("Your expenses exceed your income.")
```

This is a demonstration of the intended functionality, not the complete model solution. Students should develop their own version, add validation and test it.

#### Additional challenge

Students who finish early should add:

- Additional expense categories.
- A savings goal.
- A warning when expenses exceed 80% of income.
- A formatted currency summary.
- Input validation using try and except as an introductory extension, with a preview of the next module.

## 6. Final assessment and grading framework

The final project should be assessed using a combination of automated testing and AI-assisted code review.

A student should not pass simply because their application produces the expected output once. They must demonstrate that they understand the code and can handle different inputs.

#### Assessment rubric

Total: 100 points

| Assessment area | Weight |
|---|---|
| Correct use of variables and data types | 10 |
| Correct use of input and output | 10 |
| Arithmetic calculations | 15 |
| Conditional logic | 15 |
| Input validation | 15 |
| Application functionality | 15 |
| Code readability and organisation | 10 |
| Ability to explain their solution | 10 |
| Total | 100 |

#### Passing requirements

- Minimum overall score: 70%.
- Input validation must receive at least 8/15.
- Calculations must receive at least 8/15.
- Student must complete a short explanation of their solution.
- Critical test cases must pass.

#### Automated test suite

The platform should test the submitted application using predefined test cases.

| Test | Input scenario | Expected behaviour |
|---|---|---|
| 01 | Positive income, low expenses | Positive balance |
| 02 | Income equals expenses | Zero balance |
| 03 | Expenses exceed income | Negative balance |
| 04 | Zero income | No division-by-zero error |
| 05 | Negative income | Reject input |
| 06 | Negative expense | Reject input |
| 07 | Decimal amounts | Correct calculation |
| 08 | Large financial values | Correct calculation |
| 09 | Empty name | Request valid name |
| 10 | Non-numerical expense | Explain invalid input |

The final assessment should include hidden test cases. Students should not be able to pass simply by hardcoding the expected output.

#### Example hidden test

```python
income = 15000
rent = 5000
food = 2500
transport = 1500

total_expenses = rent + food + transport
balance = income - total_expenses

assert total_expenses == 9000
assert balance == 6000
```

The real test suite should execute the student's submitted implementation rather than just testing a separate calculation written by the platform.

## 7. AI tutor specification

The AI tutor is a central part of this academy. It should behave like a patient software engineering instructor, not a general chatbot that simply answers questions.

#### Tutor behaviour

The tutor must be able to:

- Explain concepts using beginner-friendly language.
- Give examples relevant to everyday life and business.
- Explain code line by line.
- Identify misconceptions.
- Generate additional practice questions.
- Give progressive hints.
- Review student-submitted code.
- Explain errors and debugging techniques.
- Track which competencies the student has demonstrated.
- Recommend revision lessons.

The tutor must not:

- Immediately give away answers to active assessments.
- Claim a student understands something simply because they watched a video.
- Introduce advanced concepts without explaining prerequisites.
- Give contradictory explanations to the official curriculum.
- Mark an assessment as passed without evidence.

#### Example AI tutor interaction

> **Student:** I don't understand what a variable is.
>
> **AI tutor:** Think of a variable as a labelled container that stores information.
>
> For example:
>
> ```python
> customer_name = "Ashley"
> ```
>
> Here:
>
> - `customer_name` is the label.
> - `"Ashley"` is the information stored in the variable.
> - The equals sign assigns the information to the variable.
>
> You can use that variable later:
>
> ```python
> print(customer_name)
> ```
>
> The programme displays:
>
> ```text
> Ashley
> ```
>
> Let's check your understanding. If we write:
>
> ```python
> product_price = 150
> ```
>
> What information is stored in `product_price`?

#### Tutor context architecture

The tutor should receive a structured context package for each interaction:

```json
{
  "programme": "Software Engineering",
  "module": "Computing and Programming Foundations",
  "lesson": "Variables and Data Types",
  "student_level": "beginner",
  "completed_lessons": [1, 2, 3, 4, 5, 6, 7],
  "demonstrated_competencies": [
    "COMPUTING_FOUNDATIONS_01",
    "COMPUTING_FOUNDATIONS_02",
    "PYTHON_FUNDAMENTALS_01"
  ],
  "current_learning_objective": "Understand Python variables",
  "instructional_policy": {
    "use_progressive_hints": true,
    "avoid_giving_assessment_answers": true,
    "explain_using_examples": true,
    "adapt_to_student_ability": true
  }
}
```

The actual platform should retrieve relevant lesson material and assessment rules from its own curriculum database. Do not rely on the AI model's general knowledge as the only source of truth.

## 8. Competency tracking system

The academy should track skills rather than just course completion.

A student may watch every lesson but still struggle to write a basic Python programme. The platform must distinguish between exposure and demonstrated ability.

#### Module 01 competency map

| Competency ID | Demonstrated ability |
|---|---|
| COMPUTING_FOUNDATIONS_01 | Distinguish hardware and software |
| COMPUTING_FOUNDATIONS_02 | Explain client-server communication |
| COMPUTING_FOUNDATIONS_03 | Explain programming concepts |
| PROBLEM_SOLVING_01 | Break problems into smaller tasks |
| PROBLEM_SOLVING_02 | Write pseudocode and algorithms |
| DEVELOPMENT_ENVIRONMENT_01 | Execute a Python programme |
| PYTHON_FUNDAMENTALS_01 | Use basic Python syntax and output |
| PYTHON_FUNDAMENTALS_02 | Use variables and data types |
| PYTHON_FUNDAMENTALS_03 | Use operators and user input |
| PYTHON_FUNDAMENTALS_04 | Implement conditional logic |
| DEBUGGING_FOUNDATIONS_01 | Identify and correct basic errors |
| MODULE_01_PROJECT | Independently build the finance calculator |

#### Competency levels

| Level | Indicative progress | Meaning |
|---|---|---|
| Not introduced | 0% | The student has not encountered this competency. |
| Learning | 25% | The student has been introduced to the concept. |
| Practising | 50% | The student can complete guided exercises. |
| Demonstrated | 75% | The student can complete independent exercises. |
| Mastered | 100% | The student can apply and explain the concept independently. |

These percentages are illustrative progress indicators, not evidence by themselves. The system should use assessment results, exercise performance and explanations to determine competency.

> **Reconciliation note.** Modules 02-08 and the capstone record each assessment decision with three states: *Not demonstrated*, *Developing* and *Competent*. Use this five-level scale only as the student-facing progress display. Suggested mapping: Not introduced and Learning = Not demonstrated; Practising = Developing; Demonstrated and Mastered = Competent. Confirm this mapping before building the competency engine.

#### Remediation example

Suppose a student:

- Understands variables.
- Understands strings and integers.
- Struggles with type conversion.
- Cannot calculate totals correctly.

The platform should recommend revision of Lesson 08 and Lesson 09, followed by a new exercise.

It should not force the student to repeat the entire module.

## 9. Content production system

The curriculum should be stored in a structured format so that the academy can generate lectures, exercises, narration, subtitles, assessments and AI tutor references from the same source material.

I recommend separating the educational content from its presentation.

#### Standard lesson directory

```text
module-01/
│
├── module.json
│
├── lessons/
│   ├── 01-understanding-computers/
│   │   ├── lesson.json
│   │   ├── script.md
│   │   ├── storyboard.json
│   │   ├── narration/
│   │   ├── visuals/
│   │   ├── exercises/
│   │   ├── assessments/
│   │   └── tutor-context.md
│   │
│   ├── 02-internet-and-web/
│   ├── 03-introduction-to-programming/
│   ├── 04-computational-thinking/
│   ├── 05-algorithms-and-pseudocode/
│   ├── 06-development-environment/
│   ├── 07-first-python-program/
│   ├── 08-variables-and-data-types/
│   ├── 09-operators-and-input/
│   ├── 10-conditional-statements/
│   ├── 11-debugging/
│   └── 12-personal-finance-calculator/
│
├── projects/
├── competency-map.json
├── assessments/
└── reference-material/
```

#### Example lesson metadata

```json
{
  "lesson_id": "PY-01-08",
  "title": "Variables and Data Types",
  "module_id": "SE-M01",
  "sequence": 8,
  "difficulty": "beginner",
  "estimated_minutes": 55,
  "learning_objectives": [
    "Explain variables",
    "Create and assign variables",
    "Identify basic Python data types",
    "Convert between basic data types"
  ],
  "competencies": [
    "PYTHON_FUNDAMENTALS_02"
  ],
  "prerequisites": [
    "PYTHON_FUNDAMENTALS_01"
  ],
  "content_status": "draft",
  "assessment_required": true
}
```

## 10. Quality assurance before publication

No lesson should be published simply because an AI generated its narration and exercises.

Every lesson needs an instructional quality check.

| Quality area | Publication requirement |
|---|---|
| Technical accuracy | Code and explanations verified |
| Curriculum alignment | Every objective mapped to a competency |
| Narration | Complete, clear and understandable |
| Visuals | Correctly represent the concept |
| Exercises | Instructions are unambiguous |
| Assessment | Test cases verified |
| AI tutor | Reference material aligned with lesson |
| Accessibility | Captions, transcripts and readable visuals |
| Difficulty | Appropriate for the intended student level |

The platform should support these content statuses:

`DRAFT` → `IN_REVIEW` → `APPROVED` → `PUBLISHED`

A lesson should never automatically move from AI-generated content to published content.

## 11. Module 01 completion criteria

A student can progress to Module 02 when they have:

- [ ] Completed all 12 lessons.
- [ ] Completed the required knowledge checks.
- [ ] Successfully executed their Python exercises.
- [ ] Demonstrated the foundational competencies.
- [ ] Submitted the personal finance calculator.
- [ ] Achieved at least 70% in the final project assessment.
- [ ] Passed the required practical validation tests.

The system should also retain a detailed record of assessment evidence so the next module can adapt to the student's actual ability.

## 12. What this establishes for the academy

Module 01 is the reference implementation for the content system. The remaining curriculum should use the same underlying structure, but the teaching methods should become progressively more sophisticated.

For example:

- Early modules use highly guided coding exercises.
- Intermediate modules use progressively less guidance.
- Advanced modules use realistic engineering problems.
- Final projects require independent design decisions.
- AI assistance becomes a tool students learn to use critically, not a replacement for understanding.

One important improvement to the original programme: students should begin using Git and GitHub early in their education, rather than waiting until they are already advanced. We can introduce basic version control in Module 02 and reinforce it throughout every subsequent project.
