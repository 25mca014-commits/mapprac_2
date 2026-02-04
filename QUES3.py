
def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b if b != 0 else "Error: Division by zero"


from QUES3 import add, sub, mul, div

print(add(5, 3))
print(sub(10, 4))
print(mul(2, 6))
print(div(15, 3))