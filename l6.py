def hanoi(n):
    if n == 0:
        return 0
    return 2 * hanoi(n - 1) + 1

print("hanoi(1) =", hanoi(1))
print("hanoi(2) =", hanoi(2))

n = int(input("Enter number of disks: "))
print("Minimum moves:", hanoi(n))


def keypad_words(digits):
    keypad = {
        '2': 'ABC',
        '3': 'DEF',
        '4': 'GHI',
        '5': 'JKL',
        '6': 'MNO',
        '7': 'PQRS',
        '8': 'TUV',
        '9': 'WXYZ'
    }

    if len(digits) == 0:
        return [""]

    letters = keypad[digits[0]]
    smaller = keypad_words(digits[1:])
    result = []

    for letter in letters:
        for word in smaller:
            result.append(letter + word)

    return result


digits = input("Enter phone digits (2-9): ")
print("Keypad combinations:", keypad_words(digits))