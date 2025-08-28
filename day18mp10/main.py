import functools

def call_counter(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.count += 1
        print(f"🔢 {func.__name__} called {wrapper.count} times")
        return func(*args, **kwargs)
    wrapper.count = 0
    def reset():
        wrapper.count = 0
    wrapper.reset = reset
    return wrapper

@call_counter
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))
print(greet("Bob"))
greet.reset()
print(greet("Charlie"))
