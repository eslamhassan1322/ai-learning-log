# Lists and tuples: many values in one place

**Source:** Python official tutorial, section 3.1.3 "Lists" and sections 5.1 to 5.3 "More on Lists", "The `del` statement" and "Tuples and Sequences" — <https://docs.python.org/3/tutorial/datastructures.html>
**Time spent:** —

## What it says

A list is an ordered collection written between square brackets, and it is the workhorse of Python. Indexing starts at zero, negative indices count from the end, and a slice `a[1:4]` gives back a **new list** with a copy of that range. Slicing never changes the original; that is the first thing to get straight, because the methods in the next paragraph do change it.

Lists come with methods, and they split into two families. The ones that change the list in place, `append`, `extend`, `insert`, `remove`, `pop`, `clear`, `sort`, `reverse`, and the ones that only answer a question, `index` and `count`. The tutorial makes a point that beginners trip over constantly: every method in the first family returns `None`, because it worked by changing the list, not by producing a value. `print(a.sort())` prints `None`. The tutorial calls that a design principle for all mutable data structures in Python, not an accident of the list.

Two common patterns come straight out of the method list. `append` and `pop` with no argument turn a list into a stack, last in first out. Using a list as a queue works but is slow, because removing the first item shifts every other item along, so the tutorial points to `collections.deque` instead. And `del a[0]` or `del a[2:4]` removes by position rather than by value, which is the difference between `del` and `remove`.

A tuple is the same shape of thing with one difference that changes how you use it: it cannot be changed after it is built. `t = 12345, 54321, 'hello!'` packs three values into a tuple, and `x, y, z = t` unpacks them back into three names. The tutorial is honest about the ugly part: a one-item tuple needs a trailing comma, `('hello',)`, because parentheses alone just group a value. Tuples usually hold a fixed set of different things, a coordinate or a record, while lists hold many things of the same kind that grow and shrink.

The sources differ in what they warn about. The tutorial covers the whole data structure in one sweep, methods then `del` then tuples, and never mentions that two names can point at the same list. Real Python builds a whole section on it: `nations = countries` creates an **alias**, not a copy, so changing one changes the other, and `nations = countries[:]` or `.copy()` creates a real, separate list. Real Python also names the limit of that fix: `[:]` is a shallow copy, so a list of lists still shares the inner lists. The tutorial leaves comprehensions in the same chapter, right after the methods, while Real Python keeps them for a separate article. For a first pass, read the methods, the slicing and the alias warning; comprehensions can wait for their own day.

## Key ideas

- A list is ordered and changeable: `[1, 2, 3]`. Index from zero; `-1` is the last item.
- `a[start:stop]` returns a new list. `stop` is not included. `a[:]` copies the whole list.
- Methods that change a list in place return `None`. `append`, `sort`, `reverse` and friends are all like this.
- `sorted(a)` returns a new sorted list; `a.sort()` sorts the list you already have. Pick one on purpose.
- `remove(x)` deletes by value and raises `ValueError` if it is missing; `pop(i)` deletes by position and returns the item; `del a[i]` deletes by position and returns nothing.
- A tuple is a list you cannot change. `t = 1, 2` packs; `x, y = t` unpacks. One item needs a comma: `(1,)`.
- `b = a` makes a second name for the same list. `b = a[:]` or `b = a.copy()` makes a second list.
- `len(a)` counts items, `in` tests membership, and both work the same on lists and tuples.

## What usually trips people up

- Writing `cart = cart.append("milk")` and ending up with `None`. `append` changes the list and returns nothing; call it on its own line.
- Believing `b = a` copies a list. It makes an alias, so changing `b` changes `a`. Use `a[:]` or `a.copy()`.
- Expecting `a[:]` to protect a list of lists. It is a shallow copy: the inner lists are still shared.
- Off-by-one slicing: `a[1:3]` gives items 1 and 2, not 1, 2 and 3.
- Reaching for `a[10]` on a five-item list. That is an `IndexError`; slicing past the end is fine and simply stops, indexing past the end is not.
- Removing items from a list while looping over it, which silently skips items. Loop over a copy, or build a new list.
- Trying to change a tuple, `t[0] = 5`, and getting a `TypeError`. That is the tuple doing its job.
- Forgetting the comma in a one-item tuple: `("hello")` is just a string in parentheses.
- Sorting a list of mixed types, such as strings and numbers together, which raises a `TypeError`.

## What I did not understand

- _(the questions you would ask a teacher go here)_

## Exercise

In one file, `cart.py`:

1. Start with `cart = ["bread", "milk", "eggs"]`. Add `"tea"` to the end, insert `"coffee"` at the front, and print `len(cart)`.
2. Print `cart[1:3]` and `cart[-1]`. Then sort the cart and print it. On the next line, print `cart.sort()` and write one line saying why it shows `None`.
3. Write `backup = cart`, append `"sugar"` to `backup`, and print both lists. Then do the same thing again with `backup = cart[:]` and say in one line what changed.

## My answer

_(your code, and one line on why `cart.sort()` printed `None`)_

## Sources

- Python official tutorial, section 3.1.3 "Lists" — https://docs.python.org/3/tutorial/introduction.html — lists are ordered and mutable, indexing and negative indexing, "slicing returns a new list", concatenation.
- Python official tutorial, sections 5.1 "More on Lists", 5.2 "The `del` statement" and 5.3 "Tuples and Sequences" — https://docs.python.org/3/tutorial/datastructures.html — the full list method set, mutators returning `None` as a design principle, lists as stacks and queues, `del` by index and by slice, tuple immutability, packing and unpacking, the one-item tuple comma, and how tuples and lists are used differently.
- Real Python, "Python Lists and Tuples" — https://realpython.com/python-lists-tuples/ — ordered sequences, indexing and slicing, nesting, lists mutable versus tuples immutable, mutator methods, packing and unpacking, and when to choose a list or a tuple.
- Real Python, "Python's `list` Data Type: A Deep Dive with Examples" — https://realpython.com/python-list/ — indexing, slicing, and the section on copies: aliases versus shallow copies versus deep copies, with `id()` used to show the difference.
- Python documentation, "Sequence Types — list, tuple, range" — https://docs.python.org/3/library/stdtypes.html — the exact slice operations `s[i:j:k]`, `del s[i:j:k]`, and `sequence[:]` as a shallow copy.
