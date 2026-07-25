# Solved on the July 24th 2026
def Sum_Of_Fib(number:int) -> int:
    # create a base list of numbers that follow up to 'number'
    base = list(range(0,number+2)) # convert range to list()
    print(f"BASE: {base}")
    
    # Define a lambda function for getting the nth fibonacci number
    fib = lambda n: n if n < 2 else fib(n-1)+fib(n-2)
    
    # map a function for each number that turns it into a fibonacci number
    fibs = list(map(fib, base))
    print(f"FIBS: {fibs}")
    
    # loop through the fibonacci numbers and check if they are even
    # if they are store them in the even_fibs list
    even_fibs = list(filter(lambda val: val % 2 == 0, fibs))
    print(f"EVENS FIBS: {even_fibs}")
    
    # Return the sum
    return sum(even_fibs)

# TESTS
print(f"TEST 1, SUM: {Sum_Of_Fib(10)} \n ") # First 10 terms
print("--------------------------------------------------- \n")
print(f"TEST 2, SUM: {Sum_Of_Fib(20)}") # First 20 terms
