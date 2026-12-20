def energy(n):
    arr=[-2]+[1]*n+[-3,4,5,-1]
    current=best=arr[0]

    for x in arr[1:]:
        if current<0:
            current=x
        else:
            current=current+x

        if current>best:
            best=current

    return best

print(energy(2))
print(energy(4))

n=int(input("enter the no "))
print(energy(n))