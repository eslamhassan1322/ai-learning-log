# Reading and writing files

**Source:** Python official tutorial, section 7.2 "Reading and writing files" — <https://docs.python.org/3/tutorial/inputoutput.html>
**Time spent:** —

## What it says

`open()` gives you a file object, and the second argument decides what you are allowed to do with it. `"r"` reads (and is the default), `"w"` writes and **erases an existing file with the same name**, `"a"` appends to the end, and `"r+"` does both. Adding `b` gives binary mode, where you get `bytes` instead of text and cannot pass an encoding. Most beginner damage comes from one thing: opening a file with `"w"` to look at it.

The `with` keyword is the habit the tutorial asks for from the first example. `with open("workfile") as f:` closes the file when the block ends, even if something inside raised an error, and `f.closed` is then `True`. The tutorial is blunt about the alternative: calling `f.write()` without `with` or `close()` may leave data not fully written to disk even when the program exits cleanly. Autocomplete the boring stuff phrases the older way, three steps: open, read or write, close, and then spends a section on why forgetting that third step breaks programs.

Reading comes in four shapes. `f.read()` takes the whole file as one string and returns `""` at the end. `f.readline()` takes one line and keeps the `\n`. `f.readlines()` gives a list of lines. The tutorial recommends the fourth for most work: loop over the file object directly, `for line in f:`, which reads one line at a time instead of loading everything into memory. Writing takes strings only, so numbers need `str()` or an f-string first, and `f.write()` returns the number of characters written, which is a count, not a success signal.

Encoding is where the sources genuinely disagree, and it matters. The current tutorial and Real Python both say the default encoding in text mode is now UTF-8 on every platform, and Real Python dates the change to Python 3.15 (PEP 686). Automate the Boring Stuff, written before that change, says the default is the platform's: UTF-8 on macOS and Linux, `cp1252` on Windows, and advises passing `encoding="utf-8"` every time. Both are describing the same function at different moments in its life, and the safe reading for anyone not certain of their Python version is the older advice: pass `encoding="utf-8"` explicitly, because it is harmless on new versions and saves a crash on Windows with older ones.

A second, smaller difference is where to start. Automate the Boring Stuff opens with `pathlib`, using `Path.cwd()` to see the working directory and `Path("notes.txt").read_text()` / `write_text()` for quick whole-file reads and writes. The tutorial goes straight to `open()` and never mentions `pathlib`. Both are in the standard library and both are correct; the `with open(...)` form is the one that scales to line-by-line work and to files that need a mode, so it is the one to learn first.

## Key ideas

- `open(path, mode)` returns a file object. Modes: `"r"` read, `"w"` write (truncates), `"a"` append, `"b"` binary, and `"+"` for read and write together.
- Use `with open(...) as f:` so the file closes even when an error happens inside the block.
- `f.read()` gives the whole file as one string; looping over `f` gives one line at a time.
- `f.readline()` keeps the trailing `\n`. `f.read()` at the end of the file returns `""`.
- `f.write(text)` takes a string only, and returns the number of characters written.
- Pass `encoding="utf-8"` for text files. Newer Pythons default to it; older ones use the platform default, which on Windows can be `cp1252`.
- Text mode translates line endings to `\n` on reading and back to the platform's ending on writing. Binary mode does not, which is why it exists.
- `pathlib` offers a short form: `Path("notes.txt").read_text(encoding="utf-8")` and `.write_text(...)`.
- A missing file in `"r"` mode raises `FileNotFoundError`. In `"w"` and `"a"` mode, the file is created.

## What usually trips people up

- Opening with `"w"` to check what is in a file. It empties the file first. Use `"r"` to read.
- Forgetting `with` and never calling `close()`, then wondering why the last lines are missing on disk.
- Writing numbers without converting them: `f.write(42)` raises `TypeError`. Write `str(42)` or an f-string.
- Writing several lines without `\n` between them, so the file comes back as one long line.
- Reading a file twice and getting `""` the second time, because the read position is already at the end. Reopen the file or use `f.seek(0)`.
- A relative path resolving somewhere unexpected: `"notes.txt"` means the current working directory, not the folder the script lives in. `Path.cwd()` shows you where that is.
- Passing `encoding=` with a `"b"` mode, which raises `ValueError`.
- Windows paths written with single backslashes, where `"\n"` in `"C:\new"` becomes a newline. Use raw strings, `r"C:\new\notes.txt"`, or `pathlib`.
- Assuming `f.read()` is fine on a huge file. It loads all of it into memory; loop instead.

## What I did not understand

- _(the questions you would ask a teacher go here)_

## Exercise

In one file, `notes.py`, in a folder you can find again:

1. Write `notes.txt` with three lines of text, using `with open(..., "w", encoding="utf-8")` and `\n` between the lines.
2. Read it back by looping over the file object, and print each line with its number in front, like `1: first line`. Remove the trailing newline before printing.
3. Open the same file again with `"a"` and add one more line. Then read the file and print how many lines it now has. Finish with one line saying what `"w"` would have done to the file in step 3 instead of `"a"`.

## My answer

_(your code, and one line on why `with` matters more than `close()`)_

## Sources

- Python official tutorial, section 7.2 "Reading and writing files" — https://docs.python.org/3/tutorial/inputoutput.html — `open()` and its modes, text versus binary mode, `with` and automatic closing, the warning about `write()` without closing, `read()`, `readline()`, looping over the file object, and `readlines()`.
- Python documentation, built-in `open()` — https://docs.python.org/3/library/functions.html#open — the full mode list including `"x"`, the default encoding rule (UTF-8, or `locale.getencoding()` when UTF-8 mode is off), the `newline` argument, and why binary mode takes no encoding.
- Real Python, "Reading and Writing Files in Python" — https://realpython.com/read-write-files-python/ — files as bytes, paths, universal newlines, the encoding section with the Python 3.15 change (PEP 686) and the advice to pass `encoding="utf-8"` for code that also runs on 3.14 or older, and the `.read()`, `.readline()`, `.readlines()`, `.write()` and `.writelines()` methods.
- Al Sweigart, "Automate the Boring Stuff with Python", 3rd edition, chapter 10 "Reading and Writing Files" — https://automatetheboringstuff.com/3e/chapter10.html — `pathlib` and `Path.cwd()`, `read_text()` and `write_text()`, the open, read or write, close sequence, the Windows `cp1252` default and the advice to pass `encoding="utf-8"`, and binary files.
