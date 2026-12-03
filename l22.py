def reverse(arr):
    i,j=0,len(arr)-1
    while i<j:
        arr[i],arr[j]=arr[j],arr[i]
        i+=1
        j-=1
    return arr

print("Reverse:",reverse([10,20,30,40,50]))


def group(arr,n):
    for i in range(0,len(arr),n):
        arr[i:i+n]=arr[i:i+n][::-1]
    return arr

print("Group Reverse:",group([10,20,30,40,50,60],2))
print("Group Reverse:",group([10,20,30,40,50,60],3))


def left_one(arr):
    return arr[1:]+arr[:1]

print("Left Rotate by 1:",left_one([10,20,30,40,50]))
def left_n(arr,n):
    n=n%len(arr)
    return arr[n:]+arr[:n]

print("Left Rotate by n:",left_n([10,20,30,40,50],2))
print("Left Rotate by n:",left_n([10,20,30,40,50],3))


def leaders(arr):
    result=[]
    max_right=arr[-1]

    result.append(max_right)

    for i in range(len(arr)-2,-1,-1):
        if arr[i]>=max_right:
            result.append(arr[i])
            max_right=arr[i]

    return result[::-1]

print("Leaders:",leaders([16,17,4,3,5,2]))