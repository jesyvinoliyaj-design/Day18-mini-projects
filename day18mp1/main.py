from datetime import datetime
import functools

def api_logger(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            result = func(*args, **kwargs)
            status = "Success"
        except Exception as e:
            status = f"Fail ({e})"
            result = None
        print(f"[{timestamp}] {func.__name__} | Status: {status} | Args: {args}, Kwargs: {kwargs}")
        return result
    return wrapper

@api_logger
def fake_api(user, action):
    return f"{user} performed {action}"

if __name__ == "__main__":
    fake_api("Jesy", "login")
    fake_api("Liya", "logout")
