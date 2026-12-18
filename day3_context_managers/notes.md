prediction : i think context managers are just a defined use case of decorators and generators 
correction: i think context manager is all about the with keyword usage to close the execution with a cleanup even if an error shows 
it also does set up in the start using (__enter__)
Failure modes 
1. why was it invented 
Deterministic cleanup and eliminating boiler plate 
2. what assumptions it quietly makes 
Lexical scoping matches resource lifetime, Synchronous, single-threaded execution,Teardown is infallible (or trivial),Resource is bound immediately
3. where does it fail silently 
Accidental exception swallowing, Generator @contextmanager without try...finally, Leaked references outliving the block, Exception masking in __exit__
4. what can replace it when it breaks? 
contextlib.ExitStack / AsyncExitStack, Explicit try...except...finally, Weak references (weakref.finalize) / Explicit lifecycle managers (.close() / .shutdown()), 
Async context managers (async with)

prediction on the working of code (break step) 
1. What prints if you change the block to 1 / 0, in each version?  
Does the "took ... s" line print? i think since it is a zero division error it will  still print the amount of time it took, 
i was wrong the took ... s line does not print also the time of execution is shown as 0 as it never even started 
Does the error (ZeroDivisionError) still appear? i think it will show the error 
Which comes first, the timing line or the error message? i think the error will come first 
*the same happens with version2 "

2. Remove try/finally from version 2 and run 1 / 0 again. What changes? 
i think error handling will not happen properly , okay so the execution of program stops with the error at yield does not go to elapsed or the
print around took ... s 
When the block raises an error, with doesn't just let it crash. It throws the exception into the generator, at the yield 
line, as if the yield itself had raised it. With no try/finally around it, the error escapes from the generator right there, so the two lines after yield never run
This is why with is trusted for cleanup, such as closing files or releasing locks. Without try/finally, @contextmanager
loses that guarantee, and your timer only reports when nothing goes wrong. The class version has no such trap, because Python always calls __exit__.

3. In version 1, change return False to return True and run 1 / 0. What happens, and why is that dangerous?
The return True would swallow it even if there is an error maybe the program never stops running what actually happened was 
it never raised an error and printed divide took 0.000 seconds .
return True tells Python the error was handled, so it gets swallowed silently. That's the main way context managers go wrong in real code,
You saw the timing line print, then the program continued quietly. Nothing told you the division failed.

Why this is dangerous: imagine the block was saving a file or calling an API. It fails halfway, nothing is reported, and 
the rest of your program carries on using data that was never saved. You'd get wrong results with no error to trace, which is much harder to debug than a crash.

Rule: __exit__ should return False (or nothing, which counts as False) unless you deliberately handle the error. 
The default of not swallowing is the safe one.

When swallowing is legitimate: when you really do mean to ignore one specific error. Python's standard library has this built in:
from contextlib import suppress

with suppress(ZeroDivisionError):
    1 / 0
print("carried on")

It's narrow: it only hides the error type you name, and anything else still raises. That's the safe version of what your 
return True did, which hid every error type.

4. What does t hold in with Timer("sum") as t? Try printing t and type(t)?
I think t is holding the start time well it prints as <class '__main__.Timer'> 

i was wrong here t is not the start time. <class '__main__.Timer'> is what type(t) printed, so t is the Timer object itself.
That's because __enter__ ends with return self, and as t receives whatever __enter__ returns. self is the Timer object, so t is that object.
print(t) on its own should show something like <__main__.Timer object at 0x000001...>, which is just Python's default description of an object.

The start time is stored inside the object, as an attribute. You can read it with t.start, and after the block ends, 
t.elapsed holds the duration, which is why print(t.elapsed) works after the with block.

To see that as t really gets the return value, change __enter__ to this and run again:
def __enter__(self):
    self.start = time.perf_counter()
    return "hello"
Now t is the string "hello", and t.elapsed would fail. Whatever __enter__ returns is what you get, which is why open() 
returns the file object for with open(...) as f.

5. what does with gaurantee ?
with guarantees that the cleanup code (__exit__) runs when the block ends, however it ends:

normally, when the block finishes with an error, as in your 1 / 0 test through return, break or continue inside the block

You saw this yourself: the "took ... s" line printed even though the block crashed.
It does not guarantee that the block succeeds, that errors are hidden, or that cleanup itself can't fail. 
It only guarantees that your exit code gets its turn.

Without with, you'd have to write this every time:
f = open("data.txt")
try:
    data = f.read()
finally:
    f.close()
With with, it's one line, and you can't forget the finally:
with open("data.txt") as f:
    data = f.read()
This is why with is used for files, database connections, locks and timers, anything that must be closed or released 
even when something goes wrong.