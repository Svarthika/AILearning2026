

def add_security(func):
    def wrapper():
        print("1.Before the function is called")
        print("2.Add Helmet, Dashcash, gloves, knee guards, License")
        func()
        print("3.After the function is called.")
        print("4.Secure Driving, Leave all the items")

    return wrapper
    
@add_security
def driver_ola_scooter():
    print("I am drivibg ola scooter")

driver_ola_scooter()          
