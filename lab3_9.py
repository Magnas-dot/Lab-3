##10. Given a list of temperatures in Celsius [36.5, 37.0, 39.2, 35.6, 38.7],convert them to Fahrenheit
##using map(),Filter out those above 100°F using filter().

temp_celsius=[36.5, 37.0, 39.2, 35.6, 38.7]

temp_far=list(map(lambda x:1.8*x+32,temp_celsius))

filt=list(filter(lambda x:x>100,temp_far))

formatted=[f":{temp:.2f}" for temp in filt]
print(f"List of temperatures above 100°F are: {formatted}")
