##9. Given a list [10, 15, 20, 25, 30], use filter() and a lambda function to extract numbers
##divisible by 10.

num=[10,15,20,25,30]
div=list(filter(lambda x:x%10==0,num))
print(f"List of Numbers divisible by 10 are:{div}")
