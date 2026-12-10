# Running Python and the first script

**Source:** the Python official tutorial, sections 1 to 3 — <https://docs.python.org/3/tutorial/index.html>
**Time spent:** —

## What it says

_Fill this in yourself, five to ten lines: what the interpreter is, what happens when you run a `.py` file, and how Python reads your code line by line. If you cannot write it from memory, re-read the section first._

## Key ideas

- Python is a program, the interpreter, that reads your file and runs it line by line from the top.
- There are two ways to run code: type it into the interactive prompt (the `>>>` prompt, the REPL) and it runs at once, or save it in a `.py` file and run the file.
- The REPL is for trying small pieces; the file is what you keep.
- At the REPL, `>>>` means "waiting for you" and `...` means the line is not finished yet, usually an open block or an unclosed bracket.
- `print()` writes text to the screen. In the REPL a value is echoed back even without `print()`.
- Text in quotes is a string, numbers without quotes are numbers, and `'2' + '2'` is not `2 + 2`.
- A `#` starts a comment. Python ignores the rest of that line.
- Indentation at the start of a line has meaning in Python, which matters as soon as the first block appears.

## What usually trips people up

- Typing Python code into the terminal itself instead of after the `>>>` prompt, or running `python hello.py` while the terminal is in a different folder. "File not found" is almost always the folder, not the code.
- Mixing the two modes: a variable created in the REPL does not exist in your `.py` file, and the other way round.
- Quotes must open and close with the same mark. A missing closing quote gives a `SyntaxError`, often reported on the line after the one you think is wrong.
- Copying code from a book or a web page that uses curly quotes or invisible characters. Python refuses them and the error looks strange.
- `python` on one system, `python3` on another. If one is not found, try the other.
- Saving the file as `hello.txt` instead of `hello.py`. On Windows the extension is hidden, so the name can look correct and still be wrong.
- Expecting `print("3" + 3)` to work. Text and numbers do not add.

## What I did not understand

- _(the questions you would ask a teacher go here)_

## Exercise

1. Create `hello.py` that prints your name and the number of minutes you studied today.
2. Run it and read the output.
3. Change it so it asks for your name with `input()` and prints `Hello <name>, today you studied <n> minutes.`
4. Break it on purpose once (delete a quote mark), then write down the error message and what it means.

## My answer

_(your code, the error message you saw, and one line on what caused it)_
