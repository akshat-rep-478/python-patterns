# python-patterns

Small exercises where I learn the Python patterns that show up in real
frameworks: decorators, generators and context managers. For each one I
write a prediction first, build it, then break it on purpose.

## What's inside

| Folder | Pattern | What I built |
| --- | --- | --- |
| day1_decorators | Decorators | `@timer` and `@log_calls`, and what happens when you stack them |
| day2_generators | Generators | A generator that reads a large file one line at a time, and one that yields sentences from a Word document |
| day3_context_managers | Context managers | One context manager with a class (__enter__ and __exit__) and one with @contextmanager, each timing a block of code |

## What I learned

- **Decorators.** A decorator returns the wrapper function, it does not call
  it (`return wrapper`, not `return wrapper()`). `functools.wraps` keeps the
  original function's name and docstring. Stacked decorators apply bottom-up
  and run outer-first.
- **Generators.** A generator object is used up after one pass, so a second
  loop over the same object is empty. Calling the generator function again
  gives a fresh one. It reads a file lazily, so the whole file never sits in
  memory.
- **Context Managers** @contextmanager needs try/finally around yield, or 
  cleanup is skipped when the block raises. Also with guarantees the exit code 
  runs even if the block raises, returns or breaks, so cleanup can't be skipped.

## Bugs I hit (and what they taught me)

- `line.rstrip('\n')` does nothing on its own, because strings can't be
  changed in place. I had to use the returned value.
- swapping the order of decorators has impact on the output.
- __exit__ returning True silently swallows every exception in the block. Return False unless handling a specific error 
  on purpose
- as t binds the return value of __enter__, which is usually self, so the object's attributes (like t.elapsed) stay 
  readable after the block.

## How to run

    pip install python-docx
    python day1_decorators/decorators.py

Each folder has a `NOTES.md` with my prediction, what actually happened,
and what surprised me.

