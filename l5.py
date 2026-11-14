
def ways(stairs):
    if stairs < 0:
        return 0
    if stairs == 0:
        return 1
    return ways(stairs-1) + ways(stairs-2)


input("press enter to see the answer")
print("ways(3) =", ways(3))
print("ways(4) =", ways(4))

n = int(input("enter no of steps:- "))
guess = int(input("enter your guess "))
print("the answer is this ", ways(n), "your guess is ", guess)


def count(n, l=0, r=0):
    if l == n and r == n:
        return 1

    total = 0

    if l > r:
        total += count(n, l, r+1)

    if l < n:
        total += count(n, l+1, r)

    return total


input("press enter to count the combinations of brackets ")
print("count(1) =", count(1))
print("count(3) =", count(3))

n = int(input("enter no of pairs "))
guess = int(input("enter your guess "))
print("the answer is ", count(n), "your guess is ", guess)
