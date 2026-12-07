# building a @timer decorator to find out how long a function took

from time import perf_counter
import functools

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        t1 = perf_counter()
        result = func(*args,**kwargs)
        t2 = perf_counter()
        print(f"{func.__name__} took {t2 - t1} sec")
        return result
    return wrapper


def log_calls(function):
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        print(f'calling {function.__name__} with args = {args} , kwargs = {kwargs}')
        result = function(*args, **kwargs)
        print(f'{function.__name__} returned {result}' )
        return result
    return wrapper


@timer
@log_calls
def slow_sum():
    a = sum(range(5_000_000))
    return a
slow_sum()








