import functools

def validate_token(expected_token):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(token, *args, **kwargs):
            if token != expected_token:
                print("❌ Invalid token. Access denied.")
                return None
            return func(token, *args, **kwargs)
        return wrapper
    return decorator

@validate_token("secret_token")
def get_data(token, user_id):
    return {"user_id": user_id, "data": "Sensitive Info"}

print(get_data("secret_token", 42))
print(get_data("wrong_token", 99))
