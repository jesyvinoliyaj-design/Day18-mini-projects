import functools

def access_control(required_role):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(user_role, *args, **kwargs):
            if user_role != required_role:
                print(f"Access denied for role '{user_role}'. Required: '{required_role}'.")
                return None
            return func(user_role, *args, **kwargs)
        return wrapper
    return decorator

@access_control("admin")
def delete_user(user_role, user_id):
    print(f"✅ User {user_id} deleted by {user_role}")

# Test
delete_user("admin", 101)
delete_user("guest", 202)
