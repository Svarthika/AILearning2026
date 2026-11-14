import time

def time_decorator(func):
    def wrapper():
        start_time = time.time()
        print(start_time)
        func()
        end_time = time.time()
        print(end_time)
        print("Total Time Take by Func -> ", end_time - start_time)
    return wrapper

def print_logs(func):
    def wrapper():
        print("Start the logs")
        func()
        print("End of the logs")
    return wrapper    



@time_decorator
@print_logs
def test_ui1():
    print("Add a Function, time taken by this function 1")

def test_ui2():
    print("Add a function, time taken by this function2)")

print(" -----  ")

#with decor
test_ui_1()

print(" -----  ")
# without the decor
test_ui_2()
