def before_after_ui_test(func):
    def wrapper():
        print("Before TC code executes")
        func()
        print("After the TC Done")
    return wrapper



@before_after_ui_test
def test_ui():{
    print("i am testing the UI TC")
}
    
test_ui()