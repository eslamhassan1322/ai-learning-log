# Dictionaries and sets: looking things up by key

**Source:** Python official tutorial, sections 5.4 "Sets", 5.5 "Dictionaries" and 5.6 "Looping Techniques" — <https://docs.python.org/3/tutorial/datastructures.html>
**Time spent:** —

## What it says

A dictionary stores pairs: a key, and the value under it. `tel = {"jack": 4098}` then `tel["jack"]` gives `4098`. Keys are unique inside one dictionary, and storing to a key that already exists replaces its value. The point of the whole structure is speed: looking something up by key does not mean walking through the items, which is why dictionaries are everywhere in real Python code.

Two habits separate people who are comfortable with dictionaries from people who fight them. The first is `.get()`. `tel["irv"]` on a missing key raises `KeyError`, while `tel.get("irv")` returns `None`, and `tel.get("irv", 0)` returns `0`. The tutorial introduces this as the way to avoid the error when a key may not exist. The second is `.items()`, which gives the key and the value together in a loop, `for name, number in tel.items():`, so you never index back into the dictionary you are already looping over.

What a key can be is where the sources sharpen each other. The tutorial says keys can be "any immutable type", and that tuples work if everything inside them is immutable too. Real Python gives the underlying rule: a key must be **hashable**, and a mutable object is unhashable because its hash would change when it changed. The practical difference shows up in the case the tutorial hints at: a tuple is immutable, but a tuple that contains a list is still unhashable and still refused as a key. Same fact, but the hashable version tells you why.

Sets are the other half of the chapter: a collection with no duplicates, built with `{1, 2, 3}` or `set()`, and made for membership tests and for removing repeats. The tutorial shows `set(basket)` collapsing a list of fruit, and the four operations `|` union, `&` intersection, `-` difference, `^` symmetric difference. Real Python adds the qualifier the tutorial skips: set elements must be hashable too, so a list cannot go in a set, and it introduces `frozenset` for the case where you need an unchangeable set.

The sources also disagree on one detail worth knowing. The tutorial is blunt that sets are unordered and that printing one can surprise you. Real Python says the same, but adds that sets are unordered *by design*, not by accident of implementation, so you should never build logic that depends on the order they come out in. For dictionaries the two agree: the tutorial notes that `list(d)` returns keys in insertion order, and that has been guaranteed since Python 3.7. Merging is the other small difference: the tutorial shows `{**odds, **evens}`, Real Python adds `odds | evens`, which works from 3.9 onwards.

## Key ideas

- A dictionary maps unique hashable keys to values. `{}` is an empty dictionary, `set()` is an empty set.
- `d[key]` raises `KeyError` when the key is missing; `d.get(key, default)` does not.
- `d.items()` gives key and value together: `for k, v in d.items():`.
- Keys must be hashable, which in practice means immutable: strings, numbers, tuples of immutable things. Lists, sets and dictionaries cannot be keys.
- Dictionaries keep insertion order: `list(d)` gives the keys in the order they were added.
- `d.update(other)`, `{**a, **b}` and `a | b` all merge dictionaries; later keys win.
- A set holds unique hashable elements: `set([1, 1, 2])` is `{1, 2}`, and `in` on a set is fast.
- Set operations: `a | b` union, `a & b` intersection, `a - b` difference, `a ^ b` in one but not both.
- `s.add(x)`, `s.remove(x)` (error if missing), `s.discard(x)` (no error if missing).
- Sets have no order. Sort them, `sorted(s)`, when you need a stable sequence.

## What usually trips people up

- `{}` is an empty **dictionary**, not an empty set. For an empty set write `set()`.
- Using a list as a key: `d[[1, 2]] = "x"` raises `TypeError: unhashable type: 'list'`. Use a tuple instead.
- A tuple key that contains a list is still unhashable, even though the tuple itself is immutable.
- Expecting `d[key]` to return `None` for a missing key. It raises `KeyError`; `.get()` is the one that returns `None`.
- Looping over a set and expecting the same order twice, or expecting it to match how it was written. Sort it if order matters.
- Adding to or deleting from a dictionary while looping over it, which raises `RuntimeError: dictionary changed size during iteration`. Loop over a copy, `list(d.items())`.
- Trying `s[0]` on a set. Sets are not indexed; convert with `sorted(s)` or `list(s)` first.
- Confusing `remove` and `discard` on a set: `remove` raises `KeyError` when the element is absent, `discard` does nothing.
- Counting with `counts[x] += 1` before the key exists, which raises `KeyError` on the first sight of a word. Start with `.get(x, 0) + 1`.

## What I did not understand

- _(the questions you would ask a teacher go here)_

## Exercise

In one file, `phone.py`:

1. Start with `phone = {"eslam": "0100", "sara": "0111"}`. Add one more person. Print `phone["eslam"]`, then print `phone.get("omar", "not found")` and say in one line why the second line does not crash.
2. Loop over the dictionary with `.items()` and print each pair as `name: number`. Then print `sorted(phone)`.
3. Given `words = ["tea", "coffee", "tea", "juice", "coffee", "tea"]`, count how many times each word appears using a dictionary. Then print the set of words and how many different words there are. Finish with one line saying why `{}` would not have worked for the empty set.

## My answer

_(your code, and one line on why `.get()` did not raise an error)_

## Sources

- Python official tutorial, sections 5.4 "Sets", 5.5 "Dictionaries" and 5.6 "Looping Techniques" — https://docs.python.org/3/tutorial/datastructures.html — keys and values, unique keys, `KeyError` and `.get()`, `list(d)` in insertion order, the `dict()` constructor and comprehensions, dictionary unpacking, set creation and the four set operations, set comprehensions, and looping with `.items()`, `enumerate()`, `zip()` and `sorted(set(...))`.
- Real Python, "Dictionaries in Python" — https://realpython.com/python-dicts/ — the hashable rule for keys and why mutable types cannot be keys, `KeyError`, `.get()` with defaults, `.setdefault()`, `.fromkeys()`, `.update()`, `.popitem()`, the `|` union operator, and iterating over keys, values and items.
- Real Python, "Sets in Python" — https://realpython.com/python-sets/ — sets as unordered collections of unique hashable elements, why lists and other mutable types cannot be elements, `frozenset`, `.add()`, `.remove()` and `.discard()`, and the set operations.
