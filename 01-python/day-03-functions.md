# Writing your first functions

**Source:** Python official tutorial, sections 4.8 to 4.10 "Defining Functions", "More on Defining Functions" and "Intermezzo: Coding Style" — <https://docs.python.org/3/tutorial/controlflow.html>
**Time spent:** —

## What it says

A function is a name for a block of code that you want to use more than once. `def name(parameters):` gives the block a name, the indented lines under it are its body, and nothing runs until you call it by writing its name with parentheses. That is the whole idea; everything else in this topic is about how values go in and how one comes out.

The official tutorial starts with a function that prints and then immediately points out the difference between printing and returning. A function with no `return` still returns something: `None`. Printing shows a value to a human; returning hands it back to the code that called the function so it can be stored, tested or passed on. Real Python makes the same split the backbone of its chapter, with whole sections on returning values, returning booleans, and returning generators. For a beginner the practical rule is: return when the result is needed later, print only when showing it is the point.

Parameters and arguments are the two sides of the same door. The names in the `def` line are parameters; the values you pass when calling are arguments. Real Python separates them carefully, and so does the tutorial, because Python lets you pass them in two ways: by position, in the order the parameters are written, or by name, as in `greet(name="Eslam")`. Keyword arguments are why `print()` can take so many optional things in any order.

Default values make a parameter optional: `def greet(name="world")`. CS50's Python course introduces exactly this in its first lecture, and the tutorial adds the warning that matters later. A default is evaluated once, when the `def` line runs, not on every call. If the default is a list, every call shares that same list and it keeps growing. The fix is a default of `None` and a line inside the function that creates a new list when nothing was passed.

Two smaller things the sources differ on. The tutorial makes docstrings a habit from the first example, a string literal on the first line of the body, and Real Python gives them a full section; CS50's lecture writes functions with no docstring at all, because in the first hour the code is three lines long. And naming: the tutorial's coding-style section and PEP 8 both ask for lowercase names with underscores, `total_score` rather than `totalScore` or `TotalScore`.

The scope rule is the part that surprises people coming from other languages. Assignments inside a function create local names; reading a name looks first in the function, then in the enclosing functions, then in the module. So a function can read a global but assigning to it inside needs `global`, which is a sign to pass the value as a parameter instead.

## Key ideas

- `def name(parameters):` defines; `name(arguments)` calls. Defining runs nothing.
- The body is indented, and the definition ends when the indentation ends.
- `return value` hands a value back and stops the function. No `return`, or a bare `return`, gives `None`.
- Printing and returning are different jobs. A function that prints returns `None`.
- Positional arguments match by order; keyword arguments match by name and can come in any order.
- A default value makes a parameter optional, and it is evaluated once, at definition time.
- Names assigned inside a function are local. Reading an outer name works; assigning to it does not, unless you pass it in.
- A docstring is the string literal on the first line of the body, and it is what `help()` shows.
- Function names are lowercase with underscores.

## What usually trips people up

- Calling a function before its `def` has run. Python reads top to bottom, so the definition has to come first.
- Forgetting the parentheses: `greet` is the function object, `greet()` is the call.
- Expecting a printed value to come back. `result = print("hi")` stores `None`, which is not the string.
- A mutable default, `def add(item, basket=[])`. Every call shares one list; use `None` and create the list inside.
- Assigning to a name inside a function and expecting the outer variable to change. That creates a local name, and the outer one is untouched.
- Passing a positional argument where a keyword one was meant, or the same argument twice: `greet("Eslam", name="Ali")` is a `TypeError`.
- Giving a parameter a default and then a non-default parameter after it. Python refuses; defaults go last.
- Writing a function that takes six parameters and does five jobs. It usually means two functions were wanted.

## What I did not understand

- _(the questions you would ask a teacher go here)_

## Exercise

Write one file, `scores.py`, that does this:

1. Write `def greet(name="world")` that **returns** `"Hello, <name>!"` (it must not print). Print `greet()` and `greet("Eslam")` from outside the function.
2. Write `def average(numbers)` that returns the average of a list, and returns `None` when the list is empty. Do not use `sum()`; use a loop you already know.
3. Print `average([10, 20, 30])` and `average([])`. Write one line under it saying why the empty list gives `None` instead of an error.

## My answer

_(your code, and one line on what `return` gave you that `print` would not)_

## Sources

- Python official tutorial, sections 4.8 "Defining Functions", 4.9 "More on Defining Functions" and 4.10 "Intermezzo: Coding Style" — https://docs.python.org/3/tutorial/controlflow.html — `def`, docstrings, local scope, `None` as the value of a function without `return`, default argument values and the mutable-default warning, keyword arguments, `lambda`, and the naming rules.
- Real Python, "Defining Your Own Python Function" — https://realpython.com/defining-your-own-python-function/ — positional and keyword arguments, returning values, returning booleans, default argument values, `*args` and `**kwargs`, positional-only and keyword-only parameters, and docstrings.
- CS50's Introduction to Programming with Python, Lecture 0 "Functions" — https://cs50.harvard.edu/python/notes/0/ — writing your own function with `def`, passing a parameter, a default value, indentation as the body, and returning a value.
- PEP 8, "Function and Variable Names" — https://peps.python.org/pep-0008/ — lowercase names with underscores between words.
