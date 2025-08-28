import functools

def type_check(*expected_types):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for arg, t in zip(args, expected_types):
                if not isinstance(arg, t):
                    raise TypeError(f"Expected {t}, got {type(arg)}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@type_check(int, int)
def add(a, b):
    return a + b

@type_check(str, str)
def concat(a, b):
    return a + b

print(add(3, 4))
print(concat("Hello", "World"))
# print(add("3", 4))  # TypeError
