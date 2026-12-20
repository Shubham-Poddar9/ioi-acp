def equilibrium(n):
    arr=[1]*n+[0]+[1]*n
    size=len(arr)
    for i in range(size):
        left=0
        right=0
        for j in range(i):
            left+=arr[j]
        for k in range(i+1,size):
            right+=arr[k]
        if left==right:
            return i
    return -1

def equilibrium_value(n):
    arr=[1]*n+[n]+[1]*n
    size=len(arr)
    for i in range(size):
        left=0
        right=0
        for j in range(i):
            left+=arr[j]
        for k in range(i+1,size):
            right+=arr[k]
        if left==right:
            return arr[i]
    return -1

def target_sum(n):
    arr=[0]*n+[1]*n
    size=len(arr)
    for i in range(size-n+1):
        current=0
        for j in range(i,i+n):
            current+=arr[j]
        if current==n:
            return i
    return -1

n=int(input("Enter a number: "))
print("Equilibrium Index:",equilibrium(n))
print("Equilibrium Value:",equilibrium_value(n))
print("Target Sum Index:",target_sum(n))