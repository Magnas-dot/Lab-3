##5. Create a function sum_numbers(*args) that accepts any number of numeric arguments and returns
##their sum.Test it with 2, 3, and 5 numbers.

def sum_numbers(*args):
    res=sum(args)
    return f"sum of numbers is {res}"
r=sum_numbers(2,3,5)

print(r)
