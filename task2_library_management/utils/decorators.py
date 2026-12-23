from functools import wraps


def log_action(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Starting: {function.__name__}")
        result = function(*args, **kwargs)
        print(f"[LOG] Finished: {function.__name__}")
        return result

    return wrapper