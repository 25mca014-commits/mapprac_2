def outer_function(a, b):
    def inner_function(x, y):
        return x + y
    return inner_function(a, b) + 5

print(outer_function(3, 7))  