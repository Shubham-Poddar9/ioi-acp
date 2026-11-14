
def head_tail(a):
    if len(a) == 0:
        print("List is empty")
        return
    print("Head:", a[0], "Tail:", a[1:])

scores = [85, 90, 75, 95, 88]

print("Original Scores:", scores)
head_tail(scores)


def sorted_check(a):
    if len(a) <= 1:
        return True
    if a[0] > a[1]:
        return False
    return sorted_check(a[1:])


def sum1(a):
    if len(a) == 0:
        return 0
    if len(a) == 1:
        return a[0]
    return a[0] + sum1(a[1:])


def maximum(a):
    if len(a) == 1:
        return a[0]
    largest = maximum(a[1:])
    if a[0] > largest:
        return a[0]
    return largest


scores = [85, 90, 75, 95, 88]

print("Scores:", scores)
print("Are scores sorted?", sorted_check(scores))
print("Total score:", sum1(scores))
print("Largest score:", maximum(scores))
