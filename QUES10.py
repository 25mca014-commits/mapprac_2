def recursive_sum(n):
    return n + recursive_sum(n-1) if n > 0 else 0

print("Sum from 0 to 10:", recursive_sum(10))