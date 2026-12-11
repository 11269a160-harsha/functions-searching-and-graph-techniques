squares = lambda x: x*x
add = lambda a,b: a+b

print("squares(6) =", squares(6))
print("add(4,5) =", add(4,5))

ns = [1,2,3,4,5,6]

print("squares via map:", list(map(lambda x:x*x, ns)))
print("even via filter:", list(filter(lambda x:x%2==0, ns)))

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

n = int(input("Enter n: "))

print("Factorial:", factorial(n))
print("Fibonacci series:", [fibonacci(i) for i in range(n)])
