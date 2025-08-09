##3. Create a function power(base, exponent=2) that returns the result of base
##raised to the power of
##exponent.Demonstrate it with and without the exponent argument.

def power(base,exponent=2):
    
    res=base**exponent
    return f"retult of {base} raised to the power {exponent} is {res}"
base=int(input("enter the base value: "))
r=power(base)
print(r)
             
