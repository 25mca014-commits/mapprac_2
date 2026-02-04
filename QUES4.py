import random

my_list = [1, 2, 3, 4, 5]
my_set = {6, 7, 8, 9, 10}

print("Random from list:", random.choice(my_list))
print("Random from set:", random.choice(list(my_set)))