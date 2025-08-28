import functools, time, random

def retry(max_retries=3, delay=1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
                    if attempt < max_retries:
                        time.sleep(delay)
                    else:
                        print("❌ All retries failed.")
                        raise
        return wrapper
    return decorator

@retry(max_retries=3, delay=2)
def unstable_api():
    if random.random() < 0.7:
        raise ConnectionError("Network issue")
    return "✅ Success!"

print(unstable_api())
