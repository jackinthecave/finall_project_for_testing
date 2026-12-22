"""Small retry helper for Selenium's stale element problem.

A page object can hold a WebElement that becomes invalid when Angular
re-renders the DOM. Instead of sleeping, we simply try again a few times.
All real waiting is done with explicit WebDriverWait (see BasePage).
"""
from functools import wraps

from selenium.common.exceptions import StaleElementReferenceException


def retry_on_stale(attempts: int = 3, logger=None):
    """Re-run the decorated action when a StaleElementReferenceException occurs."""

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            # A page object exposes its logger as self.log; use it when present.
            target_logger = logger
            if target_logger is None and args:
                target_logger = getattr(args[0], "log", None)
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except StaleElementReferenceException as error:
                    last_error = error
                    message = "Stale element in %s (attempt %d/%d)"
                    if target_logger is not None:
                        target_logger.warning(message, func.__name__, attempt, attempts)
                    else:
                        print(message % (func.__name__, attempt, attempts))
            raise last_error

        return wrapper

    return decorator
