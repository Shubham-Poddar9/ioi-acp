def stock(n):
    prices = [1,n,1,n,1]
    profit = 0

    for i in range(1,len(prices)):
        if prices[i] > prices[i-1]:
            profit += prices[i]-prices[i-1]

    return profit

print("Stock Profit:",stock(4))
print("Stock Profit:",stock(5))

n = int(input("Enter the number: "))
print("Stock Profit:",stock(n))


def tallest(n):
    bars = [0,n,0,n,0]
    left = []
    right = []

    m = 0
    for i in range(len(bars)):
        m = max(m,bars[i])
        left.append(m)

    m = 0
    for i in range(len(bars)-1,-1,-1):
        m = max(m,bars[i])
        right.append(m)

    right.reverse()

    print("Left Tallest:",left)
    print("Right Tallest:",right)

tallest(5)
tallest(7)


def rain(n):
    bars = [0,n,0,n,0]
    left = []
    right = []

    m = 0
    for i in range(len(bars)):
        m = max(m,bars[i])
        left.append(m)

    m = 0
    for i in range(len(bars)-1,-1,-1):
        m = max(m,bars[i])
        right.append(m)

    right.reverse()

    water = 0
    for i in range(len(bars)):
        water += min(left[i],right[i])-bars[i]

    return water

print("Rainwater:",rain(9))
print("Rainwater:",rain(7))

n = int(input("Enter the number: "))
print("Rainwater:",rain(n))