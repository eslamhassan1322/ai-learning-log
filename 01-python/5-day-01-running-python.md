# Running Python and the first script

**Source:** Python official tutorial, sections 1 to 3 — <https://docs.python.org/3/tutorial/index.html>
**Time spent:** —

## What it says

Python is not the file you write. It is a program installed on the machine, the interpreter, that reads code and runs it. This first topic is about the two ways of handing code to that program, and about the few things Python does the moment it sees a line.

The official tutorial starts with the interpreter itself. You start it from a terminal with a command that carries its version, usually `python3` or `python3.15`; on Windows the documented route is the `py` launcher. It prints a short banner and waits. That waiting state is interactive mode: the `>>>` prompt takes one line, runs it, prints the result, and asks again. The tutorial uses it as a calculator before it uses it as programming. For anything you want to keep there is a second route: put the code in a `.py` file, pass the file name to the same interpreter, and it reads that file from top to bottom instead.

Automate the Boring Stuff begins in the other place, in the interactive shell, and the reason is practical: typing `2 + 2` and seeing `4` teaches what an expression is faster than any paragraph about it. It also says the thing a beginner most needs to hear, that error messages are normal, they do not damage the computer, and experienced programmers see them constantly. Real Python draws the line between the two modes in a sentence: the interactive prompt is the quickest way to try short pieces, a script file is where larger programs live, and IDLE is a third option that combines both in one window.

The sources do not contradict each other here, they just start in different places. The official tutorial begins with the interpreter and its prompts; Real Python begins with a Hello World line and reaches the file second; the beginner courses begin with the file and treat the prompt as a testing pane. The mechanics are identical, so any order works, but the gap matters later: someone who only used the prompt has never run a program, and someone who only ran files never tested one line.

Then the small facts about a single line, which all the sources cover. `2 + 2` is an expression and evaluates to a value. `=` assigns and prints nothing, while `==` compares. Division `/` always gives a float, `//` gives the floor, `%` gives the remainder, `**` is the power. Using a name that was never assigned raises `NameError` instead of returning something empty. A `#` starts a comment, which Python ignores to the end of the line. In interactive mode the last result stays available as `_`.

## Key ideas

- The interpreter is a program. Your `.py` file is data it reads.
- Two ways in: the interactive prompt (`>>>`) runs one line at a time, a script file runs from top to bottom.
- The prompt is for testing pieces; the file is what you keep.
- At the prompt, `>>>` means "waiting for you" and `...` means the line is not finished yet, usually an open block or an unclosed bracket.
- `print()` writes to the screen. At the prompt a value is echoed even without `print()`.
- `=` stores a value, `==` compares two values. `42 == '42'` is `False`: text and numbers are different types.
- `/` returns a float, `//` a floor, `%` a remainder, `**` a power.
- `#` starts a comment. Indentation at the start of a line is not decoration in Python, and it starts to matter as soon as the first block appears.
- The command name carries the version. On some systems `python` is old or missing and `python3` is the one to use; on Windows the `py` launcher exists for the same reason.

## What usually trips people up

- Typing Python code into the terminal itself instead of after the `>>>` prompt, or running `python hello.py` while the terminal sits in a different folder. "File not found" is almost always the folder, not the code.
- Mixing the two modes: a variable made at the prompt does not exist in your `.py` file, and the other way round.
- Quotes must open and close with the same mark. A missing closing quote gives a `SyntaxError`, often reported on the line after the one you think is wrong.
- Copying code from a book or a web page that uses curly quotes or invisible characters. Python refuses them, and the message looks unrelated to the real cause.
- `python` on one system, `python3` on another, and on some macOS versions `python` is an old, incompatible Python 2. If one is not found or behaves strangely, try the other.
- Saving the file as `hello.txt` instead of `hello.py`. Windows hides extensions, so the name can look correct and still be wrong.
- Expecting `print("3" + 3)` to work. Text and numbers do not add, and the error names the type, not the value.

## What I did not understand

- _(the questions you would ask a teacher go here)_

## Exercise

1. Create `hello.py` that prints your name and the number of minutes you studied today.
2. Run it and read the output.
3. Change it so it asks for your name with `input()` and prints `Hello <name>, today you studied <n> minutes.`
4. Break it on purpose once (delete a quote mark), then write down the error message and what it means.

## My answer

_(your code, the error message you saw, and one line on what caused it)_

## Sources

- Python official tutorial, "Using the Python Interpreter" — https://docs.python.org/3/tutorial/interpreter.html — how the interpreter is started, the `>>>` and `...` prompts, the `py` launcher on Windows, `-c`, `-m` and `-i`, and UTF-8 as the default source encoding.
- Python official tutorial, "An Informal Introduction to Python" — https://docs.python.org/3/tutorial/introduction.html — the prompt as a calculator, `int` and `float`, `/` versus `//`, `%` and `**`, assignment printing nothing, `NameError`, comments, and `_` as the last result.
- Al Sweigart, Automate the Boring Stuff with Python, 3rd edition, chapter 1 "Python Basics" — https://automatetheboringstuff.com/3e/chapter1.html — starting in the interactive shell to learn what an expression is, `python` versus `python3`, and why error messages are a normal part of the work.
- Real Python, "Interacting With Python" — https://realpython.com/interacting-with-python/ — the REPL, a script file, and IDLE as three ways to work, and leaving the REPL with `exit()` or `quit()`.
