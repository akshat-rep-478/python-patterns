# Version 1
import time
class Timer:
    def __init__(self, label="block"):
        self.label = label

    def __enter__(self):
        self.start = time.perf_counter()
        return self                      # this is what "as t" receives

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = time.perf_counter() - self.start
        print(f"{self.label} took {self.elapsed:.4f}s")
        return False                     # do not swallow errors

with Timer("sum") as t:
    sum(range(5_000_000))
    print(type(t))

print(t.elapsed)                         # still available after the block

# Version 2
from contextlib import contextmanager

@contextmanager
def timer(label="block"):
    start = time.perf_counter()
    try:
        yield                            # the with-block runs here
    finally:
        elapsed = time.perf_counter() - start
        print(f"{label} took {elapsed:.4f}s")

with timer("sum"):
    sum(range(5_000_000))