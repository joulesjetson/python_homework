#==============================================
# TASK 1: WRITE & TEST A DECORATOR
#==============================================
import logging

logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log","a"))


def logger_decorator(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        logger.info(f"function: {func.__name__}")
        logger.info(f"positional parameters: {args if args else 'none'}")
        logger.info(f"keyword parameters: {kwargs if kwargs else 'none'}")
        logger.info(f"return: {result}")
        return result
    return wrapper


@logger_decorator
def my_function():
    print("This is a test")

@logger_decorator
def my_second_function(*args):
    return True

@logger_decorator
def my_third_function(**kwargs):
    return logger_decorator


my_function()
my_second_function(1, 2, 3)
my_third_function(food="pizza", animal="dog")