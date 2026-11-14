
def linear(n):
    if n==0:
        return
    print("Calling:",n)
    linear(n-1)
    print("Returning:",n)


def tail(n):
    if n==0:
        return
    print(n)
    tail(n-1)


def head(n):
    if n==0:
        return
    head(n-1)
    print(n)


def increasing_decreasing(n):
    if n==0:
        return
    print("Increasing:",n)
    increasing_decreasing(n-1)
    print("Decreasing:",n)


def tree(n):
    if n==0:
        return
    print("Calling:",n)
    tree(n-1)
    tree(n-1)
    print("Returning:",n)


n=int(input("Enter a number: "))

print("\n1. Linear Recursion")
linear(n)

print("\n2. Tail Recursion")
tail(n)

print("\n3. Head Recursion")
head(n)

print("\n4. Increasing-Decreasing Recursion")
increasing_decreasing(n)

print("\n5. Tree Recursion")
tree(n)
