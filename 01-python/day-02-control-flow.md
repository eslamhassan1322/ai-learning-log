# Making the program decide and repeat: if, while and for

**Source:** Python official tutorial, section 4 "More Control Flow Tools", parts 4.1 to 4.5 — <https://docs.python.org/3/tutorial/controlflow.html>
**Time spent:** —

## What it says

Until now a program ran straight down the file, one line after another. Control flow gives it two new abilities: choosing (run some lines only when a condition holds) and repeating (run the same lines many times).

`if` checks a condition and runs the block under it when the condition is true. `elif` chains another check, `else` catches the rest. There are no braces: a block is the lines indented under the statement, four spaces by convention, and PEP 8, the style guide the language itself follows, says exactly that. A line indented less closes the block. Python reads this from the indentation, so the indentation is part of the syntax, not decoration.

`while` repeats a block while its condition stays true, and the condition is tested before each round. Real Python and CS50's Python course both draw the useful line here: `for` when the number of rounds is known or you are walking a collection, `while` when it is not, and the clearest example of "not known" is asking a user for input until it is valid.

`for` in Python is not the `for` of C or Java. It does not count: it takes the items of a sequence one at a time, in order, and binds each to a name. The sequence can be a list, a string, a dictionary, a file. When you do need numbers, `range()` produces them; `range(5)` gives 0 to 4, and a start and a step are allowed, as in `range(5, 10)` or `range(0, 10, 3)`. Real Python adds the idiom that follows: to repeat something a fixed number of times without using the counter, write `for _ in range(n)`, and to walk a collection while also knowing the position, use `enumerate()` rather than `range(len(items))`.

Two statements change a loop from inside: `break` leaves it, `continue` skips the rest of this round. A loop may also carry an `else` block that runs only when the loop ended normally, meaning no `break`. This is where the sources part company. The official tutorial and Real Python both document the loop `else`; CS50's course and Automate the Boring Stuff do not teach it at all in their loop chapters. It is real and it is in the language, but it reads backwards compared with the `else` of an `if`, so read it in other people's code, and prefer a flag or a small function when you write your own.

`pass` does nothing. It exists so a block can be written while still empty.

## Key ideas

- Indentation is syntax. Four spaces per level, the same way in the whole file, and no mixing of tabs and spaces.
- `=` stores a value, `==` compares two values. `True` and `False` are values, spelled with a capital letter.
- Every `if`, `elif`, `else`, `while` and `for` header ends with a colon.
- `for x in items:` gives you the item, not its position. For the position too, `for i, x in enumerate(items):`.
- `range(n)` starts at 0 and stops before `n`. `range(1, 5)` is 1 to 4.
- `for _ in range(n):` repeats without a counter you care about.
- `break` ends the whole loop; `continue` skips one round.
- A loop `else` runs only when no `break` happened. Read it, do not reach for it.
- A `while` loop needs something inside it that eventually makes the condition false.

## What usually trips people up

- Forgetting the colon, or mixing tabs and spaces. Python raises `TabError` or `IndentationError`, and the message points at the indentation, not at the missing colon.
- Writing `if x = 5:` when you meant `if x == 5:`. One is a syntax error, and the confusion stays in your head for a while.
- Expecting `range(1, 5)` to print 1 to 5.
- A `while` loop whose counter never changes. The program hangs, and the way out is stopping it from the terminal, not waiting.
- Changing a list while looping over that same list. Loop over a copy or build a new list, as the tutorial says.
- Using `range(len(items))` and then `items[i]` everywhere, which is how you write C in Python. `enumerate()` gives both.
- Reading the loop `else` as the `else` of an `if`. It means "finished without `break`", and that surprises almost everyone the first time.
- Comparing text and numbers, as in `if answer == 3:` when `input()` returned the string `'3'`.

## What I did not understand

- _(the questions you would ask a teacher go here)_

## Exercise

Write one file, `pin.py`, that does this:

1. The correct PIN is `1234`. Ask the user for it with `input()`, and allow at most three tries, using a `while` loop.
2. When the PIN is right, print `Welcome` and leave the loop with `break`.
3. After the loop, print `Locked out` only if they never got in. Use the loop's `else` for this, not an extra variable.
4. Then use a `for` loop with `range()` to print the numbers 1 to 3, one per line.

## My answer

_(your code, and one line on what `break` changed in how the loop ended)_

## Sources

- Python official tutorial, section 4 "More Control Flow Tools", parts 4.1 to 4.5 — https://docs.python.org/3/tutorial/controlflow.html — `if`/`elif`/`else`, `for` over a sequence, `range()`, `break` and `continue`, the loop `else`, and `pass`.
- Real Python, "Python for Loops: The Pythonic Way" — https://realpython.com/python-for-loop/ — `for` over collections, `enumerate()` for index and item together, `for _ in range(n)` to repeat, the `else` clause, and the pitfalls of changing the loop variable or the collection.
- CS50's Introduction to Programming with Python, Lecture 2 "Loops" — https://cs50.harvard.edu/python/notes/2/ — `while` for an unknown number of rounds, `for` over a list, `range()`, `_` as a throwaway name, `while True` with `break` for input validation, and stopping a runaway loop.
- PEP 8, "Indentation" and "Tabs or Spaces?" — https://peps.python.org/pep-0008/ — four spaces per level and the rule against mixing tabs and spaces.
- Al Sweigart, Automate the Boring Stuff with Python, 3rd edition, chapter 2 "if-else and Flow Control" — https://automatetheboringstuff.com/3e/chapter2.html — booleans, comparison operators, `==` versus `=`, and blocks of code defined by indentation.
