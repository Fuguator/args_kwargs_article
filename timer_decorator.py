import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds to run.")
        return result
    return wrapper

@timer
def slow_function(n):
    time.sleep(n)
    return "Done"

slow_function(2)