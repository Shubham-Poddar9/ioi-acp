def countdown(n):
    if n==0:
        print("Time's up!")
        return
    print(n)
    countdown(n-1)

def countup(n):
    if n>10:
        return
    print(n)
    countup(n+1)

def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)

def recursion(n):
    if n==0:
        return
    print("Calling:",n)
    recursion(n-1)
    print("Returning:",n)

print("1. Countdown")
print("2. Countup")
print("3. Factorial")
print("4. Recursion Demo")

choice=int(input("Enter your choice: "))

if choice==1:
    n=int(input("Enter starting number: "))
    countdown(n)

elif choice==2:
    n=int(input("Enter starting number: "))
    countup(n)

elif choice==3:
    n=int(input("Enter a number: "))
    print("Factorial:",factorial(n))

elif choice==4:
    n=int(input("Enter a number: "))
    recursion(n)

else:
    print("Invalid choice")
