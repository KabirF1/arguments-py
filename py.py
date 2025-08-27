def factorial(x):
    """This is a function to calculate factorial of a number"""
    if x==0 or x==1:
        return 1
    else:
        return x*factorial(x-1)
    
print(factorial.__doc__)
print("the factorial of 5 is",factorial(5))
print("the factorial of 6 is",factorial(6))
print("the factorial of 7 is",factorial(7))
print("the factorial of 8 is",factorial(8))
print("the factorial of 9 is",factorial(9))
print("the factorial of 10 is",factorial(10))
