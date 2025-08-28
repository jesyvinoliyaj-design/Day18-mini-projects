import functools, datetime

def smart_logger(level="INFO"):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            log_entry = f"[{datetime.datetime.now()}] [{level}] {func.__name__} -> {result}\n"
            with open("log.txt", "a", encoding="utf-8") as f:
                f.write(log_entry)
            return result
        return wrapper
    return decorator

@smart_logger(level="DEBUG")
def multiply(a, b):
    return a * b

print(multiply(5, 6))
