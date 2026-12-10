# Making the program decide and repeat: if, while and for

**Source:** Python official tutorial, section 4 "More Control Flow Tools", parts 4.1 to 4.5 — https://docs.python.org/3/tutorial/controlflow.html
**Time spent:** —

## What it says

Until now a program ran straight down the file, one line after another. This section gives it two new abilities: choosing (run some lines only when a condition is true) and repeating (run the same lines many times).

`if` checks a condition. If it is true, the block under it runs. `elif` means "else, if this other thing is true", and `else` catches everything left. Python has no braces: a block is the lines indented under the statement, four spaces by convention. A line that is less indented closes the block.

`while` repeats a block as long as its condition stays true. The condition is checked before each round, so a loop whose condition never becomes false runs forever.

`for` in Python is not the `for` of C or Java. It does not count: it takes the items of a sequence one by one, in order, and puts each item in a variable. The sequence can be a list, a string, a dictionary, a file, anything that has items.

`range()` produces numbers for the times you really do need counting. `range(5)` gives 0, 1, 2, 3, 4. It starts at zero and stops before the number you gave. You can also give a start and a step, as in `range(5, 10)` and `range(0, 10, 3)`.

Two words change a loop from inside it: `break` leaves the loop at once, and `continue` skips the rest of this round and goes to the next one. A loop can also carry an `else` block, which runs only when the loop finished normally, meaning no `break` happened.

`pass` does nothing. It is there so a block can exist while still being empty, for example when you are only sketching the code.

## Key ideas

- Indentation is syntax in Python. The same line with a different indent is a different program, or an error.
- `=` stores a value; `==` compares two values. They are not the same thing.
- Every `if`, `elif`, `else`, `while` and `for` line ends with a colon.
- `for x in items:` gives you the item itself, not its position.
- `range(n)` never includes `n`. `range(5)` and `range(0, 5)` give the same five numbers.
- `break` stops the whole loop; `continue` only skips one round.
- A `while` loop needs something inside it that changes the condition, otherwise it never ends.

## What usually trips people up

- Forgetting the colon at the end of the line, or mixing tabs and spaces in the indentation. Python refuses mixed indentation with `TabError` or `IndentationError`.
- Writing `if x = 5:` when you meant `if x == 5:`. One is a syntax error, and the confusion stays in your head for a while.
- Expecting `range(1, 5)` to print 1 to 5. It prints 1 to 4.
- Changing a list while looping over that same list. The tutorial says to loop over a copy, or to build a new list.
- A `while` loop where the counter is never increased. The program hangs and you have to stop it yourself.
- Reading the `else` on a loop as the `else` of an `if`. On a loop it means "finished without `break`", and that surprises almost everyone the first time.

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
