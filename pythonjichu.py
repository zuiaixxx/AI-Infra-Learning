from functools import wraps
"""count=0
def WARP(fn):
    def UseParam(i:int):
        @wraps(fn)
        def warper(*args,**kargs):
            global count
            count+=i;
            try:
                return fn(*args, **kwargs)
            finally:
                print(count)
        return warper
    return UseParam

@WARP(10)
def fn():
    print("fn")"""


def retry(max_attempts,exceptions=None):
    if exceptions is None:
        exceptions=(Exception,)
    def retry1(fn):
        @wraps(fn)
        def wraper(*args,**kargs):
            count=0;
            while True:
                try:
                    return fn(*args,**kargs)
                except exceptions:
                    if count == max_attempts-1:
                        raise
                    count+=1 
        return wraper
    return retry1

@retry(max_attempts=3, exceptions=(ValueError, TimeoutError))
def fn():
    raise ValueError("boom")
    print("fn")
    raise ValueError("boom2")
fn()
fn()
fn()
"""
from contextlib import contextmanager

@contextmanager
"""




















