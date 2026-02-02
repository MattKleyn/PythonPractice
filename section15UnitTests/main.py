def superCoolFunc(num1=0):
    try:
        if num1:
            return num1 + 5
        else:
            return "Please enter a number that is greater than 0"
    except TypeError as err:
        raise err
    except AssertionError as ae:
        raise ae