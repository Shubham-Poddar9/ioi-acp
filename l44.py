def ones(n):
    arr=[1]*n+[0]+[1]*n
    streak=best=0
    for x in arr:
        if x: streak+=1
        else: streak=0
        if streak>best: best=streak
    return best

print(ones(3))
print(ones(4))

n=int(input("enter any no "))
print(ones(n))


def zeros(n):
    arr=[1]+[0]*n+[1]
    streak=best=0
    for x in arr:
        if not x: streak+=1
        else: streak=0
        if streak>best: best=streak
    return best

print(zeros(2))
print(zeros(4))

n=int(input("enter any no "))
print(zeros(n))


def move(n):
    arr=[0,1]*n
    write=0
    for x in arr:
        if x:
            arr[write]=x
            write+=1
    arr[write:]=[0]*(len(arr)-write)
    return arr

print(move(3))
print(move(4))

n=int(input("enter any no "))
print(move(n))