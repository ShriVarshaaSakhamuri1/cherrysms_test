import sys

def rush(x, y):
    """Display a square pattern based on x (width) and y (height)"""
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1 and y == 1:
        print('*')
        return

    if y == 1:
        print('*' * x)
        return

    if x == 1:
        for _ in range(y):
            print('*')
        return

    top = '/' + '*' * (x - 2) + '\\'
    mid = '*' + ' ' * (x - 2) + '*'
    bottom = '\\' + '*' * (x - 2) + '/'

    print(top)
    for _ in range(y - 2):
        print(mid)
    print(bottom)
