from functools import wraps

def once(func):
    called = False
    result = None
    
    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal called, result
        if not called:
            called = True
            result = func(*args, **kwargs)
        return result
    return wrapper

def curry(func):
    @wraps(func)
    def curried(*args):
        if len(args) >= func.__code__.co_argcount:
            return func(*args)
        return lambda *more: curried(*(args + more))
    return curried

def compose(*funcs):
    def composed(x):
        for func in funcs:
            x = func(x)
        return x
    return composed

def pipe(*funcs):
    return compose(*reversed(funcs))

def partial(func, *args, **kwargs):
    @wraps(func)
    def partialed(*more_args, **more_kwargs):
        return func(*(args + more_args), **{**kwargs, **more_kwargs})
    return partialed

def memoize(func):
    cache = {}
    @wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper
