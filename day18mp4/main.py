import functools, time

def timeit(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"⏱ {func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timeit
def slow_function():
    time.sleep(2)
    return "Done!"

print(slow_function())
