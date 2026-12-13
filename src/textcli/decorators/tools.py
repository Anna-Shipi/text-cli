'''Декораторы для логирования, подсчета вызовов и повторных попыток'''
import functools

def log_calls(func):
    '''Декоратор, вызывающий имя функции, аргументы и результаты вызова'''
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print('Функция' , func.__name__)
        print('Аргументы' , args)
        res = func(*args , **kwargs)
        print('Результат' , res)
        return res
    return wrapper


def count_calls(func):
    '''Декоратор, подсчитывающий количество вызовов функции'''
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times=3):
    '''Декоратор, повторяющий вызов функции при возникновении исключения до 3 раз'''
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if i == times - 1 :
                        raise
        return wrapper
    return decorator
