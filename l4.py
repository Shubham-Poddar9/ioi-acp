
def flip(n):
    if n//10==0:
        return n

    one=n%10
    z=flip(n//10)
    return one*pow(10,len(str(z)))+z

n=int(input("Enter your number: "))
print("Reversed number:",flip(n))


def reverse(a):
    if len(a)==1:
        return a[0]

    firstchar=a[0]
    return reverse(a[1:])+firstchar

a=input("Enter your string: ")
print("Reversed string:",reverse(a))


def power(n):
    if n<=0:
        return False

    if n==1:
        return True

    if n%4==0:
        return power(n//4)

    return False

n=int(input("Enter your number: "))

if power(n):
    print("Power of 4")
else:
    print("Not power of 4")
