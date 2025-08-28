import functools

def remove_nulls(func):
    @functools.wraps(func)
    def wrapper(data):
        return func([x for x in data if x is not None])
    return wrapper

def strip_whitespace(func):
    @functools.wraps(func)
    def wrapper(data):
        return func([x.strip() if isinstance(x, str) else x for x in data])
    return wrapper

def lowercase(func):
    @functools.wraps(func)
    def wrapper(data):
        return func([x.lower() if isinstance(x, str) else x for x in data])
    return wrapper

@remove_nulls
@strip_whitespace
@lowercase
def process_data(data):
    return data

raw = [" Alice ", None, "BOB ", " ChArLiE"]
print(process_data(raw))
