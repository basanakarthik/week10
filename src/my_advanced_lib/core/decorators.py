import time
import functools


class RetryError(Exception):
    """Raised when retry attempts fail"""
    pass


def retry(max_attempts=3, delay=1):

    def decorator(func):

        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            last_error = None

            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)

                except Exception as e:
                    last_error = e
                    time.sleep(delay)

            raise RetryError("Retry attempts failed") from last_error

        return wrapper

    return decorator


class Cache:

    def __init__(self, ttl=60):
        self.ttl = ttl
        self.cache = {}

    def __call__(self, func):

        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            key = (args, tuple(kwargs.items()))
            current_time = time.time()

            if key in self.cache:
                value, timestamp = self.cache[key]

                if current_time - timestamp < self.ttl:
                    return value

            result = func(*args, **kwargs)
            self.cache[key] = (result, current_time)

            return result

        return wrapper


def timer(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        print(f"{func.__name__} executed in {end-start:.4f}s")

        return result

    return wrapper
