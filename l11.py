def reverse_array(a, size):
    for i in range(size//2):
        temp = a[i]
        a[i] = a[size-i-1]
        a[size-i-1] = temp
    return a

a = [10, 30, 20, 50, 40]
size = len(a)

print("Original array:", a)
print("Reversed array:", reverse_array(a, size))

b = [1, 2, 3, 4, 5, 6]
size = len(b)

print("Original array:", b)
print("Reversed array:", reverse_array(b, size))