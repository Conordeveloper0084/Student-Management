from functools import wraps
from datetime import datetime
import os


LOG_FILE = "logs/system.log"


def log_action(action_name):
    """
    Logs user actions to a log file with timestamp.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            os.makedirs("logs", exist_ok=True)
            with open(LOG_FILE, "a", encoding="utf-8") as log:
                log.write(
                    f"{datetime.now()} - ACTION: {action_name}\n"
                )

            return result
        return wrapper
    return decorator


def require_role(required_role):
    """
    Restricts access to functions based on user role.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(user, *args, **kwargs):
            if user.role != required_role:
                print("Access denied. You do not have permission.")
                return None
            return func(user, *args, **kwargs)
        return wrapper
    return decorator