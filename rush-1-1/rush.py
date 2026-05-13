import sys

def rush(x, y):
    """Display a square pattern based on x (width) and y (height)"""
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1 and y == 1:
        print('o')
        return

    if y == 1:
        print('o' + '-' * (x - 2) + 'o')
        return

    if x == 1:
        for i in range(y):
            if i == 0 or i == y - 1:
                print('o')
            else:
                print('|')
        return

    top = 'o' + '-' * (x - 2) + 'o'
    mid = '|' + ' ' * (x - 2) + '|'

    print(top)
    for _ in range(y - 2):
        print(mid)
    print(top)

